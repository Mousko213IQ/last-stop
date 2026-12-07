# V0.3 Phase 3 — Boucle de réparation (sans monstre) : plan d'implémentation

> **Pour les agents** : exécuter avec `superpowers:executing-plans` (ou `subagent-driven-development`), une tâche à la fois, cases `- [ ]`.
> **Statut : VALIDÉ. Toutes les décisions (D1 à D14) validées par Valentin le 5 décembre 2026. Phase construite et validée par Valentin le 5 décembre 2026** (163/163 tests à la validation, Ctrl+S version 44). Le reste de ce document décrit le plan tel qu'il a été écrit avant la construction. Conversation « Systèmes de jeu », 5 décembre 2026.

**Objectif** : sur le pont, une partie complète et rejouable en formes simples : pannes tirées au hasard → indices dans le wagon A → objets dans le wagon B (casiers à code, fusibles, batterie, planches) → réparations dans le A → frein (anti-troll) → victoire des joueurs à bord du A, ou collision si le train arrive avant.

**Architecture** : la machine `MatchService` (phase 1) garde le déroulé (Quai → Intro → Survie → Fin → Retour). La phase Survie est confiée à de nouveaux services serveur : `BridgeService` (les wagons sur le pont), `CarryService` (objets portés, lampes), `RepairService` (pannes, indices, réparations, comptes à rebours, victoire). Toute la logique décidable est dans un module **pur et testé** (`RepairRules`) ; toutes les valeurs dans `RepairDefinitions`. Interactions par **ProximityPrompt** gérées côté serveur ; le client n'affiche que.

**Tech** : Luau `--!strict`, `Signal`, `JourneyState` (lecteur d'état répliqué), banc de tests `ServerStorage.UnitTest` (skill `rbx-unit-test`).

**Spec** : `docs/conception.md` §4, §6, §8, §13 ; `CLAUDE.md` §5, §8 (décision 3), §12 (phase 3).

## Global Constraints

- Place en ligne uniquement (`placeId 137362623389121`, `persistedToCloud = true`) ; ligne « Partie : boucle de réparation » dans `docs/en-cours.md`.
- Sauvegarde `ServerStorage.Backups.V0_3_Phase3_avant` (`ServerScriptService` sans `Backups`, `ReplicatedStorage.Shared`, `StarterPlayerScripts`) avant toute modification.
- **Carte inchangée** : `Workspace.Map` = **833 parts, 22 lumières** ; `Workspace.Pont` = 270 parts. Tout ce que crée la phase 3 sur le pont est créé **à l'exécution** (rien d'enregistré dans la place).
- Serveur = autorité (objets, codes, réparations, comptes à rebours, victoire). **Aucun RemoteEvent sans validation** (voir D3).
- Toutes les valeurs dans `RepairDefinitions` ; durées × `TimeScale` (0,25 = 4 fois plus rapide).
- **Texte joueur en anglais** ; pas de flash > 2,5 Hz ; `ReducedMotionEnabled` respecté.
- Pas de monstre (phase 4), pas de mort (phase 5), pas de son non vérifié (sous-titres à la place).
- Phase 3 testable seule dans Studio (`SoloWhenAlone`) ; **aucune validation multijoueur possible ici** : à dire dans le compte rendu.

---

## Ce que font les jeux de référence (règle de conception, `CLAUDE.md` §3)

