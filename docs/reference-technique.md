# LAST STOP — Référence technique

> Anciennes sections §7 à §12 de `CLAUDE.md`, déplacées le 6 décembre 2026 pour alléger le contexte chargé à chaque échange. **Numéros de section conservés** : « `CLAUDE.md` §8, décision 3 » se lit ici, §8. À lire **avant de travailler dans Studio** (état du monde, architecture, voyage, portes, pièges des outils) ; l'avancement à jour est dans `docs/en-cours.md`.

## 7. État du projet

### Monde (V0.1.1 — validée)
- `Workspace.Map` : **840 parts**, 22 lumières depuis le 8 décembre, après le chantier 1-2a (wagons élargis à 24 studs, intérieur « grandes lignes », validé par Abderrahim, version 100 ; mesuré dans Studio le 8 décembre). Historique : 857 jusqu'au retrait des 24 barres le 5 décembre ; 833 jusqu'au quai fermé le 7 décembre, 877 ; 878 après la fermeture du dessous des wagons ; 840 après le chantier 1-2a.
  - `Train` (modèle indépendant de la station, pivot `TrainRoot` en (0 ; 3,5 ; 0), **480 parts** depuis le chantier 1-2a, 518 auparavant ; wagons de 64 × 24 studs, axe en z = −3,6, face côté quai inchangée) : `Wagon_1`, `Wagon_2`, `Soufflet`. Le train est orienté le long de X, quai côté **+Z (PosZ)**. Dans le nouveau concept : `Wagon_1` = **wagon A** (poste de commande, portes fermées et verrouillées au quai), `Wagon_2` (x > 0) = **wagon B** (pièces, **le seul où l'on monte au quai**) — confirmé le 5 décembre par la validation du plan de la phase 1 de la V0.3 (Valentin).
  - **Intérieur des wagons** : depuis le 8 décembre (chantier 1-2a), intérieur « grandes lignes » : 24 paires de sièges 2 + 2 (A 10, B 14), 10 porte-bagages, allée de 10 studs ; détail et coordonnées dans `docs/superpowers/plans/2026-12-08-v03-1-2a-coordonnees.md` et `docs/conception.md` §12. Avant (mesuré le 5 décembre) : 15 studs de large, 10,5 studs sous plafond ; allée de 10 studs entre les bancs, réduite à 7,6 studs par 12 barres verticales par wagon. Décidé le 5 décembre (Valentin) : **élargir l'allée** en retirant ces barres (garder les mains courantes au-dessus des bancs) et en affinant les bancs si besoin, **sans déplacer les sièges utilisés par le déroulé de la partie** ; l'échelle des wagons (64 × 16) est conservée. Exception autorisée à « préserver intégralement les wagons » (§4) : sauvegarde avant, puis nouvelle signature de référence de la carte. **Fait le 5 décembre** (« Décor et ambiance ») : 24 barres retirées, mains courantes et sièges inchangés, sauvegarde `ServerStorage.Backups.V0_3_Wagons`.
  - `Station` (LAST STOP) : quai de 160×24, auvent, lampes, signalétique, objets abandonnés. Décidé le 4 décembre : le quai sera **fermé par le décor** (`docs/conception.md` §2).
  - `Environnement` : arbres proches et lointains, signal, brume basse.
- À la racine de `Workspace`, hors `Map` : une `Baseplate` et une `Part` (observées le 2 décembre). Restes de tests probables : **ne pas supprimer sans accord**.
- Un seul `SpawnLocation`, dans le wagon 1 (`Interieur`), en (−47 ; 0) : **désactivé** depuis la phase 1 de la V0.3 (apparition sur le quai par `Workspace.Provisoire.SpawnQuai`).
- Portes : 8 modèles `Porte_W{1|2}_X{±…}_{PosZ|NegZ}` (2 vantaux chacun). **PosZ = côté quai (ouvertes par défaut), NegZ = côté nature (fermées et verrouillées à LAST STOP).**
- Éclairage nocturne : `OutdoorAmbient` pour l'extérieur, `Ambient` bas pour l'intérieur ; ciel étoilé conservé ; DepthOfField et SunRays désactivés (mobile).
- Streaming : `StreamingEnabled` conservé. `Train` en **Persistent**, `Station` en **Atomic**. Ne pas rendre d'autres modèles Persistent sans nécessité (comparer plus tard Train Atomic vs Persistent en test de performance).

### Scripts (arborescence)
```
ServerScriptService
├─ ServerMain                (Script : assemble les services)
├─ UnitTestRunner            (Script désactivé : l'activer puis Play pour lancer les tests de ServerStorage.UnitTest)
└─ Services
   ├─ ServiceRegistry        (accès aux instances actives)
   ├─ StationService         (station courante/suivante ; PrepareNext / CancelPrepared)
   ├─ JourneyService         (machine à états serveur du voyage)
   ├─ DoorService            (autorité serveur sur les portes)
   ├─ DebugBridge            (pont de test, Studio uniquement)
   ├─ PassengerService       (V0.3 ph. 1 : autorité serveur sur « qui est à bord » du wagon B)
   ├─ QuayService            (7 déc. : limites du quai, retour automatique sur le quai)
   ├─ MatchService           (V0.3 ph. 1 : machine serveur de la partie, Quai → Intro → Survie → Fin → Retour)
   ├─ BridgeService          (V0.3 ph. 3 : copies des deux wagons du train posées sur le pont ; 9 déc., chantier 1-2b : copies centrées en z = 0, sièges arrachés)
   ├─ PropFactory            (V0.3 ph. 3 : objets de la partie en formes simples)
   ├─ RepairService          (V0.3 ph. 3 : pannes, indices, réparations, comptes à rebours, victoire)
   ├─ CarryService           (V0.3 ph. 3 : objets portés, lampes ; crée la RemoteEvent PlayerAction : Drop, ToggleLamp, Sprint)
   ├─ MonsterDirector        (V0.3 ph. 4 : directeur du monstre, logique pure, hasard injecté)
   ├─ MonsterService         (V0.3 ph. 4 : le monstre, autorité serveur)
   └─ LifeService            (V0.3 ph. 5 : à terre, relevé, défibrillateur, mort, spectateur, défaite)
ReplicatedStorage.Shared
├─ TrainConfig               (constantes, tags, attributs, streaming)
├─ Signal                    (utilitaire d'événements)
├─ JourneyDefinitions        (phases, durées, transitions, route, portes ; AutoStart = true depuis la V0.3 ph. 1)
├─ JourneyState              (lecteur de l'état répliqué)
├─ DoorSync                  (contrat de synchro des portes)
├─ DoorVisuals               (animation visuelle côté client)
├─ BoardingRules             (V0.3 ph. 1 : règles pures du départ, testables)
├─ MatchDefinitions          (V0.3 ph. 1 : réglages du quai et de la partie, dont SoloWhenAlone)
├─ QuayRules                 (7 déc. : règles pures des limites du quai)
├─ RepairRules               (V0.3 ph. 3 : règles pures de la réparation)
├─ RepairDefinitions         (V0.3 ph. 3 : réglages de la réparation)
├─ RepairDisplay             (V0.3 ph. 3 : calculs purs de l'affichage)
├─ InstanceWatch             (V0.3 ph. 3 : suivre un enfant nommé qui apparaît et disparaît, streaming)
├─ MonsterDefinitions        (V0.3 ph. 4 : réglages du monstre)
├─ MonsterRules              (V0.3 ph. 4 : logique pure du monstre)
├─ MonsterPose               (V0.3 ph. 4 : pose calculée depuis l'attribut JSON « Monster », partagée serveur/client)
├─ MonsterCues               (V0.3 ph. 4 : logique pure des signaux côté client)
├─ MonsterRig                (V0.3 ph. 4 : squelette pur de la silhouette provisoire)
├─ MonsterSounds             (7 déc., M4 : sons du monstre, lus par MonsterClient)
├─ SeatTearRules             (9 déc., chantier 1-2b : règles pures des sièges arrachés sur le pont)
├─ LifeDefinitions           (V0.3 ph. 5 : réglages de la mort)
├─ LifeRules                 (V0.3 ph. 5 : règles pures de la mort)
└─ LifeDisplay               (V0.3 ph. 5 : calculs purs de l'affichage de la mort)
StarterPlayer.StarterPlayerScripts
├─ LightFlickerClient        (vacillement 100 % client, LightMode)
├─ JourneyClient             (état du voyage, attribut JourneyReady)
├─ DoorClient                (animation des portes + HUD d'avertissement)
├─ MatchClient               (V0.3 ph. 1 : affichage seul — décompte du quai, fondus)
├─ RepairClient              (V0.3 ph. 3 : affichage seul de la réparation, boutons mobiles, course)
├─ Subtitles                 (V0.3 ph. 4 : ModuleScript, sous-titres partagés par RepairClient et MonsterClient)
├─ MonsterClient             (V0.3 ph. 4 : affichage seul du monstre)
└─ LifeClient                (V0.3 ph. 5 : affichage seul de la mort, spectateur)
ServerStorage
├─ UnitTest                  (RunUnitTest, MonsterTestWorld, LifeTestWorld, Cases : 35 fichiers *_Test, dont Quay_Test, PropFactory_Test, WagonDecor_Test, SeatTearRules_Test, WagonLayout_Test ; 368 tests le 9 déc.)
└─ Backups                   (16 sauvegardes, voir ci-dessous)
Workspace
├─ Map                       (840 parts, 22 lumières)
├─ Pont                      (V0.3 ph. 2 : 294 parts avec les abris, tablier de 40 studs depuis le 8 déc. ; Atomic)
└─ Provisoire                (SpawnQuai, PontProvisoire, ArriveePont ; 7 parts)
ReplicatedStorage.Assets     (assets importés ; environment/seat-torn depuis le 8 déc.)
```
Arborescence relevée dans Studio (version en ligne, lecture seule) le **9 décembre**, après le chantier 1-2b (construit, pas encore validé ; relevé précédent : 7 décembre). `Baseplate` et `Workspace.Part` ont été supprimées le 7 décembre (copies dans `Backups.V0_3_Quai_avant`). Aucune RemoteEvent n'existe en mode Édition : `PlayerAction` est créée au démarrage par `CarryService`. Rien dans `StarterGui` ni `ReplicatedFirst` (interfaces créées par les clients).

**Sauvegardes** (`ServerStorage.Backups`, relevées le 9 décembre, 16) : `V0_1`, `V0_1_1` (carte, scripts, Lighting), `V0_2_Phase1`, `V0_2_Phase2`, `V0_3_Phase1_avant` (scripts), `V0_3_Wagons` (intérieur des deux wagons), `V0_3_Phase3_avant` (27 scripts), `V0_3_Phase4_avant` (46 scripts), `V0_3_Phase5_avant` (66 scripts) ; depuis le 7 décembre : `V0_3_Abris_avant`, `V0_3_Sons_avant`, `V0_3_Quai_avant`, `V0_3_Corrections_avant`, `V0_3_Mineurs_avant`, `V0_3_Elargissement_avant`, `V0_3_Recalage_avant`.

### Avancement de la V0.2 « Le premier voyage du train »
| Phase | Contenu | État |
|---|---|---|
| 0 | Sauvegarde + tests comparatifs de déplacement | **Validée** |
| 1 | Fondations : machine à états, état répliqué, services | **Validée** |
| 2 | Système de portes (animations, anti-écrasement, sécurité du départ) | **Validée** le 5 décembre « par l'usage » (Valentin), sans `DoorTestConsole` |
| 3 | Embarquement, compte à rebours, rapatriement, HUD | À faire |
| 4 | Décor qui défile, caméra, éclairage de transition | À faire |
| 5 | Audio (couches sonores, sous-titres) | À faire |
| 6 | ~~Événement mystérieux + station B + arrivée~~ | **À redéfinir** avec le nouveau concept (voir §12) |
| 7 | QA, test multijoueur réel, bilan | À faire |

~~**`AutoStart = false`**~~ : **`AutoStart = true`** depuis la phase 1 de la V0.3 (`JourneyDefinitions.Settings`, relevé le 7 décembre) : portes, embarquement et sécurité sont opérationnels, le départ attend les joueurs à bord.

---

## 8. Décisions d'architecture validées

1. **Train fixe, décor qui défile (option B).** Le train ne bouge jamais ; le décor est purement visuel, animé côté client, sans collision. L'option A5 (copie du train soudée, en physique) est **documentée comme alternative**, non utilisée.
2. **Séparation stricte** entre : modèles physiques et collisions (serveur) / décors animés localement (client). **Ne pas déplacer localement les vrais modèles de station** répliqués : utiliser des représentations visuelles dédiées, non interactives.
3. **Monde construit en entier + téléportation dans le noir** (remplace le 3 décembre l'ancienne règle « une seule zone de station ») : la gare LAST STOP, l'entrée du tunnel et le pont sont **trois vrais endroits** de la carte. Pendant le trajet (cinématique), le train reste immobile au quai et le décor défile côté joueur ; **dans le noir du tunnel, le serveur téléporte le train et tous les joueurs sur le pont** (wagons A et B posés à 100 studs l'un de l'autre), après avoir fait charger le pont chez les joueurs. Les joueurs ne sont **jamais sur un objet qui bouge**. Nouveaux lieux (tranchée, BRUME-SUR-RAIL…) = nouveaux points de téléportation.
   - **Précisé le 5 décembre** (plan de la phase 3, Valentin) : ce ne sont pas les wagons du quai qui sont déplacés. **Le serveur crée des copies des deux wagons sur le pont** au début de chaque partie (posées sur `Pont.Reperes.EmplacementWagonA/B`, extrémités d'attelage face à face), remises à neuf à chaque partie ; **le train de la gare reste à quai**, portes fermées, pendant la partie. Les copies n'ont pas le tag `TrainDoor` (hors `DoorService`). Cela prépare le découpage « hall + serveur de partie » (§12, phase 9 bis). Coût : environ 500 parts de plus pendant la partie, dans `Pont`.
4. **Synchronisation** : l'état du voyage est un seul attribut JSON atomique (`ReplicatedStorage.Journey.State`) avec numéro de séquence `Seq`. Temps écoulé = `Workspace:GetServerTimeNow() - PhaseStart`. Un joueur qui rejoint en cours de trajet lit l'état immédiatement, sans attendre la prochaine phase.
5. **Règle de la valeur locale** : une modification locale d'une propriété répliquée survit à une réaffectation serveur de la **même** valeur. Le serveur ne doit jamais compter sur « remettre la même valeur » pour réinitialiser un client ; le client s'aligne explicitement sur l'état.
6. **Fusion d'attributs** : si plusieurs états sont publiés dans la même image, le client ne reçoit que le dernier. Les clients déduisent leur état de `PhaseStart` et de la durée ; un événement qui ne doit jamais être manqué passe par un canal dédié.
7. ~~**Station B (Brume-sur-Rail)**~~ : **en attente**. Elle n'est plus dans le déroulé de la première version jouable (reportée à l'extension « extérieur », voir `docs/conception.md` §10). Ce qui était décidé reste valable si on la reprend : quai côté **NegZ**, ouverture automatique des portes du bon côté, trajet déterministe.
8. **Tout mouvement du train se fait en cinématique, non jouable** (décidé par Valentin le 3 décembre, dans la continuité de la proposition d'Abderrahim) : départ, trajet, tunnel, prise du train par le monstre, détachement, puis séquence finale. Les joueurs sont assis et ne contrôlent rien pendant ces moments. Le serveur vérifie qui est à bord. Détail : `docs/conception.md` §3. **À confirmer** par une proposition technique et un test à plusieurs joueurs.

### Mesures de référence (Phase 0, PC, solo)
- Train déplacé réellement : ancré + `CFrame` seul = joueur non entraîné (inutilisable) ; avec vitesse assignée, joueur entraîné mais plateforme saccadée côté client et position joueur vue par le serveur en retard (jusqu'à 5,7 studs) ; physique non ancrée lisse mais non validée en multijoueur.
- Décor mobile côté client : 0,52 ms / image pour 150 parts, 1,16 ms pour 400, 2,14 ms pour 800 (`PivotTo` par tronçon ; `BulkMoveTo` légèrement plus rapide à 800).
- Streaming (modèle de 194 parts) : apparition complète en 0,41 s. À 2 500 studs : `Default` = conteneur vide, `Atomic` = absent, `Persistent` = complet.

---

## 9. Machine à états du voyage

`Docked → Countdown → DoorWarning → DoorsClosing → Departing → Cruising → Braking → Arriving → DoorsOpening → Docked`

Dans le nouveau concept, cette machine sert à **l'embarquement et au départ** depuis LAST STOP. Elle devra être prolongée (ou complétée par une machine « partie ») pour : détachement sur le pont, survie et réparation, séquence finale, résultats, nouvelle partie. **Proposition technique à faire avant toute modification.**

| Phase | Durée (s) | Remarques |
|---|---|---|
| Docked | ≥ 10 | Garde `CanDepart` (stub, joueurs en Phase 3) ; bloqué si panne ou maintien des portes |
| Countdown | 15 | Portes côté quai ouvertes |
| DoorWarning | 4 | Voyants clignotants + HUD d'avertissement |
| DoorsClosing | ≥ 2,5 | **Ne se termine que si les portes sont sécurisées** (garde `DoorsSecured`, timeout 40 s → panne) |
| Departing | 6 | Précondition : portes sécurisées |
| Cruising | 24 | Événements `PrepareNextStation` (+2 s), `SwapStation` (+12 s) |
| Braking | 8 | Événement `RevealNextStation` (+2 s) |
| Arriving | 3 | Portes encore fermées |
| DoorsOpening | 2,5 | Station courante = destination ; portes du nouveau côté quai s'ouvrent |

Trajet nominal : **65 s** hors temps à quai. **Toutes les durées sont configurables** dans `JourneyDefinitions` (multiplicateur global `TimeScale` pour les tests accélérés). **`TimeScale` multiplie les durées** : 0,25 = 4 fois plus rapide, 4 = 4 fois plus lent (vérifié dans `JourneyService` le 5 décembre). La partie a son propre `TimeScale`, même sens, dans `MatchDefinitions`.

Règles de la machine à états :
- Toute transition non listée est refusée sans modifier l'état. Abandons autorisés : `Countdown → Docked`, `DoorWarning → Docked`. `DoorsClosing → Docked` n'est possible **que** pour la raison `DoorFault`.
- **Événements chronométrés** : exécutés une seule fois, à l'heure. S'ils ne sont pas exécutés quand la phase est quittée (interruption, panne, `ForceReset`, arrêt), ils sont **annulés** (signal `EventCancelled`) et **jamais rattrapés**. Les gestionnaires d'événements critiques (échange de station) vérifient `IsEventCurrent`.
- **Panne** (`RaiseFault`) : retour sûr à quai, départ interdit tant que la panne dure, effacement automatique après 20 s (jamais de blocage définitif).
- **`ForceReset`** depuis une phase de trajet : retour à `Docked` avec **maintien des portes fermées** jusqu'à `ReleaseDoorHold()`.
- Les journaux répétitifs sont limités (un même message toutes les 5 s).

---

## 10. Système de portes (Phase 2)

- **Machine à états par porte** : `Open → Closing → Closed → Opening → Open`, avec inversion `Closing → Opening` (anti-écrasement) et refermeture `Opening → Closing`.
- **Autorité serveur** : état, verrouillage, collisions. Le vantail n'est **solide qu'une fois scellé** (jamais de poussée sur un joueur pendant le mouvement). Le serveur n'applique que les poses finales ; **aucune animation serveur par image**.
- **Client** : anime le visuel à partir de `DoorSync` (état + horodatage + durée). Un joueur qui rejoint calcule immédiatement la bonne position. Aucun client ne peut ouvrir une porte.
- **Règles d'ouverture** : seulement si la phase l'autorise (`DoorsMayOpen`), seulement côté quai de la station courante ; le côté opposé reste fermé et verrouillé ; fermer est toujours autorisé. **Aucune ouverture pendant Departing, Cruising, Braking, Arriving.**
- **Anti-écrasement** : détection serveur d'un personnage dans l'encadrement → inversion → avertissement → nouvelle tentative (1,5 s) → après 3 tentatives, **uniquement pendant `DoorsClosing`**, avertissement de 2 s puis **replacement doux** dans un emplacement libre du wagon (10 emplacements par wagon, le plus éloigné des autres occupants) → panne après 5 tentatives (le train reste à quai).
  - Jamais de téléportation sur les voies, jamais de poussée violente ni de mort.
  - Gère plusieurs joueurs dans le passage, déconnexion et réapparition pendant la fermeture.
- **Sécurité du départ** (`AreSecured`) : les 8 portes fermées, verrouillées, collisions actives, vantaux en position, personne dans l'encadrement.
- **Signaux** : voyants clignotants avant et pendant la fermeture ; HUD (en anglais depuis le 5 décembre, §5 ; fermeture imminente, « Dégagez le passage », compte à rebours de replacement, panne). Événements prêts pour l'audio : `DoorWarningStart`, `DoorClosingStart`, `DoorSealed`, `DoorBlocked`, `DoorRetry`, `DoorRelocationWarning`, `DoorRelocated`, `DoorOpeningStart`, `DoorOpened`, `DoorFault`.
- **Configuration** (`JourneyDefinitions.Doors`) : `CloseDuration` 2,2 s, `OpenDuration` 2,2 s, `RetryDelay` 1,5 s, `MaxAttemptsBeforeRelocation` 3, `MaxAttemptsTotal` 5, `RelocationWarning` 2 s, zone d'encadrement (5,0 × 8,4 × 1,6 studs).
- **Nouveau concept** : sur le pont, les portes servent aux traversées entre les wagons A et B. Leurs règles d'ouverture pendant la survie restent **à définir** (proposition technique à faire).

---

## 11. Outils et pièges de test (MCP / Studio)

- **Mode** : les modifications se font en mode Édition ; si Studio est en Play, l'arrêter d'abord. L'identifiant de Studio peut changer à chaque relance et d'un ordinateur à l'autre (`list_roblox_studios`), même place (`placeId 137362623389121`, `universeId 10775355685`).
- **`execute_luau` et `require`** : l'outil exécute une **copie séparée** des modules (cache différent des scripts du jeu). Il ne voit donc pas les instances actives de `ServerMain`, et peut renvoyer une valeur périmée après modification d'une source. Pour piloter les services actifs : `ServerScriptService.DebugBridge` (BindableFunction, **Studio uniquement**). Pour tester la logique : instances isolées (dossier d'état `JourneyTest…`, portes simulées avec `Apply = false`).
- **Entrées** : `Humanoid:MoveTo` côté serveur fonctionne pour tester les collisions. Pour un vrai clic souris sur un objet 3D, verrouiller la caméra (Scriptable, boucle `RenderStepped`) puis utiliser les coordonnées `WorldToScreenPoint`.
- **Captures** : l'outil de capture a sa propre caméra (`camera_position` / `look_at_position`). Les captures juste après l'arrêt du Play peuvent être noires : refaire.
- **Liaison** : les appels peuvent expirer si la liaison avec Studio se coupe brièvement. Les relancer seulement s'ils sont sans danger (lecture seule).
- ~~**Console de test des portes**~~ (`DoorTestConsole`) : **abandonnée**. Elle n'a jamais existé dans la version en ligne et n'est pas recréée (décidé les 4 et 5 décembre) : les portes se testent avec `DebugBridge` et en conditions réelles pendant la recette du départ.
- **Limite connue à surveiller** : une exécution de 6a sur quatre a montré un résultat différent (joueur sorti de l'encadrement avant la fermeture) ; non reproduite. À signaler si elle se reproduit.

---

## 12. Prochaines étapes

### Phase 2 — clôturée
Validée le 5 décembre « par l'usage » (Valentin) : les portes sont éprouvées pendant la recette du départ de la phase 1 de la V0.3. `DoorTestConsole` n'est pas recréée (§11).

### Phase 3 — embarquement et départ (à préciser avec les chefs de projet)
- Compte à rebours visible (HUD), garde `CanDepart` basée sur les joueurs à bord, `RequireAboardToStart`.
- **Rapatriement automatique** des joueurs restés sur le quai, **lié à la procédure annoncée de départ** ; le train n'attend pas indéfiniment un joueur absent ; plusieurs emplacements pour éviter la superposition (réutiliser `_pickSlot`).
- Décisions à prendre :
  1. Le rapatriement a-t-il lieu pendant le compte à rebours ou seulement à `DoorWarning` ?
  2. Le HUD de fermeture est-il réservé aux joueurs dans le train ?
  3. ~~Les joueurs doivent-ils s'asseoir avant le départ ?~~ Décidé le 3 décembre, précisé le 5 décembre : **entrer dans le wagon B = « je suis prêt »**, départ 5 s après que le train est plein ou que tous les joueurs présents sont montés, sinon compte à rebours de 20 s à partir de 2 joueurs à bord ; les joueurs sont **assis automatiquement** (wagon B) au début de la cinématique ; **solo par un train solo** dans le hall (`docs/conception.md` §2 et §3). Cette phase est reprise par la phase 1 de la V0.3 ci-dessous.
- Réactiver le voyage automatique uniquement quand portes, embarquement et sécurité sont opérationnels.

### Phases 4, 5 et 7 (rappel)
- **4** : décor qui défile (≤ 250 parts mobiles), accélération/freinage, secousse de caméra discrète et désactivable, éclairage de transition. Nouveau concept : le décor défile **pendant la cinématique** et mène jusqu'au tunnel, puis téléportation vers le pont (§8, décision 3).
- **5** : audio en couches (fermeture de portes, démarrage, roulement, grincements occasionnels, freinage, sirènes, coups sur le toit) avec **vérification du chargement réel** de chaque son ; sous-titres (en anglais, §5). Privilégier la bibliothèque Pro Sound Effects ; écarter les sons tiers à la provenance douteuse ; composer par couches ce qui manque.
- **7** : QA complète, **test multijoueur réel** (2 à 3 clients lancés via Test → Clients and Servers), comparaison train Atomic vs Persistent, mesures sur mobile quand c'est possible, bilan.

### V0.3 « Première partie jouable » — plan validé le 3 décembre (Valentin)
Principe : **une partie jouable le plus tôt possible avec des formes simples**, puis les cinématiques et l'habillage. Remplace les phases 3 à 7 de la V0.2 (correspondance : ancienne 3 → 1, 4 → 6, 5 → 8, 6 → 2 à 5, 7 → 10). **Une phase à la fois, validée par un chef de projet** (§3).

| # | Phase | Contenu | Conversation |
|---|---|---|---|
| 0 | Clôturer la V0.2 | Valider les portes (Phase 2), retirer `DoorTestConsole`, sauvegarde. **Validée le 5 décembre** (par l'usage, console abandonnée) | Tests |
| 1 | Quai et déroulé de la partie | **Validée le 5 décembre** (Valentin). Montée **dans le wagon B seulement** (portes du A verrouillées), décompte en haut de l'écran (« 2/6 à bord · Départ dans 12 s »), départ 5 s après « plein », compte à rebours anti-blocage de 20 s à partir de 2 joueurs, états de la partie (quai, intro, survie, fin, retour) ; point d'apparition provisoire sur le quai ; **intro provisoire** : fondu au noir + téléportation sur le pont. Plan : `docs/superpowers/plans/2026-12-05-v03-phase1-quai-deroule.md` | Systèmes |
| 2 | Pont en formes simples | **Validée le 5 décembre** (Valentin). `Workspace.Pont` (270 parts, tablier de 30 studs ; depuis : 294 parts avec les abris du 7 décembre, tablier de 40 studs depuis le chantier 1-2a du 8 décembre), repères `EmplacementWagonA/B` et `ArriveePont`. Pas encore testé en jeu : marche et saut contre les garde-corps | Décor |
| 3 | Boucle de réparation, sans monstre | **Validée le 5 décembre** (Valentin). 3 pannes, indices, casiers à code, un objet porté à la fois, lampes, planches, frein anti-troll, compte à rebours du train, victoire et collision. Plan : `docs/superpowers/plans/2026-12-05-v03-phase3-reparation.md` | Systèmes |
| 4 | Le monstre (V1) | **Validée le 6 décembre** (Valentin). Plan : `docs/superpowers/plans/2026-12-05-v03-phase4-monstre.md`. Directeur, sauts de toit en toit, faisceau par les fenêtres, balayage du pont, ouïe, frappe, faux signaux (silhouette provisoire) | Systèmes |
| 5 | La mort | **Validée le 6 décembre** (Valentin). Plan : `docs/superpowers/plans/2026-12-06-v03-phase5-mort.md`. À terre et relevé (2 fois), défibrillateur, spectateur, relevé auto en solo, défaite si tous à terre, recalcul de l'agressivité | Systèmes |
| ★ | Premier test réel | Partie complète à 2 ou 3 joueurs : est-ce que ça fait peur, est-ce qu'on a envie de rejouer ? Ajustements | Tests + chefs |
| 6 | Cinématique d'intro | Départ, décor qui défile, tunnel, téléportation, pattes, détachement, passage direct au jeu, version courte | Cinématiques |
| 7 | Fin de partie | Cinématique de victoire ou de collision, résultats, retour au quai, nouveau train | Cinématiques |
| 8 | Son et accessibilité | Sons vérifiés, sous-titres directionnels, vibration mobile, réduction des mouvements | Décor |
| 9 | Habillage | Décor final, modèle du monstre, objets (`docs/conception.md` §12) | Décor |
| 9 bis | Hall et serveurs de partie | Univers à deux places : **Hall** (apparition, couloir de 10 s de marche maximum, quai, train d'équipe + train solo) et **Partie** (pont, wagons, monstre ; 6 joueurs max) ; un serveur réservé par partie (`TeleportService:ReserveServer`), changement de serveur dans le noir du tunnel, retour au hall en fin de partie. **Obligatoire avant le premier test public** (le test entre amis ★ s'en passe) ; place exacte dans le plan à fixer par un chef de projet (`docs/conception.md` §2) | Systèmes (serveurs, téléportations) + Décor (construction du hall et du couloir) |
| 10 | Contrôle qualité et bilan | Test réel à plusieurs, mobile, performances, bilan | Tests |

**Travail en parallèle autorisé** sur des systèmes différents (ex. Décor sur le pont, le hall ou les assets pendant que Systèmes fait les phases 3 à 5), en respectant « un seul système à la fois » (§14). La **création d'assets** (phase 9) peut commencer à tout moment, sans toucher aux systèmes en cours, en suivant `docs/conception.md` §12.
