# V0.3 Phase 1 — Quai et déroulé de la partie : plan d'implémentation

> **Pour les agents** : exécuter avec `superpowers:executing-plans`, une tâche à la fois, cases `- [ ]`.
> **Statut : CONSTRUIT ET VALIDÉ.** Plan validé dans ses choix par Valentin le 5 décembre 2026 ; phase construite et **validée par Valentin le 5 décembre** (47/47 tests à la validation). Conversation « Systèmes de jeu ». Le reste de ce document décrit le plan tel qu'il a été écrit avant la construction.

**Objectif** : une boucle de partie complète et rejouable, en formes provisoires : quai (compteur dans le wagon B) → départ (compte à rebours anti-blocage) → intro provisoire (fondu au noir + téléportation) → survie (vide pour l'instant) → fin → retour au quai → train suivant.

**Architecture** : deux machines séparées.
- `JourneyService` garde son rôle (train à quai, portes, sécurité du départ). Il reçoit une seule phase nouvelle, `Away` (« train en partie »), qui remplace le trajet vers Brume-sur-Rail dans l'enchaînement.
- Côté **quai** : `PassengerService` (qui est à bord) et les règles du départ (`BoardingRules`).
- Côté **partie** : `MatchService` (intro, survie, fin, retour). Il ne reçoit du quai **que la liste des joueurs du train**.

Cette séparation prépare la **cible « grand hall + un serveur réservé par partie »** (décidée le 5 décembre, voir « Après la phase 1 ») : plus tard, la téléportation interne de l'intro sera remplacée par une téléportation vers un serveur de partie, sans réécrire le reste.
L'état de la partie est répliqué comme celui du voyage : un attribut JSON atomique avec `Seq`. **Aucun RemoteEvent.**

**Tech** : Luau (`--!strict` pour les nouveaux modules), services existants, `Signal`, `JourneyState` (lecteur générique réutilisé pour `ReplicatedStorage.Match`), banc de tests unitaires intégré (`ServerStorage.UnitTest`, skill `rbx-unit-test` : aucun framework de test dans la place).

**Références** : `CLAUDE.md` §8, §9, §10, §12 ; `docs/conception.md` §2, §3, §13 ; décisions du 5 décembre ci-dessous.

## Décisions du 5 décembre 2026 (Valentin)

1. **On monte seulement dans le wagon B** ; ses portes côté quai s'ouvrent, celles du wagon A restent fermées et verrouillées. **La partie commence dans le wagon B.** Le wagon A n'est ouvert que sur le pont (pour redémarrer le train).
2. **Entrer dans le wagon B = prêt.** Départ **5 s** après que le train est plein (6/6) ou que tous les joueurs présents sont montés. Sinon, compte à rebours anti-blocage de **20 s**, qui ne démarre qu'à partir de **2 joueurs à bord** (choix de l'assistant entre 2 et 3 : 3 bloquerait les duos d'amis) et s'annule si on repasse sous 2.
   - **Solo** (minimum 1 joueur, conception §8) : prévu comme un **train solo** dans le futur hall (départ 5 s après être monté), comme les ascenseurs solo de DOORS. Le code accepte un réglage par train (`Capacity`, `MinToStart`) ; en phase 1, un seul train existe (le train d'équipe). Pour tester seul dans Studio : `MinToStart = 1` via le `DebugBridge`.
3. **Décompte affiché en haut de l'écran** (« 2/6 à bord · Départ dans 12 s »), lisible sur mobile. Un tableau 3D sur le quai pourra s'y ajouter plus tard (Décor).
4. **Point d'apparition** : un vrai `SpawnLocation` provisoire sur le quai (dans `Workspace.Provisoire`, hors carte validée) et celui du wagon désactivé (`Enabled = false`, réversible, aucune part en plus). À terme : **hall de gare** où l'on apparaît, relié au quai par un **couloir de 10 s de marche maximum** (6 à 8 s visés, ~100 à 130 studs) ; à construire par « Décor et ambiance ».
5. **Plateforme provisoire** pour l'arrivée de l'intro : d'accord.
6. **`AutoStart = true`** en fin de phase, après la recette.
7. **Cible : grand hall + serveurs de partie réservés** (modèle DOORS) ; la taille du serveur n'est pas modifiée maintenant (hall ~20 à 30 joueurs, partie 6).
8. **Durées provisoires** : survie 60 s, fin 10 s.

> Ces décisions modifient `docs/conception.md` (§2, §3, §4, §10, §13) : à y reporter depuis la conversation « Direction du projet ».
> **Hypothèse à confirmer** : `Wagon_2` (x > 0) = wagon B, `Wagon_1` = wagon A (`CLAUDE.md` §7 le note « à confirmer »).

## Contraintes globales

- Travail uniquement sur la place en ligne `placeId 137362623389121` (`persistedToCloud = true`) ; inscription dans `docs/en-cours.md` avant de modifier Studio.
- Sauvegarde `ServerStorage.Backups.V0_3_Phase1_avant` (scripts) avant toute modification.
- **Ne pas toucher au décor** : seule modification de `Workspace.Map` = `Enabled = false` sur le `SpawnLocation` du wagon 1. Signature **857 parts / 22 lumières** inchangée.
- Serveur = autorité sur qui est à bord, le départ, les téléportations et la fin. Le client n'affiche que.
- Toutes les valeurs réglables dans `MatchDefinitions` / `JourneyDefinitions` ; multiplicateur `TimeScale` respecté.
- Texte joueur en français ; pas de flash ; fondu au noir doux.

## Ce qu'on vérifie en priorité

1. **Un joueur qui meurt ou se réinitialise pendant la partie** réapparaîtrait au quai. → replacé au point de la partie (tâche 3).
2. **Tous les joueurs de la partie quittent le serveur** : la partie ne doit pas rester bloquée. → fin « Abandon », retour immédiat (tâche 4).
3. **Joueur dans l'encadrement d'une porte du wagon B au départ** : replacé dans le wagon par `DoorService` (testé en Phase 2), donc compté dans la partie. → recette (tâche 6).
4. **Portes du wagon A** : jamais ouvertes au quai, même après une panne, un `ForceReset` ou un retour de partie. → tests tâche 1.
5. **Téléportation loin avec le streaming** : `Player:RequestStreamAroundAsync` (documenté) avant la téléportation (tâche 4).

---

## Fichiers

| Fichier | Rôle | Nouveau / modifié |
|---|---|---|
| `ReplicatedStorage.Shared.MatchDefinitions` | Réglages du quai et de la partie, zone « à bord », emplacements, validation | nouveau |
| `ReplicatedStorage.Shared.BoardingRules` | Règles pures du départ (testables) | nouveau |
| `ServerScriptService.Services.PassengerService` | Qui est à bord, réapparition, attribut `InMatch` | nouveau |
| `ServerScriptService.Services.MatchService` | Machine de la partie, pilote le voyage, téléportations | nouveau |
| `StarterPlayerScripts.MatchClient` | HUD en haut de l'écran + fondu | nouveau |
| `Workspace.Provisoire` (hors `Map`) | `SpawnQuai` (SpawnLocation), `PontProvisoire` (1 plateforme + 2 garde-corps), `ArriveePont` (repère) | nouveau, provisoire |
| `ReplicatedStorage.Shared.JourneyDefinitions` | Phase `Away`, `Departing.Next = "Away"`, compte à rebours 20 s, `Doors.StationLockedWagons = { 1 }` | modifié |
| `ServerScriptService.Services.DoorService` | Portes d'un wagon verrouillé toujours fermées | modifié |
| `ReplicatedStorage.Shared.TrainConfig` | Attribut `InMatch`, dossier `Match` | modifié |
| `ServerMain`, `ServiceRegistry`, `DebugBridge` | Assemblage, commandes de test | modifié |
| `ServerStorage.UnitTest` (+ `ServerScriptService.UnitTestRunner`, désactivé) | Banc de tests | nouveau |

---

### Tâche 0 : préalables

- [ ] Phase 0 validée par un chef de projet (consigné dans `docs/en-cours.md` ou un commit).
- [ ] `list_roblox_studios` : `persistedToCloud = true`, `placeId = 137362623389121`, mode Édition.
- [ ] `docs/en-cours.md` : ligne « Partie (quai, déroulé) » ; commit direct sur `main` (exception §14.4).
- [ ] Sauvegarde `ServerStorage.Backups.V0_3_Phase1_avant` : `ServerScriptService` (sans `Backups`), `ReplicatedStorage.Shared`, `StarterPlayerScripts`.
- [ ] Charger `roblox-dev:new-system` et `roblox-dev:luau-strict-typing`.

### Tâche 1 : voyage (`Away`) et portes du wagon A + banc de tests

**Interfaces produites** :
- phase `Away = { Duration = 1, WaitForGuard = true, Guard = "MatchOver", Next = "Docked", DoorsMayOpen = false, DoorsTarget = "Closed", Moving = false }` ; `Transitions.Departing = { "Away", "Cruising" }` (Brume-sur-Rail reste défini, hors chemin nominal) ; `Transitions.Away = { "Docked" }` ; `Phases.Countdown.Duration = 20` ; `Definitions.OpenEndedGuards = { CanDepart = true, MatchOver = true }`.
- `Definitions.Doors.StationLockedWagons = { 1 }` : `DoorService:_applyIntents` et `CanRequest` gardent fermées les portes de ces wagons, quelle que soit la phase.

- [ ] Tests (instances isolées, `Quiet = true`, dossier `JourneyTest_P1`, `TimeScale` 0,05, portes simulées `Apply = false`) :
  - `validate()` accepte ; refuse `Away` sans `Guard`.
  - `DoorsClosing → Departing → Away` quand `DoorsSecured` est vrai ; `Away` dure tant que `MatchOver` est faux, **sans panne** après 60 s simulées.
  - `Away → Docked` quand `MatchOver` est vrai ; `StationId = "LastStop"`, `DoorsMayOpen = true`.
  - `Countdown → Docked` (raison `NoPassengers`) accepté.
  - Portes du wagon 1 : intention `Closed` en `Docked`, `Countdown`, après `RaiseFault` et après `Away → Docked` ; `RequestSide("PosZ", "Open")` n'ouvre que le wagon 2.
- [ ] Rouge, modification, vert. `Cruising` reste atteignable par `RequestTransition`.

### Tâche 2 : `MatchDefinitions` et `BoardingRules` (pur)

**Interfaces produites** :
- `MatchDefinitions.Trains = { Team = { Capacity = 6, MinToStart = 2 }, Solo = { Capacity = 1, MinToStart = 1 } }`, `MatchDefinitions.ActiveTrain = "Team"` (phase 1).
- `MatchDefinitions.Settings = { FullGrace = 5, BoardingTick = 0.2, StreamTimeout = 3, TimeScale = 1 }`.
- `MatchDefinitions.Phases` : `Quai` (ouverte), `Intro { Duration = 4, FadeOut = 1, TeleportAt = 1.5, FadeIn = 1 }`, `Survie { Duration = 60 }` (provisoire), `Fin { Duration = 10 }`, `Retour { Duration = 3, FadeOut = 1, TeleportAt = 1.2, FadeIn = 1 }`.
- `MatchDefinitions.AboardBox` : **wagon 2 seulement**, repère `TrainRoot`, encadrement des portes exclu (|z| ≤ 7,0 ; x ≈ 5…65, mesuré à l'implémentation).
- `MatchDefinitions.ArrivalSlots` : 6 décalages autour d'`ArriveePont` ; `QuaiSlots` : 12 positions (retour de partie).
- `MatchDefinitions.validate(): (boolean, { string })`
- `BoardingRules.canStartCountdown(aboard: number, train: TrainSpec): boolean`
- `BoardingRules.decide(i: { journeyPhase: string, aboard: number, eligible: number, train: TrainSpec, fullSince: number?, now: number, grace: number }): "None" | "Abort" | "DepartNow"` — « plein » = `aboard == Capacity` ou `aboard == eligible` (avec `aboard ≥ MinToStart`).
- `BoardingRules.departAt(countdownEnd: number, fullSince: number?, grace: number): number`
- `BoardingRules.isInBox(localPos: Vector3, box: { Center: Vector3, Size: Vector3 }): boolean`

- [ ] Tests `BoardingRules_Test` (équipe : `Capacity` 6, `MinToStart` 2) : `canStartCountdown(1)` faux, `(2)` vrai ; solo : `(1)` vrai ; `Countdown` avec `aboard = 1` → `"Abort"` ; 6/6 depuis 5 s → `"DepartNow"`, depuis 4,9 s → `"None"` ; 4 à bord sur 4 éligibles depuis 5 s → `"DepartNow"` ; 3 à bord sur 5 → `"None"` ; hors `Countdown` → `"None"` ; `departAt(100, 90, 5)` = 95, `departAt(100, nil, 5)` = 100 ; `isInBox` aux bords (inclus) et juste dehors.
- [ ] Tests `MatchDefinitions_Test` : `validate()` vrai ; refuse `MinToStart > Capacity`, `TeleportAt` hors de `[FadeOut, Duration]`, moins de 6 emplacements d'arrivée.
- [ ] Rouge, implémentation, vert.

### Tâche 3 : `PassengerService` + point d'apparition provisoire

**Interfaces produites** :
- `PassengerService.new(defs, options: { TrainRoot: BasePart, Provider: (() -> { Participant })? })` — `Participant = { Id: number, Player: Player?, Root: BasePart }` ; `Provider` injecté pour les tests avec mannequins.
- `:Init()`, `:GetAboard(): { Participant }`, `:GetEligible(): { Participant }` (personnage chargé, hors partie), `:SetInMatch(player, inMatch: boolean)`, `:PlaceAt(player, cf: CFrame)`.
- Signal `Changed(aboard: number, eligible: number)` (seulement si un nombre change). Attribut joueur `InMatch` (serveur).

Comportement : boucle à 0,2 s (≤ 6 positions par contrôle) ; `SpawnQuai` sert à l'apparition normale ; à `CharacterAdded`, un joueur `InMatch` est replacé au point de la partie.

- [ ] Créer `Workspace.Provisoire.SpawnQuai` sur le quai ; `Wagon_1.Interieur.SpawnLocation.Enabled = false`.
- [ ] Tests unitaires (Provider factice) : 2 participants dans le wagon 2 + 1 dans le wagon 1 + 1 sur le quai → `aboard = 2`, `eligible = 4` ; participant `InMatch` exclu ; participant dans l'encadrement (z = 7,9) non compté.
- [ ] Play solo : rejoindre → apparition sur le quai, `aboard = 0` ; `LoadCharacter` avec `InMatch = true` → au point d'arrivée.

### Tâche 4 : `MatchService` (machine de la partie)

**Interfaces** :
- Consomme : `JourneyService` (`SetGuard`, `RequestTransition`, `PhaseChanged`, `GetState`), `PassengerService`, `BoardingRules`, `MatchDefinitions`.
- Produit : `MatchService.new(defs, { Journey, Passengers, ArrivalMarker: BasePart, Quiet: boolean? })`, `:Init()`, `:GetState()`, `:EndMatch(result: "Provisoire" | "Abandon")`, signaux `PhaseChanged`, `RosterChanged`.
- État répliqué `ReplicatedStorage.Match.State` (JSON) : `{ v, Seq, Phase, PhaseStart, PhaseDuration, OpenEnded, MatchId, MatchCount, Roster = { userId }, Aboard, Capacity, MinToStart, DepartAt?, Result }`.

Règles :
- `Quai` : garde du voyage `CanDepart = canStartCountdown(aboard)` et phase `Quai`. En `Countdown` : `"Abort"` → `RequestTransition("Docked", "NoPassengers")` ; `"DepartNow"` → `RequestTransition("DoorWarning", "Full")`. `DepartAt` publié pour le HUD.
- Voyage en `Departing` (portes sécurisées) : **liste figée** = participants à bord à cet instant ; `InMatch = true` ; streaming demandé autour d'`ArriveePont` ; `Intro`.
- `Intro` : à `TeleportAt`, chaque joueur de la liste sur un emplacement d'arrivée (vitesse remise à zéro) → `Survie`.
- `Survie` : fin à `Duration` (provisoire) ou par `EndMatch` ; liste vide (départs du serveur) → `Fin` avec `Result = "Abandon"`.
- `Fin` → `Retour` : emplacements du quai, `InMatch = false` → garde `MatchOver = true` (`Away → Docked`, portes du wagon B rouvertes) → `Quai`, `MatchCount += 1`.
- Joueur arrivé pendant une partie : quai, attend le train suivant (**limite de la phase 1** : une seule partie à la fois ; levée par le hall et les serveurs réservés).
- `PontProvisoire` (120 × 2 × 24, ancré, gris, 2 garde-corps) à x = 0, z = −3000 ; `ArriveePont` invisible, sans collision.

- [ ] Tests unitaires (voyage isolé + Passengers factice, `TimeScale` 0,05) : 1 à bord → reste `Docked` ; 2 à bord → `Countdown` ; retombe à 1 → `Docked` ; 6/6 pendant 5 s → `DoorWarning` avant 20 s ; `Departing` → liste = participants du wagon B (pas ceux du quai) ; `EndMatch` → `Fin → Retour → Quai` et voyage en `Docked` ; liste vidée en `Survie` → `"Abandon"` ; un participant arrivé pendant `Survie` n'est jamais dans la liste.
- [ ] Rouge, implémentation, vert.
- [ ] `DebugBridge` : `Match`, `EndMatch(result)`, `SetTrainMinToStart(n)`, mannequins comptés comme passagers (Studio uniquement).

### Tâche 5 : `MatchClient` (HUD en haut de l'écran + fondu)

- HUD minimaliste, en haut au centre, seulement hors partie :
  - personne ou 1 seul à bord : « Montez dans le wagon B · 1/6 (2 joueurs pour partir) » ;
  - compte à rebours : « 3/6 à bord · Départ dans 14 s » (depuis `DepartAt` et `GetServerTimeNow`) ;
  - partie en cours : « Train en service · Prochain départ à la fin de la partie ».
- Fondu au noir (`TweenService`, `FadeOut` / `FadeIn`) pendant `Intro` / `Retour` si `LocalPlayer.UserId ∈ Roster` ; un joueur qui rejoint en cours calcule l'opacité depuis `PhaseStart`.
- [ ] Captures : quai vide, compteur 2/6 avec décompte, écran noir pendant l'intro, arrivée sur la plateforme, HUD « Train en service ».

### Tâche 6 : recette et bilan

- [ ] Play solo (`MinToStart = 1` via `DebugBridge`), `TimeScale` 1 puis 0,25 : boucle complète ×3, sans erreur console, `DoorService:Audit()` vide, voyage revenu en `Docked`, portes du wagon A restées fermées.
- [ ] Mannequins : 3 « joueurs » dont 1 sur le quai et 1 dans le wagon A → 1/6 dans le wagon B, pas de départ ; 2e mannequin dans le B → départ en 20 s ; mannequins hors du B absents de la liste.
- [ ] Joueur dans l'encadrement pendant `DoorsClosing` → replacé et compté.
- [ ] Réinitialisation du personnage pendant `Survie` → réapparaît sur la plateforme.
- [ ] Intégrité : 857 parts / 22 lumières dans `Map` ; seul écart : `SpawnLocation.Enabled`.
- [ ] **Multijoueur réel** (Test → Clients and Servers, 2 à 3 clients) : si l'outil ne permet pas de le lancer, le signaler ; un test solo n'est pas une validation multijoueur.
- [ ] `AutoStart = true` (décision 6), relance d'une boucle complète.
- [ ] `docs/en-cours.md`, compte rendu type (`CLAUDE.md` §6), **pas d'enchaînement** sur la phase 2.

---

## Après la phase 1 : hall et serveurs de partie (phase à ajouter au plan V0.3)

À placer **avant le premier test public** (le premier test entre amis ★ peut se faire sans).
- Univers à deux places : **Hall** (apparition, couloir ≤ 10 s, quai, train d'équipe + train solo) et **Partie** (pont, wagons, monstre ; 6 joueurs maximum).
- Le noir du tunnel devient le moment de la téléportation : `TeleportService:ReserveServer` + `TeleportAsync` (testable dans Studio sans publier d'après la documentation Roblox), `pcall` + nouvelles tentatives, `TeleportInitFailed`, données de téléportation revalidées par le serveur de partie, accès direct à la place Partie interdit (Access Control for Places).
- Retour au hall par téléportation en fin de partie ; le train du hall revient à quai en ~1 min pour le groupe suivant.
- Tailles de serveur : hall ~20 à 30, partie 6 (à régler à ce moment-là).
