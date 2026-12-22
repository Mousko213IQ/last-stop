--!strict
-- Lit les modules <Entité>Poses et <Entité>Blocs produits par les scripts export.py.
-- Non exécuté dans Roblox au moment de l'export : à vérifier pendant l'intégration.
--
-- Usage côté client, à chaque RunService.PreSimulation :
--   local rig = LecteurPoses.bind(modele, Poses)              -- une seule fois, avant toute animation
--   local pose = LecteurPoses.sample(Poses, "Walk", temps)    -- temps en secondes, bouclé si besoin
--   LecteurPoses.apply(rig, LecteurPoses.blend(ancienne, pose, k))
-- Repli en pièces natives :
--   local parts = LecteurPoses.buildBlocks(Blocs, Poses, dossier)
--   LecteurPoses.applyBlocks(parts, Poses, pose, origine, "Walk", temps)

export type Clip = {
	length: number,
	loop: boolean,
	markers: { [string]: number },
	visible: { [string]: { number } }?,
	rot: { [string]: { number } },
	pos: { [string]: { number } },
}
export type Data = {
	name: string,
	fps: number,
	bones: { { name: string, parent: string, x: number, y: number, z: number } },
	clips: { [string]: Clip },
}
export type Block = {
	name: string,
	bone: string,
	size: { number },
	pos: { number },
	rot: { number },
	color: { number },
	material: string,
	group: string?,
}
export type Pose = { [string]: CFrame }
export type Rig = { bones: { [string]: Bone }, rest: { [string]: CFrame }, missing: { string } }
export type BlockParts = { { part: Part, block: Block, offset: CFrame } }

local LecteurPoses = {}

-- Image courante, en bouclant ou en s'arrêtant sur la dernière.
local function frameAt(data: Data, clip: Clip, time: number): number
	local t = if clip.loop then time % clip.length else math.clamp(time, 0, clip.length)
	return t * data.fps
end

-- Débuts des deux clés qui encadrent l'image, et avancement entre les deux.
local function segment(track: { number }, width: number, frame: number): (number, number, number)
	local low, high = 0, #track // width - 1
	while high - low > 1 do
		local middle = (low + high) // 2
		if track[middle * width + 1] <= frame then
			low = middle
		else
			high = middle
		end
	end
	local a, b = low * width, high * width
	local from, to = track[a + 1], track[b + 1]
	local alpha = if to > from then math.clamp((frame - from) / (to - from), 0, 1) else 0
	return a, b, alpha
end

local function rotationKey(track: { number }, at: number): CFrame
	return CFrame.new(0, 0, 0, track[at + 2], track[at + 3], track[at + 4], track[at + 5])
end

-- Transform de chaque os. Un os absent du résultat garde l'identité.
function LecteurPoses.sample(data: Data, clipName: string, time: number): Pose
	local clip = data.clips[clipName]
	local frame = frameAt(data, clip, time)
	local pose: Pose = {}
	for name, track in clip.rot do
		local a, b, alpha = segment(track, 5, frame)
		pose[name] = rotationKey(track, a):Lerp(rotationKey(track, b), alpha)
	end
	for name, track in clip.pos do
		local a, b, alpha = segment(track, 4, frame)
		local from = Vector3.new(track[a + 2], track[a + 3], track[a + 4])
		local to = Vector3.new(track[b + 2], track[b + 3], track[b + 4])
		pose[name] = CFrame.new(from:Lerp(to, alpha) / 1000) * (pose[name] or CFrame.identity)
	end
	return pose
end

-- Fondu entre deux poses, à utiliser à chaque changement de clip (0,15 à 0,25 s conseillé).
function LecteurPoses.blend(from: Pose, to: Pose, alpha: number): Pose
	local pose: Pose = {}
	for name, cframe in to do
		pose[name] = (from[name] or CFrame.identity):Lerp(cframe, alpha)
	end
	for name, cframe in from do
		if not to[name] then
			pose[name] = cframe:Lerp(CFrame.identity, alpha)
		end
	end
	return pose
