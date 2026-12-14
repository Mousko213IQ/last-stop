# Chantier 4 : levier du conducteur à reconstruire — plan

> Conversation « Systèmes de jeu » (Opus, effort élevé), 14 déc. 2026. Exécution : en ligne, tâche par tâche, dans cette conversation (superpowers:executing-plans), tests d'abord.

**But** : le levier de la cabine (`Wagon_1.Cabine.Levier`, chantier 3) est démonté à chaque partie et remplace la panne « Frein bloqué » (option L2, décidée le 8 déc. par Valentin, validée par Abderrahim).

**Spécification** : `docs/conception.md` §6 (« Les pannes », « Levier du conducteur », « Anti-troll du départ », « Réparations ») et §8.

**Architecture** : le levier devient une réparation **toujours présente**, de type `Lever`, mise en tête de `st.Breakdowns`. Tout ce qui compte les pannes continue de marcher sans changement : tableau de bord, `allRepaired` (le levier ne se tire qu'une fois tout réparé), état publié, pauses du monstre « −8 % par panne réparée » (M8 : `MonsterService` compte la liste `Repaired` publiée), signal `RepairDone`. Les pannes tirées au hasard ne sont plus que `Fuses` et `Battery`. Le levier modifié est celui de la **copie du pont** (`BridgeService`), à l'exécution ; le train de la gare et la carte ne changent pas.

## État vérifié (14 déc.)

- Studio en ligne : `placeId 137362623389121`, `persistedToCloud = true`, mode Édition.
- Carte 890 parts / 22 lumières ; train 530 ; pont 294. 18 sauvegardes (dernière : `V0_3_Retours14dec_avant`).
- Suite de tests en Play : **373/373**.
- Levier (repère local du wagon A sur le pont) : `Socle` (−27,6 ; 0,3 ; −5,75), `Poignee` à 4,08 de haut, `Bielle`, `Goupille`, 3 `Silhouette_*` invisibles (attribut `SilhouetteDe`), `Point_Invite` (−26,6 ; 2,2 ; −5,75). Pièces sans collision.
- Wagon B : 14 paires de sièges, **toutes tournées vers +X**, assises pleines jusqu'au sol (pas d'espace dessous) ; 6 porte-bagages à 8,6 de haut, |z| = 10,2, profonds de 1,6 : x [−30,7 ; −22,1], [−9,7 ; 9,9], [22,3 ; 30,9].

## Contraintes générales

- Aucune RemoteEvent ni action `PlayerAction` nouvelle : invites `ProximityPrompt` contrôlées par le serveur (`CLAUDE.md` §4).
- Toutes les valeurs dans `RepairDefinitions` ; textes joueur en anglais ; commentaires et journaux en français.
- Ne touche pas aux sons (`MonsterSounds`, `MonsterClient`), ni à `Workspace.Pont`, ni aux assets, ni à la carte (signature inchangée : 890 / 22).
- Sauvegarde `ServerStorage.Backups.V0_3_Levier_avant` (scripts touchés) avant la première modification.
- Pas de publication, de Ctrl+S ni de commit sans accord ; PR depuis le worktree `systemes-chantier4-levier`.

## Décisions à valider (recommandation en premier)

