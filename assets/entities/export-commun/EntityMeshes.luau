--!strict
-- EntityMeshes (22 déc. 2026) : fabrique au lancement les vrais modèles du Veilleur, du Lest et de la Mue.
-- Rien n'est envoyé sur Roblox et rien n'est fabriqué tant que l'entité est éteinte.
-- * Fabrication ici, sur le serveur : sur l'écran du joueur, la peau de la Faucheuse occupe déjà tout le budget
--   EditableMesh (CreateEditableMesh y rend nil). Le maillage est figé (CreateDataModelContentAsync), sa copie
--   modifiable est détruite, puis Roblox le copie chez les joueurs par ReplicatedStorage.Assets.entities.<Nom>.
-- * EntityModel (client) s'en sert dès qu'il est arrivé. Échec ou absence : les blocs restent, rien d'autre ne change.
-- * Étalé : le travail rend la main au serveur toutes les SLICE secondes.
-- Données : ServerScriptService.EntityGeometry.<Nom>Geometry, écrites par assets/entities/export-commun/geometrie.py.
local AssetService = game:GetService("AssetService")
local EncodingService = game:GetService("EncodingService")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")

local SLICE = 0.003
local BATCH = 1000

export type Weight = { bone: string, k: number }
export type Piece = {
	name: string, material: string, zones: { string },
	positions: { Vector3 }, faces: { { number } }, -- numéros de sommet à partir de 1
	weights: { { Weight } }, weightOf: { number }, zoneOf: { number }, flat: { boolean },
	min: Vector3, max: Vector3,
}
export type Colors = { base: { [string]: Color3 }, zones: { [string]: Color3 } }
export type Spec = { name: string, defs: any, colors: Colors, bones: () -> { any } }

local EntityMeshes = {}

-- Décodage, sans effet sur le jeu ---------------------------------------------------------------

function EntityMeshes.adler(text: string): number
	local a, b = 1, 0
	for i = 1, #text do
		a = (a + string.byte(text, i)) % 65521
		b = (b + a) % 65521
	end
	return b * 65536 + a
end

function EntityMeshes.decode(geo: any): { Piece }
	assert(EntityMeshes.adler(geo.data) == geo.adler, "données abîmées")
	local raw = EncodingService:DecompressBuffer(
		EncodingService:Base64Decode(buffer.fromstring(geo.data)), Enum.CompressionAlgorithm.Zstd)
	assert(buffer.len(raw) == geo.bytes, "longueur inattendue")
	local at = 0
	local function deltas(n: number): { number }
		local out, value = table.create(n), 0
		for i = 0, n - 1 do
			local z = buffer.readu8(raw, at + i) + 256 * buffer.readu8(raw, at + n + i)
			value += if z % 2 == 0 then z / 2 else -(z + 1) / 2
			out[i + 1] = value
		end
		at += 2 * n
		return out
	end
	local pieces: { Piece } = {}
	for _, h in geo.parts do
		local x, y, z = deltas(h.vertices), deltas(h.vertices), deltas(h.vertices)
		local corners = deltas(h.triangles * 3)
		local positions = table.create(h.vertices)
		local min, max = Vector3.one * math.huge, Vector3.one * -math.huge
		for i = 1, h.vertices do
			local p = Vector3.new(x[i], y[i], z[i]) * geo.step
			positions[i], min, max = p, min:Min(p), max:Max(p)
		end
		local faces = table.create(h.triangles)
		for i = 1, h.triangles do
			faces[i] = { corners[i * 3 - 2] + 1, corners[i * 3 - 1] + 1, corners[i * 3] + 1 }
		end
		local weightOf, zoneOf, flat = table.create(h.vertices), table.create(h.triangles), table.create(h.triangles)
		for i = 1, h.vertices do weightOf[i] = buffer.readu8(raw, at + i - 1) + 1 end
		at += h.vertices
		for i = 1, h.triangles do
			local v = buffer.readu8(raw, at + i - 1)
			flat[i], zoneOf[i] = v >= 128, v % 128 + 1
		end
		at += h.triangles
		local weights: { { Weight } } = {}
		for i, text in h.weights do
			local list, words = {}, string.split(text, " ")
			for k = 1, #words, 2 do table.insert(list, { bone = words[k], k = tonumber(words[k + 1]) :: number / 50 }) end
			weights[i] = list
		end
		table.insert(pieces, { name = h.name, material = h.material, zones = h.zones, positions = positions, faces = faces,
			weights = weights, weightOf = weightOf, zoneOf = zoneOf, flat = flat, min = min, max = max })
	end
	assert(at == geo.bytes, "données en trop")
	return pieces
end

-- Fabrication ------------------------------------------------------------------------------------