end

-- Visibilité de 0 à 1 d'un maillage ou d'un groupe de blocs (Mue). 1 si rien n'est indiqué.
function LecteurPoses.visibility(data: Data, clipName: string, time: number, name: string): number
	local clip = data.clips[clipName]
	local track = clip.visible and clip.visible[name]
	if not track then
		return 1
	end
	local a, b, alpha = segment(track, 2, frameAt(data, clip, time))
	return math.lerp(track[a + 2], track[b + 2], alpha) / 100
end

-- Relie les données aux Bone importés. rest compense une orientation ajoutée par l'import.
function LecteurPoses.bind(model: Instance, data: Data): Rig
	local rig: Rig = { bones = {}, rest = {}, missing = {} }
	for _, descendant in model:GetDescendants() do
		if descendant:IsA("Bone") then
			rig.bones[descendant.Name] = descendant
			local rotation = descendant.CFrame.Rotation
			local parent = descendant.Parent
			while parent and parent:IsA("Bone") do
				rotation = parent.CFrame.Rotation * rotation
				parent = parent.Parent
			end
			rig.rest[descendant.Name] = rotation
		end
	end
	for _, bone in data.bones do
		if not rig.bones[bone.name] then
			table.insert(rig.missing, bone.name) -- la racine, sans influence, peut manquer
		end
	end
	return rig
end

function LecteurPoses.apply(rig: Rig, pose: Pose)
	for name, bone in rig.bones do
		local rest = rig.rest[name]
		bone.Transform = rest:Inverse() * (pose[name] or CFrame.identity) * rest
	end
end

-- Position de chaque os dans le repère du modèle, pour les blocs ou un point d'accroche.
function LecteurPoses.solve(data: Data, pose: Pose): Pose
	local rest: { [string]: Vector3 } = {}
	local world: Pose = {}
	for _, bone in data.bones do -- les parents sont toujours avant leurs enfants
		local position = Vector3.new(bone.x, bone.y, bone.z)
		local parent = world[bone.parent] or CFrame.identity
		local origin = rest[bone.parent] or Vector3.zero
		rest[bone.name] = position
		world[bone.name] = parent * CFrame.new(position - origin) * (pose[bone.name] or CFrame.identity)
	end
	return world
end

function LecteurPoses.buildBlocks(blocks: { Block }, data: Data, parent: Instance): BlockParts
	local rest: { [string]: Vector3 } = {}
	for _, bone in data.bones do
		rest[bone.name] = Vector3.new(bone.x, bone.y, bone.z)
	end
	local parts: BlockParts = {}
	for _, block in blocks do
		local part = Instance.new("Part")
		part.Name = block.name
		part.Size = Vector3.new(block.size[1], block.size[2], block.size[3])
		part.Color = Color3.fromRGB(block.color[1], block.color[2], block.color[3])
		part.Material = (Enum.Material :: any)[block.material]
		part.Anchored = true
		part.CanCollide = false
		part.CanTouch = false
		part.CanQuery = false
		part.CastShadow = false
		part.Parent = parent
		local position = Vector3.new(block.pos[1], block.pos[2], block.pos[3]) - rest[block.bone]
		local offset = CFrame.new(position.X, position.Y, position.Z, block.rot[1], block.rot[2], block.rot[3], block.rot[4])
		table.insert(parts, { part = part, block = block, offset = offset })
	end
	return parts
end

function LecteurPoses.applyBlocks(parts: BlockParts, data: Data, pose: Pose, origin: CFrame, clipName: string, time: number)
	local world = LecteurPoses.solve(data, pose)
	for _, entry in parts do
		entry.part.CFrame = origin * world[entry.block.bone] * entry.offset
		if entry.block.group then
			entry.part.Transparency = 1 - LecteurPoses.visibility(data, clipName, time, entry.block.group)
		end
	end
end

return LecteurPoses
