# V0.3 Phase 4 — Le monstre (V1) : plan d'implémentation

> **Pour les agents :** exécuter avec `superpowers:executing-plans` (ou `subagent-driven-development`), une tâche à la fois, cases `- [ ]`.
> **Statut : décisions M1 à M4 VALIDÉES par Valentin le 5 décembre 2026 (M5 à M12 : recommandations appliquées par défaut) ; exécution en ligne (une seule conversation).** Conversation « Systèmes de jeu ».

**Objectif** : sur le pont, pendant la survie, un monstre géant perché sur les toits qui surveille **un wagon à la fois**, regarde par les fenêtres, balaie le pont de son faisceau, réagit au bruit et frappe les joueurs repérés, avec **un signal et une parade pour chaque comportement** et des faux signaux, rythmé par un **directeur** serveur. Silhouette en formes simples.

**Architecture** : deux étages, comme *Alien: Isolation* (`conception.md` §5).
1. **Directeur** (`MonsterDirector`, serveur, logique pure) : jauge de menace, cycle montée → pic → répit (*Left 4 Dead*), agressivité selon le palier de joueurs et le temps restant ; il **choisit l'action suivante**, jamais une cible.
2. **Monstre** (`MonsterService`, serveur) : machine à états (perché, saut, regard par une fenêtre, balayage du pont, frappe, faux signal) ; il ne repère un joueur **que par ses deux sens** (faisceau + ligne de vue, bruit).
Le serveur publie un **état atomique** (attribut JSON `Monster`, numéro `Seq`, heures de début/fin de chaque action) ; le client **calcule la pose** (corps, faisceau) avec le même module pur que le serveur (`MonsterPose`), comme `DoorSync` pour les portes : rien n'est animé par image côté serveur, un joueur qui rejoint voit juste, rien ne peut être manqué par fusion d'attributs (`CLAUDE.md` §8, décision 6).

**Tech** : Luau `--!strict`, `Signal`, `RaycastParams`, banc `ServerStorage.UnitTest` (skill `rbx-unit-test`), horloge et hasard injectés (`Now`, `Random`) dans tout ce qui est testé.

**Spec** : `docs/conception.md` §4 (pont, abris), §5 (monstre), §6 (lampes, planches, bruit, première traversée calme), §7 (frappe = mise à terre, phase 5), §8 (agressivité par palier, recalcul), §13 (course, sous-titres) ; `CLAUDE.md` §4 (RemoteEvent), §5 (accessibilité, réglages), §12 (phase 4).

## Global Constraints

- Place en ligne uniquement (`placeId 137362623389121`, `persistedToCloud = true`) ; ligne « Partie : le monstre (V0.3 phase 4) » dans `docs/en-cours.md` (faite le 5 déc., commit 072dff6).
- Sauvegarde `ServerStorage.Backups.V0_3_Phase4_avant` (`ServerScriptService` sans `Backups`, `ReplicatedStorage.Shared`, `StarterPlayerScripts`, `ServerStorage.UnitTest`) avant toute modification.
- **Carte inchangée** : `Workspace.Map` = **833 parts, 22 lumières** ; `Workspace.Pont` = **270 parts** au repos. Le monstre et ses effets sont créés **à l'exécution** (serveur : rien de physique ; client : silhouette locale).
- Serveur = autorité sur la détection, la frappe et ses effets. Le client n'affiche que. **Aucun RemoteEvent nouveau** ; une seule extension possible de `PlayerAction`, si M3 est validé.
- Toutes les valeurs dans `MonsterDefinitions` ; durées × `TimeScale` (même sens que `RepairDefinitions` : 0,25 = 4 fois plus rapide).
- **Texte joueur en anglais** ; aucun clignotement > 2,5 Hz ; `GuiService.ReducedMotionEnabled` coupe les secousses de caméra.
- **Pas de mort** (phase 5) : la frappe a un effet provisoire (M1) branché sur un seul point d'entrée que la phase 5 remplacera.
- Pas de son non vérifié (M4) ; aucun asset externe ; la silhouette est faite de parts Studio, montrée en capture avant d'être gardée (`conception.md` §12).
- Testable seul dans Studio (`SoloWhenAlone`) ; **aucune validation multijoueur ni vrai mobile possible ici** : à dire dans le compte rendu.