local function batchAdd(mesh: EditableMesh, kind: Enum.MeshAttribute, values: { any }, breathe: () -> ()): { any }
	local ids = table.create(#values)
	for from = 1, #values, BATCH do
		local slice = table.move(values, from, math.min(from + BATCH - 1, #values), 1, {})
		table.move((mesh :: any):BatchAdd(kind, slice), 1, #slice, from, ids)
		breathe()
	end
	return ids
end

-- Un MeshPart figé. Une pièce tenue par un seul os reste rigide : pas d'os à créer.
local function makePart(piece: Piece, rest: { [string]: Vector3 }, follow: any, colors: Colors, service: any, breathe: () -> ()): MeshPart
	local mesh: any = service:CreateEditableMesh()
	if not mesh then error("budget EditableMesh épuisé") end
	local ok, result = pcall(function(): MeshPart
		local center = (piece.min + piece.max) / 2
		local function restOf(bone: string): Vector3
			local f = follow[bone]
			return rest[if f then f[2] else bone] or error("os inconnu : " .. bone)
		end
		local single: string? = nil
		if #piece.weights == 1 and #piece.weights[1] == 1 then single = piece.weights[1][1].bone end

		local moved = table.create(#piece.positions)
		for i, p in piece.positions do moved[i] = p - center end
		local v = batchAdd(mesh, Enum.MeshAttribute.Vertex, moved, breathe)
		local corners, normalOf, sums = table.create(#piece.faces), table.create(#piece.faces), {}
		for i, f in piece.faces do
			local a, b, c = moved[f[1]], moved[f[2]], moved[f[3]]
			local n = (b - a):Cross(c - a)
			corners[i] = { v[f[1]], v[f[2]], v[f[3]] }
			normalOf[i] = if n.Magnitude > 1e-9 then n.Unit else Vector3.yAxis
			if not piece.flat[i] then
				for _, k in f do sums[k] = (sums[k] or Vector3.zero) + n end
			end
		end
		breathe()
		local faces = batchAdd(mesh, Enum.MeshAttribute.Face, corners, breathe)
		-- Facette plate : une normale par triangle. Surface lisse : une normale par sommet.
		local values, slotOf = table.clone(normalOf), {}
		for k, n in sums do
			table.insert(values, if n.Magnitude > 1e-9 then n.Unit else Vector3.yAxis)
			slotOf[k] = #values
		end
		local ids = batchAdd(mesh, Enum.MeshAttribute.Normal, values, breathe)
		local colorIds: { any } = {}
		if #piece.zones > 1 then -- une seule zone : la couleur de la pièce suffit
			for i, zone in piece.zones do
				colorIds[i] = mesh:AddColor(colors.zones[zone] or error("couleur inconnue : " .. zone), 1)
			end
		end
		for from = 1, #faces, BATCH do
			local to = math.min(from + BATCH - 1, #faces)
			local some, normals, tints = {}, {}, {}
			for i = from, to do
				local f = piece.faces[i]
				table.insert(some, faces[i])
				table.insert(normals, if piece.flat[i] then { ids[i], ids[i], ids[i] }
					else { ids[slotOf[f[1]]], ids[slotOf[f[2]]], ids[slotOf[f[3]]] })
				local c = colorIds[piece.zoneOf[i]]
				if c then table.insert(tints, { c, c, c }) end
			end
			mesh:BatchSetFaceAttributes(some, normals)
			if #tints > 0 then mesh:BatchSetFaceAttributes(some, tints) end
			breathe()
		end

		local bones: { [string]: any } = {}
		if not single then
			for _, list in piece.weights do
				for _, w in list do
					if not bones[w.bone] then
						bones[w.bone] = mesh:AddBone({ Name = w.bone, CFrame = CFrame.new(restOf(w.bone) - center), Virtual = false })
					end
				end
			end
			local boneIds, amounts = {}, {}
			for i, list in piece.weights do
				boneIds[i], amounts[i] = {}, {}
				for k, w in list do boneIds[i][k], amounts[i][k] = bones[w.bone], w.k end
			end
			for i, id in v do
				local w = piece.weightOf[i]
				mesh:SetVertexBones(id, boneIds[w])
				mesh:SetVertexBoneWeights(id, amounts[w])
				if i % 100 == 0 then breathe() end
			end
		end

		-- Figer : le contenu quitte le budget EditableMesh et peut être copié chez les joueurs.
		local code, content = service:CreateDataModelContentAsync(Content.fromObject(mesh))
		if code ~= Enum.CreateContentResult.Success then error("contenu refusé : " .. tostring(code)) end
		local part = service:CreateMeshPartAsync(content, { CollisionFidelity = Enum.CollisionFidelity.Box }) :: MeshPart
		part.Name = piece.name
		part.Material = (Enum.Material :: any)[piece.material]
		part.Color = colors.base[piece.name] or colors.base[piece.material] or Color3.new(1, 1, 1)
		part.Anchored, part.CanCollide, part.CanQuery, part.CanTouch, part.CastShadow = true, false, false, false, false
		part.CFrame = CFrame.new(center)
		part:SetAttribute("Center", center)
		if single then part:SetAttribute("Bone", single) end
		local count = 0
		for name in bones do -- Roblox ne crée pas les Bone d'un maillage fabriqué
			local bone = Instance.new("Bone")
			bone.Name = name
			bone.CFrame = CFrame.new(restOf(name) - center)
			local f = follow[name]
			if f then bone:SetAttribute("Turn", f[1]) bone:SetAttribute("Place", f[2]) end
			bone.Parent = part
			count += 1
		end
		part:SetAttribute("Bones", count)
		return part
	end)
	mesh:Destroy() -- la mémoire modifiable est rendue, réussite ou non
	if not ok then error(result, 0) end
	return result
end

-- Modèle complet, hors du jeu tant que l'appelant ne le range pas. service : AssetService, ou un faux dans les tests.
function EntityMeshes.build(geo: any, bones: { any }, colors: Colors, service: any?): Model
	local resumed = os.clock()
	local function breathe()
		if os.clock() - resumed > SLICE then
			task.wait()
			resumed = os.clock()
		end
	end
	local rest: { [string]: Vector3 } = {}
	for _, b in bones do rest[b.name] = Vector3.new(b.x, b.y, b.z) end
	local pieces = EntityMeshes.decode(geo)
	breathe()
	local model = Instance.new("Model")
	model.Name = geo.name
	local ok, why = pcall(function()
		for _, piece in pieces do makePart(piece, rest, geo.follow, colors, service or AssetService, breathe).Parent = model end
	end)
	if not ok then
		model:Destroy()
		error(why, 0)
	end
	model:SetAttribute("Pieces", #pieces) -- le client attend d'avoir tout reçu
	return model
end

-- Service ----------------------------------------------------------------------------------------

local function shelf(): Instance
	local place: Instance = ReplicatedStorage
	for _, name in { "Assets", "entities" } do
		local f = place:FindFirstChild(name)
		if not f then
			f = Instance.new("Folder");
			(f :: Instance).Name = name;
			(f :: Instance).Parent = place
		end
		place = f :: Instance
	end
	return place
end

-- Couleurs déjà réglées en jeu. L'ivoire (Neon) est posé par EntityModel, comme sur les blocs.
function EntityMeshes.specs(veilleur: any, lest: any, mue: any): { Spec }
	local function bones(name: string): () -> { any }
		return function()
			return (require :: any)(game:GetService("StarterPlayer").StarterPlayerScripts[name .. "Poses"]).bones
		end
	end
	local function grey(k: number): Color3 return Color3.new(k, k, k) end
	local L, M = lest.View, mue.View
	return {
		{ name = "Veilleur", defs = veilleur, bones = bones("Veilleur"),
			colors = { base = { SmoothPlastic = Color3.fromRGB(7, 10, 18) }, zones = {} } }, -- graphite des blocs
		{ name = "Lest", defs = lest, bones = bones("Lest"), -- trois teintes de câble, multipliées par la couleur du corps
			colors = { base = { Lest_Corps = L.Body, Lest_Main = L.ArmTint, Metal = L.Metal },
				zones = { T66 = grey(0.66), T84 = grey(0.84), T100 = grey(1) } } },
		{ name = "Mue", defs = mue, bones = bones("Mue"),
			colors = { base = {}, zones = { Body = M.Body, Shell = M.Shell, Antenna = M.Antenna, Wing = M.Wing } } },
	}
end

-- specs : une entrée par entité. Éteinte, une entité ne coûte rien ; hors Studio, elle n'est même pas surveillée.
function EntityMeshes.start(specs: { Spec }, geometry: Instance, service: any?)
	for _, spec in specs do
		local model: Model? = nil
		local building = false
		local function refresh()
			if building then return end
			if not spec.defs.isEnabled() then
				if model then model:Destroy() model = nil end
				return
			end
			if model then return end
			building = true
			local began = os.clock()
			local ok, result = pcall(function(): Model
				local geo = (require :: any)(geometry:FindFirstChild(spec.name .. "Geometry") or error("géométrie absente"))
				return EntityMeshes.build(geo, spec.bones(), spec.colors, service)
			end)
			building = false
			if not ok then
				warn(string.format("[Entité] %s : modèle non fabriqué (%s) ; blocs utilisés", spec.name, tostring(result)))
				return
			end
			model = result
			result:SetAttribute("BuildSeconds", math.round((os.clock() - began) * 1000) / 1000)
			result.Parent = shelf()
			refresh() -- éteinte pendant la fabrication ?
		end
		if spec.defs.isEnabled() then task.spawn(refresh) end
		if RunService:IsStudio() then
			workspace:GetAttributeChangedSignal(spec.defs.PreviewAttribute):Connect(refresh)
		end
	end
end

return EntityMeshes