| Question | Référence | Ce qui marche | Pour LAST STOP |
|---|---|---|---|
| Réparation longue, interrompue | **Dead by Daylight**, générateurs : la progression reste quand on lâche ([Penny Arcade, forum](https://forums.penny-arcade.com/discussion/comment/45017448), source faible) ; à plusieurs, pénalité de 15 % par survivant mais plus rapide que seul ([wiki DbD](https://deadbydaylight.fandom.com/wiki/Generators?so=search), [GamePressure](https://www.gamepressure.com/dead-by-daylight/generators/zd1042f)) | Fuir puis revenir sans tout perdre : le danger interrompt sans punir deux fois | Déjà décidé (§6, « Réparations ») : progression conservée. **Réparation à deux sur les postes longs** (D11, dynamo et manivelle, −15 % par réparateur) ; seul ailleurs |
| Code à trouver et à taper | **DOORS**, porte 50 : code de 5 chiffres reconstitué à partir de livres dispersés, placements aléatoires à chaque partie, saisi dans un cadenas ([Pro Game Guides](https://progameguides.com/roblox/roblox-doors-walkthrough-how-to-solve-and-escape-level-50/), [TheGamer](https://www.thegamer.com/roblox-doors-walkthrough-level-50-guide/)) | Le code oblige à explorer sous la menace, et change à chaque partie | Code tiré au hasard, lu dans le carnet du A, tapé dans le B : la communication remplace l'exploration. 3 chiffres suffisent (il faut le retenir en traversant) |
| Objet lourd | **R.E.P.O.** (déjà dans la conception §6, §9) ; **Lethal Company** : objets à deux mains (le bidon de carburant, par ex., [Dexerto](https://dexerto.com/gaming/lethal-company-all-items-2395950)). Que ces objets empêchent la lampe : **de mémoire, non vérifié** | Porter lourd = choix d'équipe (escorte) et moments de chaos | Déjà décidé : batterie lente, lampe éteinte, BANG si lâchée |
| Temps sans chiffres | **Five Nights at Freddy's** (heure de la nuit, pas de compte à rebours) ; **Lethal Company** (horloge de la journée) — de mémoire, non sourcé ici | On sent le temps passer sans fixer un chiffre : l'angoisse vient du décor | Horloge à aiguille dans le A, annonces radio, klaxon (D8) |

---

## Décisions à valider (un chef de projet)

Chaque ligne : ma recommandation en premier. Les autres valeurs sont réglables dans `RepairDefinitions` et ne demandent pas de décision.

| # | Question | Recommandation | Alternative |
|---|---|---|---|
| **D1** ✅ | **Comment les wagons A et B arrivent sur le pont** — **validé (Valentin, 5 déc.)** | **Copies des deux wagons créées par le serveur au démarrage**, posées sur `Pont.Reperes.EmplacementWagonA/B` (100 studs entre eux, tournées de 180° pour que les extrémités d'attelage se fassent face et que la cabine du A regarde vers +X). Le train de la gare **reste à quai**, portes fermées, pendant la partie (HUD « Train in service »). Pourquoi : pièces et casiers **remis à neuf à chaque partie** sans toucher au train validé ; `DoorService` et la zone « à bord » du quai ne changent pas ; c'est exactement le découpage de la cible « hall + serveur de partie » (le serveur de partie aura ses wagons, le hall son train) ; quand le Décor améliore les wagons, les copies suivent. Coût : +501 parts à l'exécution, dans le modèle `Pont` (Atomic, à 3 000 studs du quai). | Déplacer le vrai train sur le pont puis le ramener : le quai se vide (plus cohérent pour ceux qui attendent), mais il faut réécrire les repères de `DoorService` (un seul `TrainRoot` pour deux wagons séparés) et remettre le train en état après chaque partie : plus risqué. |
| **D2** ✅ | **Validé (Valentin, 5 déc.)** — Portes des wagons sur le pont | **Ouvertes et fixes** pendant la survie (copies sans tag `TrainDoor`, donc hors `DoorService`), des deux côtés. Leurs règles avec le monstre se décideront en phase 4. | Fermées, ouvrables par invite (plus de tension, plus de code dès maintenant). |
| **D3** ✅ | **Validé (Valentin, 5 déc.)** — **Lâcher un objet et allumer la lampe** demandent une action du joueur hors d'un objet du décor | **Un seul RemoteEvent `PlayerAction`**, deux actions (`Drop`, `ToggleLamp`), validé côté serveur : limite de fréquence, action dans une liste fermée, joueur en partie, vivant, porteur de l'objet ou de la lampe. Touches `G` / `F` et **boutons mobiles** (`ContextActionService`), comme le prévoit §13. Un tricheur ne peut que lâcher son objet ou allumer sa lampe : aucun verrou contourné. | Sans RemoteEvent : lampe = `Tool` (équiper = allumer ; mais la lampe tiendrait la main, pas l'épaule) et lâcher par une invite sur l'objet porté (visible aussi des voisins, filtrée côté client). Faisable, moins clair. |
| **D4** ✅ | **Validé (Valentin, 5 déc.)** — Casiers à code | **Clavier à 10 touches** (une pièce par chiffre avec `ClickDetector`, côté serveur, marche au doigt sur mobile) + petit écran ; **code de 3 chiffres** ; le code s'efface après 3 chiffres faux (pas de blocage). | Cadenas à 3 molettes, une invite par molette (« tourner »), lent mais tout en ProximityPrompt. |
| **D5** ✅ | **Validé (Valentin, 5 déc.)** — Fusibles | **2 emplacements morts** (réglable), 4 couleurs, chaque couleur a aussi **un symbole** (●▲■◆) pour les daltoniens ; la boîte du B contient les 2 bons + 3 leurres. **Un fusible = un objet porté.** Un mauvais fusible est refusé (étincelle en sous-titre) et reste en main. | 3 emplacements (plus de traversées). |
| **D6** ✅ | **Validé (Valentin, 5 déc.)** — Lumière du wagon A quand la panne « fusibles » est tirée (§6 : « la lumière revient dans le A ») | Le A est en **éclairage de secours** (faible, rouge-orangé) tant que les fusibles manquent : toujours plus clair que le B, donc la première traversée garde son but ; pleine lumière après réparation. Sans cette panne, le A est éclairé normalement. | A dans le noir complet (contredit « du B sombre vers le A éclairé »). |
| **D7** ✅ | **Validé (Valentin, 5 déc.)** — Compte à rebours du **départ** (après le frein, 15-20 s, « visible de tous ») | **Chiffré**, en haut de l'écran, **18 s** : il doit être lu par ceux qui sont dans le B. La règle « pas de chiffres » reste pour le train qui arrive. | Sans chiffres (annonce + klaxon court répété). |
| **D8** ✅ | **Validé (Valentin, 5 déc.)** — Compte à rebours du **train** (sans chiffres) | **11 min** pour tous les paliers (réglable par palier). Repères : **horloge à aiguille** dans le A (secteur rouge = arrivée), **radio** en sous-titres à 5 min, 2 min, 1 min, 30 s, **klaxon** en sous-titre (« ⟶ Distant train horn ») de plus en plus fréquent, et **phare du train** qui grandit au bout de la voie, dans la brume (effet client, 2 parts). | Sans phare (Décor plus tard). |
| **D9** ✅ | **Validé (Valentin, 5 déc.)** — Victoire et fin provisoire | **Victoire d'équipe** : si au moins un joueur est dans le wagon A à la fin du compte à rebours du départ, **toute l'équipe gagne** (« c'est un jeu d'équipe »), y compris ceux restés sur le pont. Sinon `Collision`. Le serveur note quand même qui était à bord (`Aboard` / `OnBridge`) pour les **badges** (ex. « tout le monde à bord », « victoire en solo »). Fin provisoire : fondu + « You escaped » ou « Collision ». **Remplace** la règle de `docs/conception.md` §6 « un joueur absent du wagon A ne gagne pas » : à reporter par « Direction du projet ». | — |
| **D10** ✅ | **Validé (Valentin, 5 déc.)** — Course (sprint, §4 : 20 studs/s) | **Hors phase 3** : elle va avec le bruit et le monstre (phase 4). Marche 16, batterie 10. | La faire maintenant (côté client, plafonnée par le serveur). |
| **D11** ✅ | Plusieurs joueurs sur une même réparation — **Valentin (5 déc.) : « les deux, selon les tâches »**, réglage ci-contre confirmé le 5 déc. | Réglage **par poste** (`MaxWorkers`, `CoopEfficiency`) : **à plusieurs** sur les deux réparations longues, **dynamo** (12 s) et **manivelle du frein** (15 s), **2 joueurs au maximum**, vitesse ×1,7 à deux (−15 % par réparateur, comme Dead by Daylight) ; **seul** sur les gestes courts ou précis : fusibles (un emplacement chacun, donc deux joueurs peuvent en poser deux en même temps), brancher la batterie, planches, **frein final** (anti-troll). Pourquoi : réparer à deux va plus vite mais laisse moins de monde pour couvrir. | Tout à plusieurs, ou seul partout. |
| **D12** ✅ | **Validé (Valentin, 5 déc.)** — Planches | **4 planches**, toutes dans le B, une par objet porté ; condamner = maintien 1,5 s sur n'importe quelle fenêtre latérale **des deux wagons** (10 par wagon) ; une planche posée ne s'enlève pas (le monstre l'arrachera « plus tard », §5). Attribut `Boarded` sur la fenêtre pour la phase 4. | Fenêtres du A seulement. |
| **D13** ✅ | **Validé (Valentin, 5 déc.)** — Point d'accroche des veilleuses du B | **Tag `EmergencyLight`** sur les lumières que le Décor posera dans `Map.Train.Wagon_2` ; les copies du pont les allument, le train du quai les garde éteintes. | Un dossier `Veilleuses` dans le wagon. |
| **D14** ✅ | **Validé (Valentin, 5 déc.)** — Textes de la phase 1 encore en français (problème 7) | **Les passer en anglais dans cette phase** (`MatchClient`, ~6 textes), puisque toute l'interface de la phase 3 est en anglais. | Les laisser à « Tests et corrections ». |

Valeurs proposées (réglables, sans décision) : maintiens — fusible 1,5 s, brancher la batterie 2 s puis dynamo 12 s, manivelle du frein 15 s, frein final 3 s (remis à zéro si relâché, natif) ; pannes 1 / 2 / 3 selon 1 / 2-3 / 4-6 joueurs au départ ; 3 casiers (1 avec la manivelle si la panne est tirée, les autres vides en attendant les fragments d'histoire) ; lampes = nombre de joueurs de la partie.

---

## Fichiers

| Fichier | Rôle | Nouveau / modifié |
|---|---|---|
| `ReplicatedStorage.Shared.RepairDefinitions` | Réglages : paliers, pannes, maintiens, couleurs, emplacements (repère local de chaque wagon), textes anglais, `validate()` | nouveau |
| `ReplicatedStorage.Shared.RepairRules` | Logique pure : tirage, codes, fusibles, progression, départ, gagnants, annonces, aiguille de l'horloge | nouveau |
| `ServerScriptService.Services.BridgeService` | Copies des wagons sur le pont, portes ouvertes, lumières par wagon, zones intérieures, emplacements | nouveau |
| `ServerScriptService.Services.PropFactory` | Objets en formes simples (ou modèle de `ReplicatedStorage.Assets.objects` s'il existe, même nom) | nouveau |
| `ServerScriptService.Services.CarryService` | Un objet porté à la fois, lâcher, batterie lente, BANG, lampes, `PlayerAction` (si D3) | nouveau |
| `ServerScriptService.Services.RepairService` | Mise en place par partie, invites, pannes, casiers, réparations, frein, comptes à rebours, fin | nouveau |
| `StarterPlayerScripts.RepairClient` | Objet porté, sous-titres (radio, klaxon, BANG), départ chiffré, horloge, phare, boutons mobiles | nouveau |
| `MatchService` | Résultats `Victoire` / `Collision`, Survie terminée par `RepairService`, arrivée dans le B du pont, `Outcomes` | modifié |
| `MatchDefinitions` | `Survie` : durée = plafond de sécurité | modifié |
| `MatchClient` | Textes en anglais (D14), texte de fin | modifié |
| `TrainConfig` | Tags `EmergencyLight`, `BridgeWagon` ; dossier `Repair` | modifié |
| `ServerMain`, `ServiceRegistry`, `DebugBridge` | Assemblage, commandes de test | modifié |
| `ServerStorage.UnitTest.Cases` | `RepairRules_Test`, `RepairDefinitions_Test`, `CarryService_Test`, `RepairService_Test`, `BridgeService_Test` | nouveau |

État répliqué (sans RemoteEvent) : attribut JSON `Repair` sur `ReplicatedStorage.Match` (`Seq`, pannes et leur état, `TrainArrivesAt`, `DepartAt`, `Outcomes`, dernier bruit) ; attributs sur les objets (`Progress`, `HeldBy`, `Boarded`).

---

## Review Focus

1. **Porteur qui quitte le serveur, réinitialise son personnage ou tombe** : l'objet est lâché à sa dernière position sûre (dans un wagon ou sur la voie, jamais dans le vide), la lampe reste à lui. → tests tâche 4.
2. **Deux joueurs prennent le même objet dans la même image** : un seul l'obtient. → test tâche 4.
3. **Le frein est tiré pendant que le train arrive** (compte à rebours du départ qui dépasse l'arrivée) : collision, pas de victoire tardive. → test tâche 7.
4. **Partie suivante** : plus aucun objet, planche, lampe ni état de la précédente ; la vitesse de marche est rendue. → test tâche 3 et recette.
5. **Joueurs qui partent en cours de partie** : les pannes restent (§8), la fin ne bloque pas (« Abandon » si plus personne). → test tâche 7.

---

### Tâche 0 : préalables

- [ ] Validation du plan et des décisions D1 à D14 consignée (commit ou `docs/en-cours.md`).
- [ ] `list_roblox_studios` : `persistedToCloud = true`, mode Édition ; `docs/en-cours.md` à jour (commit direct sur `main`).
- [ ] Sauvegarde `ServerStorage.Backups.V0_3_Phase3_avant`.
- [ ] 47/47 tests existants verts avant de commencer (Play, `RunUnitTest(nil, 10)`).

### Tâche 1 : `RepairDefinitions` et `RepairRules` (pur, TDD)

**Interfaces produites** :
- `RepairDefinitions.Tiers = { { MaxPlayers = 1, Breakdowns = 1, TrainTime = 660 }, { MaxPlayers = 3, Breakdowns = 2, TrainTime = 660 }, { MaxPlayers = 6, Breakdowns = 3, TrainTime = 660 } }` ; `Kinds = { "Fuses", "Battery", "Brake" }` ; `Hold = { Fuse = 1.5, BatteryPlug = 2, Dynamo = 12, Crank = 15, Brake = 3, Plank = 1.5 }` ; `Workers = { Dynamo = { Max = 2, Efficiency = 0.85 }, Crank = { Max = 2, Efficiency = 0.85 } }` (les autres postes : 1) ; `Fuses = { DeadSlots = 2, Decoys = 3, Colors = { Red/Blue/Yellow/Green avec symbole } }` ; `Code = { Digits = 3 }` ; `Lockers = 3` ; `Planks = 4` ; `DepartCountdown = 18` ; `Announcements = { 300, 120, 60, 30 }` ; `Speeds = { Walk = 16, Battery = 10 }` ; `Texts` (anglais) ; emplacements (`Slots.WagonB.Battery`, `.FuseBox`, `.Lockers`, `.Planks`, `Slots.WagonA.*`) en coordonnées locales du wagon ; `validate(defs?): (boolean, { string })`.
- `RepairRules.tierFor(players: number, tiers): Tier`
- `RepairRules.drawBreakdowns(count: number, kinds: { string }, rng: Random): { string }` (sans doublon, `count` borné à `#kinds`)
- `RepairRules.makeCode(digits: number, rng: Random): string`
- `RepairRules.makeFuses(dead: number, decoys: number, colors: { string }, rng: Random): { slots: { string }, box: { string } }`
- `RepairRules.pickSlots(n: number, slots: { Vector3 }, rng: Random): { Vector3 }`
- `RepairRules.advance(progress: number, dt: number, duration: number, workers: number?, efficiency: number?): number` (borné à [0, 1] ; vitesse = `workers × efficiency^(workers − 1)` si `workers ≥ 2`)
- `RepairRules.allRepaired(state: RepairState): boolean`
- `RepairRules.outcome(now: number, trainArrivesAt: number, departAt: number?, aboardA: { number }, roster: { number }): ("Pending" | "Victoire" | "Collision", { [number]: "Aboard" | "OnBridge" })` — le résultat vaut pour toute l'équipe (D9) ; la table par joueur sert aux badges
- `RepairRules.announcementDue(remaining: number, marks: { number }, lastMark: number?): number?`
- `RepairRules.clockFraction(now: number, start: number, arrivesAt: number): number` (0 → 1)

- [ ] Tests `RepairRules_Test` (`Random.new(42)`, jamais l'horloge réelle) : `tierFor(1)` → 1 panne, `(2)` et `(3)` → 2, `(4)` et `(6)` → 3 ; `drawBreakdowns(3, …)` donne les 3 types sans doublon, `(5, …)` en donne 3 ; même graine = même tirage ; `makeCode(3)` = 3 chiffres, peut commencer par 0 ; `makeFuses(2, 3)` : 2 emplacements, boîte de 5 qui contient les 2 couleurs des emplacements ; `advance(0.9, 2, 10)` = 1, jamais négatif ; `advance(0, 1, 10, 2, 0.85)` ≈ 0,17 ; `outcome` : départ atteint avant le train avec 1 joueur dans le A sur 2 → `Victoire` (pour les 2), `{Aboard, OnBridge}` ; train arrivé avant `departAt` → `Collision` ; `departAt == trainArrivesAt` → `Collision` ; aucun joueur dans le A au départ → `Collision` (D9) ; `announcementDue(299, {300,120}, nil)` = 300, puis `nil` une fois annoncé ; `clockFraction` borné.
- [ ] Tests `RepairDefinitions_Test` : `validate()` vrai ; refuse `DeadSlots > #Colors`, moins d'emplacements que d'objets, `DepartCountdown` hors de [15, 20], un texte manquant.
- [ ] Rouge, implémentation, vert.

### Tâche 2 : `BridgeService` — les wagons sur le pont (D1, D2, D13)

**Interfaces produites** :
- `BridgeService.new(defs, { SourceTrain: Model, Markers: Folder, Parent: Instance })`, `:Init()` (copies créées une fois), `:GetWagon("A" | "B"): Model`, `:ToWorld(wagon, localPos: Vector3): CFrame`, `:IsInside(wagon, worldPos: Vector3): boolean`, `:SetLights(wagon, mode: "Normal" | "Emergency" | "Off")`, `:GetArrivalCFrame(i: number): CFrame` (dans le B).
- Copies : `Wagon_1` → `Pont.Wagons.WagonA`, `Wagon_2` → `WagonB`, centre du cadre englobant sur le repère, rotation 180° ; `SpawnLocation` et scripts retirés ; tags `TrainDoor`, `TrainLight`, `FlickerLight` retirés (tag `BridgeWagon` + attribut `LightMode` par wagon) ; vantaux posés en position ouverte, sans collision.

- [ ] Tests `BridgeService_Test` (copie d'un faux train de 3 parts) : copies créées une fois ; aucun tag `TrainDoor` dans les copies ; centre à moins de 0,1 stud du repère ; `IsInside` vrai au centre du A, faux dans l'encadrement d'une porte et sur la voie.
- [ ] `MatchService` : arrivée et réapparition dans le B du pont (`GetArrivalCFrame`) au lieu de `Provisoire.ArriveePont` ; streaming demandé autour du B.
- [ ] Vérification en Play : `Map` 833 / 22 inchangé, `Pont` = 270 + copies ; **captures** du pont (vue d'ensemble, intérieur du B, intérieur du A) **montrées à un chef de projet avant de continuer** (point d'arrêt).

### Tâche 3 : `PropFactory` + mise en place et nettoyage par partie

**Interfaces produites** :
- `PropFactory.make(kind: string, params: { Color: string? }?): Model` — nom anglais (`fuse-red`, `battery`, `brake-crank`, `plank`, `lamp`, `locker`, `fuse-box`, `fuse-panel`, `dashboard`, `driver-log`, `driver-locker`, `brake-lever`, `battery-socket`, `clock`) ; prend `ReplicatedStorage.Assets.objects.<nom>` s'il existe, sinon formes simples.
- `RepairService:SetupMatch(roster: { number }, rng: Random)` (appelé à l'entrée en Intro, dans le noir) ; `:Cleanup()` (à l'entrée en Quai) ; dossier `Pont.Partie` détruit puis recréé.

- [ ] Tests `RepairService_Test` (graine fixe, mannequins `TestPassenger`) : 2 joueurs → 2 pannes, les objets correspondants existent et sont dans le B ; panne « Brake » → un casier contient la manivelle, le carnet affiche son numéro et son code ; `Cleanup` ne laisse aucun descendant ni attribut ; deux parties de suite ne donnent pas le même code (graines différentes).

### Tâche 4 : `CarryService` — objets portés et lampes (D3, D10)

**Interfaces produites** :
- `CarryService:PickUp(id: number, item: Model): boolean` (refus si déjà porteur, objet tenu, trop loin, hors partie) ; `:Drop(id: number, reason: string): boolean` ; `:GetHeld(id): Model?` ; `:Consume(id): Model?` (l'objet est utilisé par une réparation) ; signal `Noise(position: Vector3, loudness: number, kind: string)`.
- Batterie : `WalkSpeed = Speeds.Battery`, lampe forcée éteinte ; lâchée → `Noise(…, "BatteryBang")` + sous-titre « BANG! ».
- Lampes : `:GiveLamp(id)` (casier du conducteur, une par joueur), `:SetLamp(id, on: boolean)` ; lumière sur l'épaule (`SpotLight` serveur).
- `PlayerAction` (si D3 validé) : `Drop`, `ToggleLamp` ; 5 par seconde maximum par joueur ; tout autre argument ignoré.

- [ ] Tests `CarryService_Test` : prendre un 2ᵉ objet → refusé ; deux `PickUp` du même objet → un seul vrai ; lâcher la batterie émet `Noise` une fois et rend la vitesse ; porteur retiré (départ du serveur) → objet lâché à sa dernière position sûre ; lampe : `SetLamp(true)` refusé en portant la batterie ; la lampe ne compte pas comme objet porté.

### Tâche 5 : `RepairService` — indices, casiers, réparations (D4, D5, D6, D11)

**Interfaces produites** (les invites appellent ces méthodes ; les tests aussi) :
- `:PressKey(id, lockerIndex: number, digit: number)` ; `:StartHold(id, point: string)` / `:StopHold(id, point)` (invites `HoldDuration = 0` : `Triggered` = début, `TriggerEnded` = fin ; progression calculée par le serveur à chaque pas, interrompue si le joueur s'éloigne ou meurt) ; `:InsertFuse(id, slot: number)`.
- Indices : tableau de bord (voyant par panne tirée), tableau électrique (couleur + symbole des emplacements morts), carnet (`Locker N — code`).
- Signal `Noise` pendant dynamo et manivelle (pour la phase 4).

- [ ] Tests : code juste → casier ouvert, faux après 3 chiffres → effacé, casier resté fermé ; fusible de mauvaise couleur → refusé, toujours en main ; bon fusible → emplacement réparé, l'objet est consommé ; tous les fusibles → `LightMode` du A passe de `Emergency` à `Normal` ; dynamo : 6 s, lâcher, 6 s → réparée (progression conservée) ; dynamo à 2 joueurs ≈ 7,1 s, un 3ᵉ refusé ; un 2ᵉ joueur sur le brancher de la batterie ou le frein final → refusé ; panne non tirée → son poste n'existe pas.

### Tâche 6 : planches et fenêtres (D12)

- [ ] Tests : 4 planches dans le B ; condamner une fenêtre avec une planche en main → `Boarded = true`, planche consommée ; fenêtre déjà condamnée → refusé ; sans planche → pas d'invite active.

### Tâche 7 : frein, comptes à rebours, victoire, collision (D7, D8, D9)

**Interfaces produites** :
- Levier de frein : invite native `HoldDuration = 3` (remise à zéro au relâchement) ; refusé tant que `allRepaired` est faux (sous-titre qui renvoie au tableau de bord) ; accepté → `DepartAt = now + DepartCountdown`, **sans annulation**.
- `MatchService:EndMatch(result: "Victoire" | "Collision" | "Abandon" | "Provisoire", outcomes?)` ; `Survie` n'a plus de fin propre (durée = plafond de sécurité `TrainTime + 120`).

- [ ] Tests (`TimeScale` 0,02) : sans pannes réparées le frein est refusé ; frein accepté, 1 joueur sur 2 hors du A → `Victoire` pour les 2, marqué `OnBridge` ; train arrivé avant → `Collision` ; tous partis → `Abandon` ; une seule fin par partie, même si deux conditions arrivent dans la même image.

### Tâche 8 : `RepairClient` + textes anglais (D8, D14)

- [ ] Affichage seul : objet porté (en bas), sous-titres (radio, klaxon avec direction, BANG, étincelle), départ chiffré « DEPARTING IN 12 », aiguille de l'horloge et phare du train calculés depuis `TrainArrivesAt` (un joueur qui rejoint voit juste), boutons mobiles `Drop` / `Lamp`, barres de progression des postes (attribut `Progress`). Texte de fin pendant le fondu (« You escaped » pour toute l'équipe, ou « Collision »). `MatchClient` en anglais.
- [ ] Vérifié en Play (captures PC et simulateur mobile 375 × 812).

### Tâche 9 : recette et compte rendu

- [ ] Play solo avec `TimeScale` 0,25 : une partie gagnée (chaque panne une fois, par `DebugBridge` `ForceBreakdowns`), une partie perdue par collision, une partie quittée (retour au quai), deux parties de suite.
- [ ] Tous les tests verts (anciens + nouveaux) ; console sans erreur ; `Map` 833 / 22 ; aucun RemoteEvent autre que `PlayerAction` (si validé) ; relecture par l'agent `roblox-reviewer`.
- [ ] Compte rendu (`CLAUDE.md` §6, §13) ; **non testé : multijoueur réel, mobile réel** ; Ctrl+S seulement après validation.