| # | Question | Recommandation | Autre option |
|---|---|---|---|
| **D1** | « Bielle sous un siège » : les assises sont des blocs pleins jusqu'au sol | **Au sol dans l'espace pour les jambes devant l'assise, côté fenêtre**, à moitié cachée par le dossier de la rangée suivante ; la paire est **protégée** (jamais arrachée). Paires possibles : les 3 du wagon B qui ne sont ni « paire principale » d'une fenêtre (sinon on fausserait la règle des fenêtres dégagées du 1-2b) ni une place de l'intro : `R1_NegZ`, `R6_NegZ`, `R6_PosZ`. Une paire trop près d'un objet de la partie (casier, boîte, planche : < 1,5 stud) est écartée ; s'il n'en reste aucune, la bielle va dans un porte-bagages | Creuser des sièges : touche la carte (Décor), hors chantier |
| **D2** | Siège ou porte-bagages pour la bielle | **50 / 50** | Pondérer vers les sièges (plus visibles) |
| **D3** | Porte-bagages : objet posé dessus (8,7 de haut, |z| = 9,7) ; une invite de 7 studs est hors de portée depuis l'allée (8,4 studs) | **Invite à 10 studs pour un objet en porte-bagages** (`RepairDefinitions.Lever.RackPromptDistance`), contrôle serveur à 12 inchangé. 8 emplacements, des deux côtés ; bielle et goupille jamais au même | Pendre les objets sous le porte-bagages : moins crédible |
| **D4** | Durées | **Poser une pièce : 1,5 s** (comme un fusible), seul. **Réarmer : 15 s** seul (l'ancienne manivelle), 2 joueurs max à −15 % chacun (~8,8 s à deux). **Tirer : 3 s**, seul, puis 18 s chiffrées (inchangés) | — |
| **D5** | « Très bruyant » | **Bruit du réarmement à 45 studs toutes les 2 s** (dynamo 30, course 25, batterie lâchée 60) | 60 (comme la batterie lâchée) : le monstre l'entendrait de tout le pont |
| **D6** | Indices | Silhouettes des pièces manquantes **ambre, semi-transparentes (0,6), matériau Neon** (lisibles dans la cabine en éclairage de secours) ; tableau de bord : « ! DRIVER'S LEVER » jusqu'au réarmement ; carnet : « Lever handle: locker %d, code %s » | Silhouettes grises sans lueur (moins lisibles dans le noir) |
| **D7** | Invites sur le levier | Une seule à la fois sur `Point_Invite` : « Fit part » (tant qu'il manque une pièce ; objet porté qui n'est pas une pièce manquante → « You need a lever part. ») → « Rearm lever » (maintien serveur) → « Pull lever » (3 s). Avant que les pannes soient réparées, tirer donne « The lever won't budge. Check the dashboard. » | Une invite par pièce (3 invites empilées : confus) |
| **D8** | Noms joueur | « Lever handle », « Connecting rod », « Lever pin » ; objet de l'invite « Driver's lever » | — |

Aucune animation du levier tiré (noté « plus tard » dans `docs/en-cours.md`). L'asset Blender `brake-crank` (phase 9, Décor) devient inutile : à signaler à « Décor et ambiance », pas touché ici.

> **Écart à la construction (14 déc.)** : D1 et D2 sont gardés (paires `R1_NegZ`, `R6_NegZ`, `R6_PosZ`, 50 / 50). Mais le débris d'un siège arraché voisin débordait sur la bielle (6 parties sur 20 dans `WagonLayout_Test`). Déplacer la bielle après coup ne la laissait au pied d'un siège que 6 à 23 fois sur 100. Retenu : `RepairService:GetClearZones()` donne le rectangle de la bielle (± `Lever.ClearMargin` = 0,3 stud) et `BridgeService:PrepareSeats(..., clear)` détruit les pièces de débris qui le touchent. La règle des fenêtres du 1-2b est inchangée. Test : 20 parties, aucun débris sur la bielle.

## Fichiers

| Fichier | Changement |
|---|---|
| `ReplicatedStorage.Shared.RepairDefinitions` | `Kinds = { "Fuses", "Battery" }` ; paliers `Breakdowns` 0 / 1 / 2 et `LeverParts` 2 / 2 / 3 ; bloc `Lever` (pièces, emplacements, apparence) ; `Hold.Crank` → `Hold.Rearm`, `Hold.Brake` → `Hold.Pull`, `Hold.FitPart` ; `Workers.Rearm` ; `Noise.Rearm` ; retrait de `Slots.WagonA.BrakeLever` et `Slots.WagonA.Crank` ; textes ; `validate` adapté (`Breakdowns >= 0`) |
| `ReplicatedStorage.Shared.RepairRules` | `leverPieces`, `freeSeats`, `planLever` (pures, hasard injecté) |
| `ServerScriptService.Services.RepairService` | levier toujours présent : pièces cachées et silhouettes sur la copie, pièces dans le B, `FitLeverPart`, poste `Rearm`, frein final déplacé sur le levier, `GetProtectedSeats`, nettoyage qui remet le levier ; retrait de la manivelle |
| `ServerScriptService.Services.PropFactory` | `lever-handle`, `lever-rod`, `lever-pin` (tailles, couleurs, matériaux des pièces de la cabine) ; retrait de `brake-lever`, `crank-socket`, `brake-crank` |
| `ServerScriptService.Services.CarryService` | types portables `LeverHandle`, `LeverRod`, `LeverPin` (retrait de `BrakeCrank`) ; portée d'invite lue dans l'attribut `PromptDistance` de l'objet s'il existe |
| `ServerScriptService.ServerMain` | ajoute `repair:GetProtectedSeats()` aux places protégées avant `PrepareSeats` |
| `ServerScriptService.Services.DebugBridge` | `RepairInsertCrank` → `RepairFitLever`, état du levier dans `RepairState` |
| Tests (`ServerStorage.UnitTest.Cases`) | `Brake_Test` → `Lever_Test` ; adaptés : `RepairDefinitions_Test`, `RepairRules_Test`, `RepairService_Test`, `RepairStations_Test`, `RepairDisplay_Test`, `Planks_Test`, `PropFactory_Test`, `WagonLayout_Test` |

`RepairClient` n'a pas à changer : il affiche déjà toute barre de progression (`Progress`/`Workers` sur la part) et les sous-titres par clé de texte.

## Review Focus (cas qu'aucune règle n'énonce, à tester)

1. **Pièce lâchée hors du wagon B** (joueur à terre, objet lâché sur le pont) : elle reste ramassable, et la poser sur le levier marche toujours.
2. **Deux joueurs posent la même pièce en même temps** : un seul la pose, l'autre la garde en main.
3. **Mauvais objet en main** (fusible, planche, batterie) devant le levier : refusé, l'objet reste en main, sous-titre.
4. **Siège arraché à côté de la bielle** (débris d'une paire voisine) : aucun débris ne recouvre la bielle ; la paire protégée reste en place (10 parties tirées au hasard).
5. **Partie suivante** (retour au quai puis nouvelle partie) : levier de la copie remis entier au nettoyage, puis redémonté ; aucune pièce de la partie précédente ne traîne.

---

## Tâche 1 : réglages et règles pures

**Fichiers** : `RepairDefinitions`, `RepairRules`, tests `RepairDefinitions_Test`, `RepairRules_Test`.

**Produit** :
- `RepairDefinitions.Lever = { Parts = { "Handle", "Rod", "Pin" }, Kinds = { Handle = "LeverHandle", Rod = "LeverRod", Pin = "LeverPin" }, MapNames = { Handle = "Poignee", Rod = "Bielle", Pin = "Goupille" }, SeatChance = 0.5, RackPromptDistance = 10, Silhouette = { Color = Color3.fromRGB(255, 176, 60), Transparency = 0.6 }, SeatSlots = { { Pair = "Paire_R1_NegZ", Pos = Vector3.new(-27.7, 0, 8.5) }, { Pair = "Paire_R6_NegZ", Pos = Vector3.new(25.3, 0, 8.5) }, { Pair = "Paire_R6_PosZ", Pos = Vector3.new(25.3, 0, -8.5) } }, RackSlots = { 8 × Vector3 à y 8,7, |z| 9,7, x −27,5 / −5 / 5 / 27 } }`.
- `Tiers` : `{ MaxPlayers = 1, Breakdowns = 0, LeverParts = 2 }`, `{ 3, 1, 2 }`, `{ 6, 2, 3 }` (TrainTime 660 inchangé).
- `RepairRules.leverPieces(count: number, parts: { string }): { string }` : les `count` premières (2 → poignée + bielle, 3 → + goupille).
- `RepairRules.freeSeats(slots, pairs: { Pair }, keepouts: { Rect }, margin: number): { SeatSlot }` : emplacements dont la paire existe et est à ≥ `margin` de chaque emprise.
- `RepairRules.planLever(pieces, freeSeats, rackCount, seatChance, rng): { RodSeat: SeatSlot?, RodRack: number?, PinRack: number? }` : bielle au siège si `rng:NextNumber() < seatChance` et qu'il reste un siège libre, sinon porte-bagages ; goupille dans un porte-bagages différent de la bielle. La poignée va toujours dans un casier (tiré par le service).

**Tests (écrits d'abord, en échec)** :
- `RepairDefinitions_Test` : définitions livrées valides ; paliers 0/1/2 pannes et 2/2/3 pièces ; `Kinds` = Fuses, Battery ; `Hold.FitPart` 1,5, `Hold.Rearm` 15, `Hold.Pull` 3 ; `Workers.Rearm` = 2 à 0,85 ; `Noise.Rearm` 45 > `Noise.Dynamo` ; plus de `Slots.WagonA.BrakeLever` ni `Crank` ; `validate` refuse un palier à −1 panne, `LeverParts` hors [1, 3], un texte du levier manquant.
- `RepairRules_Test` : `leverPieces(2)` = { Handle, Rod } et `(3)` ajoute Pin ; `freeSeats` écarte une paire à 1,4 stud d'une emprise, garde à 1,6, écarte une paire absente ; `planLever` : graine fixe = même plan ; bielle et goupille jamais au même porte-bagages (200 graines) ; sans siège libre la bielle va en porte-bagages ; `seatChance` 1 → siège, 0 → porte-bagages.

Vérification : Play, `RunUnitTest("Repair")` → tous verts ; arrêt du Play.

## Tâche 2 : objets et transport

**Fichiers** : `PropFactory`, `CarryService`, `PropFactory_Test`, `Lever_Test` (créé ici).

**Produit** : `PropFactory.make("lever-handle" | "lever-rod" | "lever-pin")` → modèle avec `Body` (taille, couleur, matériau des pièces de la cabine : poignée 1,2 × 0,6 × 0,6 chrome, bielle 0,6 × 1,74 × 0,3 couchée, goupille 1,1 × 0,6 × 0,6 laiton), attribut `Kind`. `CarryService` : ces 3 `Kind` portables, nom lisible (`ItemNames`) ; `Register` utilise `item:GetAttribute("PromptDistance")` s'il est un nombre positif.

**Tests** : chaque nouvel objet repose sur sa base (boucle existante de `PropFactory_Test`) ; `Lever_Test` : une pièce enregistrée se ramasse, se lâche, se reprend ; invite à 10 studs si `PromptDistance = 10`, 7 sinon ; plus de `brake-crank` / `BrakeCrank`.

## Tâche 3 : mise en place de la partie

**Fichiers** : `RepairService` (`SetupMatch`, `Cleanup`, `GetProtectedSeats`, `_publish`, tableau de bord, carnet), `ServerMain` (places protégées), `Lever_Test`, `RepairService_Test`, `WagonLayout_Test`.

**Comportement** :
- `st.Breakdowns = { "Lever", <tirées> }` ; `forced` (tests, DebugBridge) ne choisit que parmi Fuses / Battery.
- Levier de la copie A : pièces de `leverPieces(LeverParts)` cachées (Transparency 1), leurs silhouettes visibles (D6) ; les autres pièces restent en place. État serveur `st.Lever = { Missing, Fitted }`, publié (`LeverMissing`, `LeverFitted`, sans l'emplacement des pièces).
- Poignée : dans un casier tiré parmi les 3 (même sortie à l'ouverture que l'ancienne manivelle) ; carnet « Lever handle: locker %d, code %s ».
- Bielle et goupille : posées selon `planLever` après les autres objets (emprises connues par `GetStationPoints`) ; objets en porte-bagages : attribut `PromptDistance = 10`. Les pièces ne sont pas des emprises (elles n'arrachent aucun siège).
- `GetProtectedSeats(): { B: { [string]: boolean } }` = la paire de la bielle si elle est au pied d'un siège ; `ServerMain.prepareSeats` l'ajoute aux places de l'intro.
- `Cleanup` : levier de la copie remis entier (pièces visibles, silhouettes invisibles).

**Tests** :
- `Lever_Test` : solo → 2 pièces manquantes (poignée, bielle), goupille visible, 2 silhouettes visibles ; 4 joueurs → 3 ; la poignée est dans le casier nommé par le carnet ; bielle au siège = paire rendue par `GetProtectedSeats`, sinon en porte-bagages avec `PromptDistance` 10 ; `Breakdowns[1] == "Lever"` ; tableau de bord « ! DRIVER'S LEVER » ; `Cleanup` remet le levier entier ; deux parties de suite (Review Focus 5).
- `RepairService_Test` : paliers (solo : Lever seul ; 2-3 : Lever + 1 ; 4-6 : Lever + Fuses + Battery) ; les codes ne sont pas publiés.
- `WagonLayout_Test` (vraie géométrie, 10 parties) : la paire de la bielle est intacte, aucun débris ne recouvre la bielle (Review Focus 4) ; chaque pièce est à portée d'invite depuis un point libre de l'allée ; `Point_Invite` à portée depuis l'allée du A ; `KINDS` = Fuses, Battery.

## Tâche 4 : poser, réarmer, tirer

**Fichiers** : `RepairService`, `Lever_Test` (reprend les cas de `Brake_Test`, qui est retiré), `RepairStations_Test`, `Planks_Test`, `RepairDisplay_Test`, `DebugBridge`.

**Comportement** :
- `FitLeverPart(id): boolean` (invite native « Fit part », `Hold.FitPart`) : refusé hors partie, trop loin (`HoldBreakDistance` de `Point_Invite`), objet qui n'est pas une pièce manquante (sous-titre `NeedLeverPart`, objet gardé) ; accepté : objet consommé et détruit, pièce de la copie visible, silhouette cachée, état publié.
- Poste à maintien `Rearm` (`HOLD_POINTS`), disponible quand toutes les pièces sont posées et pas encore réarmé ; 2 joueurs max ; bruit `Rearm` (45) toutes les `NoiseRepeat` s ; fin → `_repair("Lever")`.
- Frein final : l'invite « Pull lever » (`Hold.Pull`) est sur `Point_Invite`, active seulement après le réarmement et pendant la survie ; `BeginBrakeHold`, `EndBrakeHold`, `ReleaseBrake` inchangés sur le fond (un seul joueur, refus `BrakeLocked` tant qu'une panne reste, départ dans 18 s sans annulation), distance mesurée au levier de la copie.
- Une seule invite du levier active à la fois (D7).

**Tests (`Lever_Test`)** : mauvais objet refusé et gardé (Review Focus 3) ; deux joueurs, même pièce : une seule posée (Review Focus 2) ; pièce lâchée sur le pont, reprise puis posée (Review Focus 1) ; réarmer refusé tant qu'il manque une pièce ; 15 s seul, ~8,8 s à deux, 3ᵉ refusé ; progression conservée au relâchement ; bruit `Rearm` 45 ; tirer refusé avant le réarmement (invite inactive) ; avec une panne restante : `BrakeLocked` ; sinon `DepartAt = now + 18` ; un 2ᵉ joueur ne peut pas tirer pendant le maintien du 1er ; victoire si quelqu'un est dans le A à la fin du décompte, collision sinon ; BANG de la batterie inchangé.

## Tâche 5 : recette en Play solo et compte rendu

1. Suite complète en Play : tout vert (nombre de tests noté).
2. Partie solo **à vitesse réelle** pilotée par script (marche `Humanoid:MoveTo` à 16, maintiens réels, invites déclenchées côté serveur) — *fait autrement* : le pathfinding ne sort pas des copies du pont, le pilote se téléporte après une attente égale au temps de marche à 16 studs/s : quai → intro → pont → casier (code lu dans le carnet) → poignée → bielle → réarmement → tirer → 18 s → **victoire** ; **durée mesurée** (chemin optimal d'un script, pas d'un joueur humain).
3. Partie solo laissée filer jusqu'à la **collision** (`TimeScale` de la partie réduit pour le test, remis ensuite). — *fait avec `DebugBridge.RepairTrainIn(15)`* (train avancé), sans toucher au `TimeScale`.
4. Captures : levier démonté avec silhouettes, bielle au pied d'un siège, pièce en porte-bagages, levier réarmé. — *impossible* : le rendu 3D de Studio est absent (écran noir), comme au 1-2b ; état vérifié par lecture (transparences, couleurs, positions).
5. Console sans erreur ; signature 890 / 22 inchangée ; aucune RemoteEvent nouvelle (`PlayerAction` seule).
6. Compte rendu : fait / reste / testé (mode) / **non testé : 2 joueurs (réarmement à deux en vrai), mobile (portée des invites au doigt, lisibilité des silhouettes)**.