---

## Ce que font les jeux de référence (règle `CLAUDE.md` §3)

| Question | Référence | Ce qui marche, et pourquoi | Pour LAST STOP |
|---|---|---|---|
| Qui décide quand le monstre attaque ? | **Alien: Isolation** : un « directeur » qui sait où est le joueur et une IA du monstre qui doit le trouver avec ses sens ; une **jauge de menace** monte avec la proximité et la ligne de vue, et le directeur **éloigne** le monstre quand elle est au plus haut ([Game Developer, *The Perfect Organism*](https://www.gamedeveloper.com/design/the-perfect-organism-the-ai-of-alien-isolation), [*Revisiting the AI of Alien: Isolation*](https://www.gamedeveloper.com/design/revisiting-the-ai-of-alien-isolation)). Critique connue : certains joueurs trouvent injuste que le monstre sache ce que ses sens ne détectent pas ([Game Studies, Švelch](https://gamestudies.org/2002/articles/jaroslav_svelch)) | La peur vient du rythme (des moments de répit rendent le retour du monstre plus fort) ; l'équité vient des sens | Directeur = jauge + choix de l'action, **jamais de cible**. Le seul « coup de pouce » possible (M7) passe par un saut, donc **signalé** (BOUM) |
| Rythme d'une partie | **Left 4 Dead** : cycle *Build Up → Peak → Relax*, l'intensité est suivie par joueur ([Valve, Mike Booth, *AI Systems of L4D*](https://cdn.fastly.steamstatic.com/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf), [Valve Developer Wiki, Director Scripts](https://developer.valvesoftware.com/wiki/Left_4_Dead_2/Scripting/Director_Scripts)) | Jamais de pression constante (épuisante, donc moins effrayante) ; les répits sont garantis | Trois états du directeur : **montée**, **pic**, **répit** (pas de frappe pendant le répit) |
| Un géant qui surveille une zone pendant qu'on répare | **Pressure**, rencontre *Searchlights* : réparer des générateurs dans une salle balayée par des projecteurs ; **chaque réparation les accélère** ; on s'abrite derrière caisses et casiers ; après le signal sonore, **environ 3 s** avant d'être tué ([Urbanshade Wiki](https://urbanshade.org/Searchlights), [Pro Game Guides](https://progameguides.com/roblox/how-to-get-every-grand-encounter-in-pressure/) ; wikis de fans, chiffres à confirmer en jeu) | Exactement notre boucle (réparer sous un faisceau). Le faisceau visible rend la règle lisible en une seconde ; l'accélération par réparation fait monter la tension sans compte à rebours affiché | Balayage du pont et regard par les fenêtres **visibles de tous** ; frappe annoncée avec un délai d'esquive (1,4 à 2,2 s, M1) ; option « chaque réparation l'accélère » (M8) |
| « Ne plus bouger » | **DOORS**, *A-90* : panneau Stop, il faut tout arrêter, **y compris la caméra** ([Ginx](https://www.ginx.tv/en/doors-a90), [rblxguide](https://rblxguide.com/games/doors/entities/a-90), sources de fans). Jeux « 1, 2, 3, soleil » Roblox : les guides de développeurs conseillent une **photo de la position + 0,1 à 0,2 s de grâce** à cause de la latence, plutôt que « vitesse > 0 = mort » ([guide non officiel](https://roblox-red-light-green-light-script.pages.dev), [DevForum](https://devforum.roblox.com/t/squid-game-red-light-green-light-game/1492673)) | Règle apprise en un essai ; mais compter la caméra est injouable sur mobile, et une détection sans tolérance paraît injuste (lag) | Seul le **déplacement du personnage** compte (pas la caméra) ; **grâce** puis **seuil de déplacement** mesuré par le serveur depuis une photo (valeurs ci-dessous) |
| Un monstre qui entend | **DOORS**, *Figure* : aveugle, attiré par les pas et les interactions ([Droid Gamers](https://www.droidgamers.com/guides/doors-figure-entity-guide/)) ; **Lethal Company**, *Eyeless Dog* : attiré par le son, devine mal la position exacte ([Game8](https://game8.co/games/Lethal-Company/archives/439006), [Pro Game Guides](https://progameguides.com/lethal-company/how-to-deal-with-eyeless-dogs-in-lethal-company/)) ; *Forest Keeper* : voit de très loin mais pas large, on casse la ligne de vue derrière un abri ([Twinfinite](https://twinfinite.net/guides/beat-forest-keeper-lethal-company/)) | Le bruit donne un **choix** au joueur (vite et bruyant, ou lent et discret) ; l'ouïe imprécise laisse une chance | Le bruit **tourne le monstre vers un wagon ou un côté**, il ne désigne pas un joueur. Course = bruit (M3) |
| Prévenir que le danger approche | **Dead by Daylight** : rayon de terreur, battement de cœur qui s'accélère, option visuelle d'accessibilité ([wiki DbD](https://deadbydaylight.wiki.gg/wiki/Terror_Radius), [PCGamesN](https://www.pcgamesn.com/dead-by-daylight/terror-radius-update-bhvr-horror-game)) | Un signal continu et gradué, doublé en visuel pour les sourds | Pas sur le toit qui se déplacent, BOUM du saut, grondement du balayage, grognement de la frappe : **sous-titres directionnels** (existants dans `RepairClient`) + faisceau visible |
| Faux signaux | **DOORS** : lumières qui vacillent sans *Rush* (déjà dans `conception.md` §5) | Empêche la routine, sans tricher : le faux signal ne tue jamais | Faux pas, faux BOUM, faisceau qui s'allume sans regard ; plus fréquents en montée et en répit |

**À retenir pour `conception.md` §9** (par « Direction du projet ») : *Pressure* prouve qu'une boucle « réparer sous un faisceau qui accélère » tient sur Roblox ; une détection « ne plus bouger » doit tolérer la latence.

---

## Décisions à valider (un chef de projet)

Ma recommandation en premier. Les **M1 à M4** changent la nature du jeu ou la sécurité ; les **M5 à M12** sont des choix par défaut que j'applique sauf avis contraire.

| # | Question | Recommandation | Alternatives |
|---|---|---|---|
| **M1** | **Que fait une frappe tant que la mort (phase 5) n'existe pas ?** | **« Sonné » provisoire** : le joueur touché tombe 3 s (immobile, écran assombri, sous-titre), **lâche l'objet porté** (la batterie fait son BANG), garde sa lampe ; puis **8 s d'immunité**. Le serveur compte les coups (`MonsterHits` sur le joueur). Un seul point d'entrée `MonsterService.Hit` (signal), que la phase 5 remplacera par « à terre ». Pourquoi : on peut tester la peur et l'esquive sans inventer la mort | (b) Mort Roblox + réapparition dans le wagon B (déjà géré par `MatchService`) : punitif sans relevé, contredit §7. (c) Aucun effet, simple compteur : on ne sent rien au test |
| **M2** | **Le monstre frappe-t-il à l'intérieur d'un wagon ?** (§5 : regard par la fenêtre ; §7 : on est mis à terre « dans un wagon comme sur le pont » ; mais « bras passé par les fenêtres » est noté « plus tard ») | **Oui, par la fenêtre où il regarde** : joueur repéré en bougeant dans le faisceau → grognement, faisceau qui vire au rouge, **délai d'esquive** (M1 : 1,4 à 2,2 s selon le palier) → le bras passe par la vitre (sans la casser en V1) et frappe s'il est **encore dans le faisceau et en ligne de vue**. Parade : sortir du cône, se mettre contre la paroi entre deux fenêtres, ou avoir condamné la fenêtre. Pourquoi : 80 % du temps se passe à l'intérieur (§4) ; sans menace dedans, la règle « 1, 2, 3, soleil » n'a pas de conséquence | (b) Pas de frappe dedans : il « marque » le wagon (saut immédiat, BOUM, pic de menace) ; tension indirecte seulement |
| **M3** | **La course** (reportée en phase 4, D10 ; §4 : 20 studs/s ; §13 : bouton mobile) | **Ajouter une 3ᵉ action à `PlayerAction` : `Sprint` (marche ↔ course)**. Le serveur règle la vitesse (refusée avec la batterie, en survie seulement, même limite de fréquence) ; **Maj gauche** sur PC, **bouton « Run »** sur mobile. Le serveur **mesure** la vitesse réelle : au-delà de 18 studs/s, le joueur fait du bruit (rayon 25 studs), qu'il triche ou non. Modifie la liste des RemoteEvent autorisés (`CLAUDE.md` §4) : **validation explicite demandée** | (b) Course 100 % client (vitesse locale) + bruit mesuré par le serveur : aucun RemoteEvent touché, mais le serveur ne connaît plus la vitesse « officielle ». (c) Reporter encore la course |
| **M4** | **Les signaux sonores** (BOUM, pas, grondement, grognement) | **Sous-titres directionnels + faisceau + légère secousse de caméra** en phase 4 ; chaque signal émet un événement prêt pour l'audio (`MonsterJumpLand`, `MonsterSteps`, `MonsterSweepStart`, `MonsterGrowl`…, comme les portes). **Vrais sons dans une courte étape « Décor » avant le test réel ★** (sons de la bibliothèque Roblox, chargement vérifié). Pourquoi : la phase 8 est trop tard pour juger la peur au test ★ | (b) Quelques sons provisoires vérifiés dès cette phase (je les chercherais et vérifierais par chargement réel) |
| M5 | Arrachage des planches par le monstre (§6 : « phase 4 » ; §5 : « plus tard ») | **Pas en V1** : avec 4 planches pour 20 fenêtres, condamner ne bloque jamais le monstre ; on verra au test ★ | L'ajouter (une fenêtre condamnée tient N regards) |
| M6 | Lampe allumée | **Elle attire** : une lampe allumée derrière une fenêtre du wagon surveillé rend cette fenêtre **prioritaire** pour le prochain regard. Le repérage reste « bouger dans le faisceau » | Lampe allumée dans le faisceau = repéré même immobile (plus dur) |
| M7 | Coup de pouce du directeur | **Léger** : quand il décide un saut, 60 % de chances de choisir le wagon où il y a le plus de joueurs ; toujours annoncé par le BOUM | Aucun : seuls les bruits l'orientent (plus juste, mais il peut surveiller un wagon vide longtemps) |
| M8 | Les réparations l'accélèrent (*Pressure*) | **Oui, léger** : chaque panne réparée raccourcit ses pauses de 8 % | Non |
| M9 | Pendant les 18 s du départ (frein relâché) | **Pic forcé** : balayages du pont rapprochés (ceux qui reviennent du B doivent courir et s'abriter), comme la fin de §5 « balayages plus rapides, frappe plus vite » | Rythme normal |
| M10 | Portes ouvertes du pont (D2) face au monstre | **Inchangées** : il ne regarde que par les **10 fenêtres latérales** de chaque wagon ; un joueur dans l'encadrement d'une porte compte **dehors** (visible au balayage) | Regard aussi par les portes |
| M11 | **Abris sur le pont** (§5 : « piliers, débris ou ses pattes ») : les débris actuels entre les wagons font **1 à 2 studs** de haut (mesuré), un avatar en fait ~5 | **Demander au « Décor »** 4 à 6 abris de 5 à 6 studs entre les deux wagons (caisses empilées, bloc de béton, morceau de pilier), en parallèle. En attendant, la recette utilise 3 abris provisoires dans `Workspace.Provisoire`. Les pattes de la silhouette sont **visuelles** (client) : elles ne protègent pas en V1 | Abris créés par cette phase à l'exécution |
| M12 | Visage de la silhouette provisoire | **Yeux-phares** (piste de §5, « Proposé ») : deux disques blancs d'où part le faisceau ; c'est ce qui rend la mécanique lisible | Deux yeux blancs simples, faisceau partant de la tête |

### Valeurs proposées (`MonsterDefinitions`, réglables sans décision)

| Réglage | Faible (1 joueur) | Moyenne (2-3) | Élevée (4-6) |
|---|---|---|---|
| Pause entre deux actions | 14 à 20 s | 9 à 14 s | 6 à 10 s |
| Regard par une fenêtre : balayage puis fixation | 3 s + 4 s | 2,5 s + 5 s | 2 s + 6 s |
| Balayage du pont : grondement puis un passage | 2 s + 8 s | 2 s + 6,5 s | 2 s + 5 s |
| Délai d'esquive de la frappe | 2,2 s | 1,8 s | 1,4 s |

- **Saut** : 2,5 s (BOUM à l'atterrissage), puis 3 s de pas sur le toit.
- **Détection « bouger »** : grâce 0,35 s après le début de la fixation, puis repéré si le personnage s'est déplacé de plus de **1,5 stud** (horizontal) en **0,6 s** ; cône de 14° (demi-angle) et portée 45 studs depuis la fenêtre. **Balayage** : cône de 10°, portée 130 studs, repéré si **visible** (bouger ou non) et hors d'un wagon.
- **Frappe** : portée 130 studs depuis le corps (toute la voie entre les wagons, §5) ; touche si, à l'impact, la cible est encore visible (même règle que le repérage, sans condition de mouvement).
- **Directeur** : menace +0,4 par joueur repéré, +0,3 par frappe, +0,15 par bruit entendu, −0,02/s ; **pic** à 0,75 (15 s), puis **répit** 25 s (pas de regard ni de balayage ni de frappe, seulement pas et faux signaux, pauses ×1,5). Temps : pauses ×0,85 après la moitié du compte à rebours, ×0,7 et délai d'esquive −0,2 s dans les 2 dernières minutes.
- **Première traversée calme** (§6) : aucune action dangereuse tant qu'aucun joueur n'est entré dans le wagon A **+ 8 s**, et au plus **45 s**.
- **Faux signaux** : 15 % des actions en montée, 35 % en répit.
- **Ouïe** : le monstre entend un bruit si sa source est à moins de **1,5 × sa portée** de lui ; le directeur, lui, est informé de tous les bruits (menace) et peut décider un saut vers le wagon bruyant (60 %).
- **Recalcul** (§8) : si des joueurs partent, le palier d'agressivité est recalculé au prochain choix d'action.

---

## Fichiers

| Fichier | Rôle | Nouveau / modifié |
|---|---|---|
| `ReplicatedStorage.Shared.MonsterDefinitions` | Réglages ci-dessus, textes anglais (sous-titres), `validate()` | nouveau |
| `ReplicatedStorage.Shared.MonsterRules` | Logique pure : cône de vue, détection de mouvement (photos), résolution de la frappe, palier d'agressivité, facteur temps | nouveau |
| `ReplicatedStorage.Shared.MonsterPose` | Pur, partagé serveur/client : à partir de l'état publié et d'une heure, position du corps (perché, saut en arc) et du faisceau (origine, direction) | nouveau |
| `ServerScriptService.Services.MonsterDirector` | Pur : jauge de menace, montée/pic/répit, calme du début, choix pondéré de l'action suivante (avec `Random` injecté) | nouveau |
| `ServerScriptService.Services.MonsterService` | Machine à états du monstre, sens (vue par raycast, ouïe), frappe, effet provisoire (M1), publication `Monster` | nouveau |
| `StarterPlayerScripts.MonsterClient` | Silhouette provisoire locale, faisceau (cône + `SpotLight`), sous-titres, secousse légère, effet « sonné » | nouveau |
| `StarterPlayerScripts.Subtitles` (ModuleScript) | Affichage des sous-titres directionnels **extrait de `RepairClient`**, partagé par les deux | nouveau |
| `RepairClient` | Utilise `Subtitles` ; bouton « Run » + Maj (si M3) | modifié |
| `CarryService` | Action `Sprint` (si M3), vitesses marche/course/batterie au même endroit | modifié |
| `RepairDefinitions` | `Speeds.Run = 20`, textes `RunButton` | modifié |
| `ServerMain`, `ServiceRegistry`, `DebugBridge` | Assemblage ; commandes `MonsterState`, `MonsterForce(action, arg)`, `MonsterMenace(v)`, `MonsterPause(on)` (Studio seulement) | modifié |
| `ServerStorage.UnitTest.Cases` | `MonsterRules_Test`, `MonsterPose_Test`, `MonsterDirector_Test`, `MonsterService_Test`, `Sprint_Test` | nouveau |

État répliqué (sans RemoteEvent) : attribut JSON `Monster` sur `ReplicatedStorage.Match` : `{ Seq, Wagon, Action, T0, T1, Window?, Side?, Target?, Fake? , Tier }` (aucune information que les sens du monstre n'ont pas déjà). Attributs joueur : `MonsterHits`, `Stunned` (heure de fin).

---

## Review Focus

1. **Latence** : un joueur s'arrête sur son écran quand le faisceau se fixe, mais le serveur le voit encore glisser un instant → il ne doit **pas** être repéré (grâce + seuil). → test tâche 1 (`hasMoved` sous le seuil pendant la grâce = faux).
2. **La cible quitte le serveur, meurt, réapparaît ou change de wagon pendant le délai d'esquive** → la frappe se termine sans erreur et ne touche personne d'autre. → test tâche 5.
3. **Toutes les fenêtres d'un côté (ou d'un wagon) condamnées** → le monstre choisit une autre fenêtre, un autre côté ou saute ; jamais bloqué. → test tâche 4.
4. **Partie suivante** : plus d'état `Monster`, plus d'effet « sonné », vitesses rendues, calme du début rejoué. → test tâche 3 et recette.
5. **Joueur dans l'encadrement d'une porte ou collé à la vitre dehors** : compté dehors, visible au balayage, pas « dedans » au regard par la fenêtre. → test tâche 4.

---

### Tâche 0 : préalables

- [ ] `list_roblox_studios` : `persistedToCloud = true`, `placeId 137362623389121`, mode Édition.
- [ ] Sauvegarde `ServerStorage.Backups.V0_3_Phase4_avant` (voir Global Constraints).
- [ ] Mesures de départ : Map 833 parts / 22 lumières, Pont 270 ; suite de tests 163/163 en Play (`require(game.ServerStorage.UnitTest.RunUnitTest)(nil, 240)`).
- [ ] Mesurer la limite réelle de `SpotLight.Range` (de mémoire 60 studs, non indiqué dans la doc consultée) : elle fixe ce que le faisceau éclaire ; le cône visible est une part à part.

### Tâche 1 : `MonsterDefinitions` + `MonsterRules` (pur, TDD)

**Interfaces — Produces :**
- `MonsterDefinitions.Tiers : { { MaxPlayers, Idle: {number, number}, PeekScan, PeekFix, SweepRumble, SweepPass, Windup } }`, `.Detect`, `.Strike`, `.Director`, `.Texts`, `.Settings.TimeScale`, `validate(defs?) -> (boolean, {string})`.
- `MonsterRules.tierFor(players: number, defs) -> number` ; `inCone(origin: Vector3, dir: Vector3, halfAngleDeg: number, range: number, point: Vector3) -> boolean` ; `hasMoved(samples: {{t: number, p: Vector3}}, since: number, window: number, threshold: number) -> boolean` ; `timeFactor(fractionElapsed: number, remaining: number, defs) -> (idleMul: number, windupDelta: number)` ; `strikeLands(visibleAtImpact: boolean, insideWagon: boolean, kind: "Peek" | "Sweep") -> boolean`.

- [ ] Tests `MonsterRules_Test` : palier 1→1, 3→2, 6→3, 0→1 ; `inCone` vrai sur l'axe, faux à 15° pour 14°, faux au-delà de la portée ; `hasMoved` faux pour 1,4 stud en 0,6 s, vrai pour 1,6 ; faux si tout le déplacement est avant `since` (grâce) ; `timeFactor` 1/0 au début, 0,85 après la moitié, 0,7/−0,2 sous 120 s ; `strikeLands` : regard par fenêtre touche seulement visible et dedans, balayage seulement visible et dehors.
- [ ] Tests `MonsterDefinitions_Test` : `validate()` vrai ; faux si un palier manque, un délai ≤ 0, un texte manquant.
- [ ] Voir ROUGE (modules absents), écrire, voir VERT, suite complète verte.

### Tâche 2 : `MonsterPose` (pur, partagé, TDD)

**Interfaces — Produces :** `MonsterPose.at(state: MonsterState, t: number, frames: { A: CFrame, B: CFrame }, windows: { [string]: CFrame }) -> { Body: CFrame, Eye: Vector3, BeamDir: Vector3?, BeamOn: boolean }` ; `export type MonsterState` (champs de l'attribut `Monster`).
- Perché : corps au-dessus du centre du toit du wagon (`frame * (0, RoofHeight, 0)`, RoofHeight mesuré en tâche 0, ~8,6 au-dessus du repère du plancher) ; saut : arc entre les deux toits sur `T0..T1` ; regard : œil à 8 studs dehors et 4 au-dessus de la fenêtre, faisceau qui balaie ±25° pendant `PeekScan` puis vise le centre de la fenêtre et l'intérieur ; balayage : œil au bout du toit côté pont, lacet de −60° à +60° sur `SweepPass`.
- [ ] Tests `MonsterPose_Test` : œil sur la fenêtre pendant la fixation ; faisceau dirigé vers l'intérieur du wagon ; au milieu d'un balayage, faisceau dans l'axe de la voie ; corps à mi-hauteur de l'arc au milieu d'un saut ; `BeamOn` faux pendant un saut. Mêmes valeurs à l'appel répété (déterministe).
- [ ] ROUGE → VERT.

### Tâche 3 : `MonsterDirector` + squelette de `MonsterService` (perché, saut, pas, calme du début, cycle de vie)

**Interfaces — Consumes :** tâches 1-2, `BridgeService:GetFrame/IsInside`, `RepairService:GetWindows()`, `MatchService.PhaseChanged`. **Produces :** `MonsterDirector.new(defs, rng)` avec `:OnEvent(kind: "Spotted" | "Strike" | "Noise", t)`, `:Update(t, ctx) `, `:NextAction(t, ctx) -> { Action: string, Wagon: string?, Fake: boolean }` (`ctx` = palier, temps restant, réparations faites, joueurs par wagon, calme fini) ; `MonsterService.new(defs, { Bridge, Repair, Carry, StateFolder, Now?, Rng?, GetCharacter?, IsPlaying? })`, `:SetupMatch(roster)`, `:StartSurvival()`, `:Freeze()`, `:Cleanup()`, `:Step(dt)`, signaux `Spotted(id, kind)`, `Hit(id)`, `Signal(name, pos)`.
- [ ] Tests `MonsterDirector_Test` : aucune action dangereuse avant la fin du calme (45 s max, ou entrée dans le A + 8 s) ; la menace monte puis déclenche le pic ; après le pic, répit sans `Peek`/`Sweep`/`Strike` ; avec `Random.new(seed)` fixe, la suite d'actions est la même ; pic forcé quand `DepartAt` est posé (M9) ; pauses ×0,92 par panne réparée (M8).
- [ ] Tests `MonsterService_Test` (horloge injectée) : `SetupMatch` ne publie rien de dangereux ; `StartSurvival` publie `Perch` ; un saut publie `Jump` puis `Perch` sur l'autre wagon à `T1` ; `Freeze` gèle l'état ; `Cleanup` efface `Monster` ; deux parties de suite : `Seq` repart et le calme est rejoué.
- [ ] Brancher dans `ServerMain` (Intro → SetupMatch, Survie → StartSurvival, Fin → Freeze, Quai → Cleanup), `ServiceRegistry.Monster`, commandes `DebugBridge`.
- [ ] ROUGE → VERT ; suite complète.

### Tâche 4 : les sens — regard par les fenêtres, balayage du pont, ouïe

- Vue : raycast de l'œil vers la tête **et** le torse de chaque joueur de la partie ; exclus : vitres (`Vitre`), personnages, faisceau ; une fenêtre `Boarded` n'est jamais choisie et une planche bloque le rayon. Regard : repéré si dedans, dans le cône, visible **et** `hasMoved` (photos du serveur à 10 Hz). Balayage : repéré si dehors (`not IsInside` des deux wagons), dans le cône, visible.
- Choix de la fenêtre : priorité à une lampe allumée derrière une fenêtre du wagon surveillé (M6), puis au côté du dernier bruit entendu, sinon au hasard parmi les non condamnées ; aucune → autre côté, puis saut.
- Ouïe : abonnement à `Carry.Noise`, `Repair.Noise` et à la course mesurée (M3) ; `Noise` → directeur, et le monstre se tourne (`Side` publié) si la source est à portée (1,5 × rayon).
- [ ] Tests (personnages factices posés par `GetCharacter`) : immobile dans le faisceau = pas repéré ; qui bouge = repéré ; qui bouge **hors** du cône = pas repéré ; derrière une planche = pas repéré ; dans l'encadrement d'une porte = dehors (Review Focus 5) ; balayage : visible derrière rien = repéré, derrière un abri = pas repéré ; 10 fenêtres d'un wagon condamnées → aucun `Peek` sur ce wagon (Review Focus 3) ; lampe allumée → fenêtre choisie ; bruit de dynamo dans le A, monstre sur le A → `Side` tourné vers la source.
- [ ] ROUGE → VERT ; suite complète.

### Tâche 5 : la frappe (M1, M2)

- Repéré → `Strike` publié (cible, `T0`, `T1 = T0 + délai d'esquive`) ; à `T1`, `strikeLands(visible, dedans, type)` ; touché → effet provisoire M1 (`Hit:Fire(id)`, `MonsterHits` +1, `Stunned` = heure de fin, vitesse 0 puis rendue, objet lâché via `Carry:Drop(id, "Hit")`), immunité 8 s.
- [ ] Tests : cible sortie du cône avant l'impact → manquée ; cible restée → touchée, objet lâché, vitesse rendue après 3 s ; cible partie du serveur / morte / réapparue pendant le délai → pas d'erreur, personne d'autre touché (Review Focus 2) ; immunité : pas de deuxième coup avant 8 s ; balayage : cible entrée dans un wagon avant l'impact → manquée.
- [ ] ROUGE → VERT ; suite complète.

### Tâche 6 : la course (M3)

- [ ] Tests `Sprint_Test` : `HandleAction(id, "Sprint")` bascule marche/course (16 ↔ 20) ; refusé avec la batterie ; prendre la batterie en courant → 10 ; lâcher → marche ; hors survie refusé ; limite de fréquence commune ; un autre texte d'action reste refusé.
- [ ] `CarryService` : action `Sprint` ; `RepairDefinitions.Speeds.Run = 20` ; mesure serveur de la vitesse → bruit `Run` (rayon 25) au plus toutes les 1,5 s.
- [ ] `RepairClient` : Maj gauche (maintenir) et bouton tactile « Run » au-dessus du saut (même placement calculé que Drop/Lamp).
- [ ] Mettre à jour `CLAUDE.md` §4 **seulement si un chef de projet le demande** (sinon le signaler à « Direction du projet »).

### Tâche 7 : `MonsterClient`, silhouette provisoire, sous-titres

- Silhouette locale (≤ 40 parts, anthracite mat, aucun script, `CanCollide/CanQuery/CanTouch` faux) : corps, tête ronde, yeux-phares blancs (M12), 4 longues pattes posées sur les côtés du pont, 2 bras ; pose lue dans `MonsterPose` à chaque image (une seule silhouette, coût mesuré en `RenderStepped`).
- Faisceau : cône translucide + `SpotLight` ; rouge pendant le délai d'esquive ; vacillement lent (≤ 2 Hz) pour les faux signaux.
- Sous-titres (anglais) via le nouveau module `Subtitles` : « Footsteps on the roof », « BOOM », « Low rumble », « Growl », flèche de direction depuis la position publiée ; secousse de caméra légère au BOUM, coupée si `ReducedMotionEnabled`.
- Effet « sonné » : assombrissement 3 s, sous-titre « You've been hit! ».
- [ ] `RepairClient` passe par `Subtitles` (même rendu qu'avant, vérifié en Play).
- [ ] Captures : silhouette perchée sur le A, regard par une fenêtre vu de l'intérieur, balayage vu du pont ; **montrées à un chef de projet** avant d'être gardées (`conception.md` §12).
- [ ] Mesure du coût client (ms/image) en Play PC et au simulateur 812×375.

### Tâche 8 : recette et compte rendu

- [ ] Play solo PC à `TimeScale` 0,25 : calme du début, saut, regard (immobile = rien, bouger = frappe esquivée puis frappe reçue), planche qui bloque, balayage (abri provisoire), bruit de la dynamo qui attire le regard, lampe qui attire, faux signal, pic forcé au départ, victoire et collision avec le monstre actif ; deux parties de suite (Review Focus 4). `TimeScale` remis à 1 (vérifié).
- [ ] Suite complète verte, console propre (hors « 2 porte(s) recalée(s) » connu), Map 833/22, Pont 270 au repos, un seul RemoteEvent (`PlayerAction`).
- [ ] Relecture du code avec la grille `roblox-reviewer` ; corrections.
- [ ] Compte rendu (`CLAUDE.md` §6, §13) avec ce qui n'est **pas** testé : multijoueur réel, vrai mobile, latence réelle (simulateur réseau seulement : `rbx-network-simulator`, 4G).
