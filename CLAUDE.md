# LAST STOP — Instructions permanentes (v4)

> Mise à jour du 2 décembre 2026. Remplace la v3.
> Nouveautés : **nouveau concept de jeu** (le pont, les deux wagons, le monstre « gardien du wagon », voir [`docs/conception.md`](docs/conception.md)), **organisation en plusieurs conversations**, **deux chefs de projet à égalité** (§1), rôles et dépôt mis à jour (§1, §3, §14).
> État du projet décrit (5 décembre) : V0.1.1 validée, V0.2 close (portes validées par l'usage), **V0.3 : phases 0, 1 et 2 validées**, barres verticales des wagons retirées ; **phase 3 (boucle de réparation) : plan validé**, construction en cours (« Systèmes de jeu »).

Ce fichier contient les **règles de travail**. Le **jeu lui-même** (concept, déroulé, monstre, victoire, équilibrage) est décrit dans `docs/conception.md` : **le lire au début de chaque conversation**, en plus de ce fichier.

---

## 1. Rôles

- **Chefs de projet : Abderrahim** (GitHub `Mousko213IQ`) **et Valentin** (« Pilmix », Studio `PilMix_edit`). Ils ont **les mêmes pouvoirs** : définissent les objectifs, valident chaque version et chaque phase, prennent les décisions importantes. **L'accord d'un seul des deux suffit** : aucun n'a besoin d'attendre l'autorisation de l'autre. Chacun travaille avec son propre assistant Claude. Abderrahim souhaite superviser plutôt qu'écrire les scripts. Valentin est chargé de rédiger et maintenir ce `CLAUDE.md` et peut donner des instructions de travail à son assistant dans Studio.
  - **Désaccord** : si les deux chefs donnent des consignes contradictoires, l'assistant ne tranche pas : il le signale et attend qu'ils s'accordent.
  - **Information mutuelle** : toute validation ou décision importante est consignée (message de commit, `docs/conception.md` ou ce fichier) pour que l'autre chef la retrouve.
- **Assistant (développeur principal et architecte technique)** : développe directement dans Roblox Studio via le serveur MCP `Roblox_Studio`, en Luau. Propose des améliorations pertinentes sans modifier arbitrairement les objectifs fixés. Deux assistants (un par collaborateur) peuvent travailler sur le projet : ils suivent les mêmes règles.

## 2. Le jeu

**LAST STOP** est un jeu Roblox d'horreur, de survie et de coopération, pensé pour **2 à 6 joueurs** (solo possible, difficulté adaptée).

Résumé (détail complet dans `docs/conception.md`) : l'équipe monte dans un train de nuit à la station LAST STOP. Au milieu d'un pont, deux wagons se détachent et s'immobilisent ; une créature géante, trop grande pour entrer, se pose dessus. Un autre train arrive sur la même voie : les joueurs ont une dizaine de minutes pour comprendre la panne, récupérer les pièces dans l'autre wagon sous le regard du monstre, réparer, et quitter le pont. Parties de **12 à 15 minutes**, rejouables (pannes tirées au hasard, événements).

- Ambiance : sombre, immersive, inquiétante, mais **lisible** (jamais excessivement sombre). Horreur adaptée au public Roblox : tension et jumpscares oui, gore non.
- Cible : **PC et mobile**. Les performances comptent à chaque décision.
- Vision à long terme : le projet pourrait devenir un jeu monétisé, avec communication et marketing. **Rien dans le code ou le projet ne touche à la monétisation sans autorisation explicite** (voir §4).

> L'ancien concept (« train qui traverse des stations dangereuses jusqu'au terminus ») est **remplacé**. Les systèmes déjà construits (voyage, portes, station LAST STOP) restent utiles pour l'embarquement et le départ.

---

## 3. Méthode de travail

Développement **progressif, version par version, phase par phase**.

Pour chaque nouvelle fonctionnalité :
1. Examiner l'état actuel du projet (lecture seule).
2. Présenter une courte proposition technique (architecture, choix, plan en phases, décisions à valider).
3. **Attendre la validation** avant tout changement important.
4. Réaliser les modifications directement dans Studio.
5. Tester avec les outils disponibles.
6. Corriger les problèmes identifiés.
7. Fournir un bilan : ce qui est terminé, ce qui reste, ce qui a **effectivement** été testé.

Règles de séquencement :
- **Une phase à la fois.** Ne jamais enchaîner automatiquement avec la phase suivante : attendre la validation explicite.
- Quand l'autorisation ne porte que sur une phase précise, ne rien commencer d'autre.
- Les tests jetables se font **sans modifier durablement le projet** (objets créés en session Play uniquement, ou clairement retirés ensuite).
- Après chaque grande phase : vérifier que les objets sont créés, que le résultat est cohérent, et inspecter par captures quand c'est possible.

### Règle de conception : s'appuyer sur les jeux qui marchent
**Pour chaque décision ou proposition de conception** (mécanique, monstre, équilibrage, interface, progression, durée…), l'assistant :
1. **Regarde comment les jeux les plus connus traitent la question** : en priorité les jeux d'horreur Roblox à succès (DOORS, Pressure, 99 Nights in the Forest, Dead Rails, The Mimic, Piggy, Forsaken, Evade…), et quand c'est pertinent les références hors Roblox (Lethal Company, R.E.P.O., Dead by Daylight, Five Nights at Freddy's…). **Recherche web** si nécessaire, plutôt que de se fier à sa mémoire.
2. **Explique ce qui fonctionne chez eux et pourquoi** (ce que ça apporte au joueur), et ce qui ne fonctionne pas.
3. **L'adapte à LAST STOP** : nos contraintes (Roblox, PC et mobile, 2 à 6 joueurs, huis clos sur le pont, monstre gardien du wagon, parties de 12 à 15 min) et nos décisions déjà prises (`docs/conception.md`).
4. **Propose des options concrètes avec sa recommandation**, puis laisse décider un chef de projet.
5. **Cite ses sources** pour tout chiffre ou fait vérifiable, et signale une source peu fiable ; ne jamais présenter un chiffre non vérifié comme sûr.

Les enseignements durables vont dans `docs/conception.md` §9 (« Ce qui fait marcher un jeu d'horreur Roblox »).

### Organisation en conversations
Pour éviter les conversations trop longues, le travail est réparti en plusieurs conversations, chacune avec un rôle :

| Conversation | Rôle |
|---|---|
| **Direction du projet** | Réfléchir, décider, tenir `docs/conception.md` et ce fichier à jour. **Seule conversation qui modifie la conception.** On n'y construit rien. |
| **Systèmes de jeu** | Code du gameplay (déroulé d'une partie, monstre, victoire/défaite, multijoueur). |
| **Décor et ambiance** | Pont, wagons, éclairage, sons, effets. |
| **Cinématiques** | Intro (détachement, BOUM, pattes) et fin. |
| **Tests et corrections** | Faire tourner le jeu, trouver et corriger les bugs. |

Chaque conversation de travail **commence par lire `CLAUDE.md` et `docs/conception.md`**. Si elle a besoin d'une décision de conception, elle la demande au lieu de l'inventer.

### Choisir la bonne conversation, le bon modèle et le bon effort
Les chefs de projet choisissent eux-mêmes le modèle et l'effort au lancement d'une conversation ; l'assistant ne peut pas les changer. **L'assistant doit donc les conseiller avant de commencer une tâche** :
- **Avant de commencer** (et en particulier au passage de la réflexion au code), il dit en une ligne si la tâche doit se faire **dans cette conversation ou dans une nouvelle**, et avec **quel modèle et quel effort**. Si la conversation actuelle n'est pas la bonne, il **ne commence pas** : il indique la conversation à ouvrir et le prompt à utiliser (`docs/prompts-conversations.md`).
- **Il conseille d'ouvrir une nouvelle conversation** quand : la tâche relève d'une autre conversation (§3, tableau ci-dessus) ; on change de phase ; la conversation actuelle devient longue (risque d'oublier des détails) ; ou le modèle et l'effort actuels ne conviennent pas à la tâche.
- Repères (à adapter à la difficulté réelle) :

| Type de tâche | Modèle | Effort |
|---|---|---|
| Décisions de conception, analyse des jeux de référence | Opus | Élevé |
| Systèmes complexes (monstre, machine de partie, multijoueur, sécurité serveur) | Opus | Élevé |
| Systèmes simples, interface, cinématiques | Opus | Moyen |
| Décor, éclairage, sons, assets | Sonnet | Moyen |
| Tests, corrections de bugs ciblés | Sonnet | Moyen |
| Petites retouches (texte, valeur de réglage, renommage) | Sonnet | Faible |

Les prompts de démarrage de chaque conversation sont dans **`docs/prompts-conversations.md`**.

### Skills à utiliser
**Prérequis : le plugin `roblox-dev`** (annuaire de plugins Claude) doit être installé sur le compte du collaborateur. Au début de chaque conversation, l'assistant vérifie que ses skills sont disponibles (`roblox-dev:…`). S'ils manquent, il le signale et propose de l'ajouter (recherche du plugin « roblox-dev » puis carte d'installation) : **l'installation se fait par le collaborateur**, l'assistant ne peut pas l'imposer. Installé pour Valentin le 2 décembre ; **à installer côté Abderrahim**.

Trois familles de skills :
1. **Skills Roblox Studio** (fournis par le serveur MCP, toujours à jour) : appeler `list_roblox_skills` en début de tâche Roblox, puis `get_roblox_skill`. Ne jamais se fier à sa mémoire pour une API Roblox.
2. **Plugin `roblox-dev`** : bonnes pratiques Luau / Roblox en production.
3. **Skills de méthode `superpowers`** : façon de travailler.

| Conversation | Skills Roblox Studio | Skills `roblox-dev` | Skills de méthode |
|---|---|---|---|
| Direction du projet | `rbx-docs-search` (vérifications) | — | `brainstorming` (+ recherche web sur les jeux de référence, §3) |
| Systèmes de jeu | `rbx-docs-search`, `rbx-unit-test`, `rbx-configs-experimentation` (équilibrage) | `roblox-architecture`, `roblox-security`, `new-system`, `luau-strict-typing` | `writing-plans`, `test-driven-development`, `systematic-debugging`, `verification-before-completion` |
| Décor et ambiance | `rbx-docs-search`, `rbx-scene-analysis`, `rbx-perf-profiling`, `rbx-device-simulator-lua` | `roblox-performance`, `roblox-ui` | `writing-plans`, `verification-before-completion` |
| Cinématiques | `rbx-docs-search`, `rbx-network-simulator` | `roblox-ui`, `roblox-security` | `writing-plans`, `verification-before-completion` |
| Tests et corrections | `rbx-debug`, `rbx-unit-test`, `rbx-perf-profiling`, `rbx-network-simulator`, `rbx-device-simulator-lua` | `roblox-testing`, `review` (agent `roblox-reviewer`) | `systematic-debugging`, `verification-before-completion` |

Plus tard : `rbx-instrument-analytics` (mesurer où les joueurs abandonnent), `roblox-dev:roblox-datastores` (sauvegarde de la progression), `roblox-dev:setup` (si Rojo est activé). **Les skills qui touchent à la monétisation ou à la publication (`rbx-open-cloud-usage`) ne s'utilisent qu'avec l'autorisation explicite d'un chef de projet** (§4).

---

## 4. Règles de sécurité et de validation

- **Ne jamais publier** une version, créer des achats, modifier la monétisation ou supprimer des éléments importants sans autorisation explicite d'un chef de projet.
- **Sauvegarde avant toute opération majeure.** Les sauvegardes existantes ne sont jamais supprimées. Elles sont dans `ServerStorage.Backups` :
  - `V0_1` : projet à la fin de la V0.1 ;
  - `V0_1_1` : V0.1.1 validée (carte, scripts, réglages Lighting) ;
  - `V0_2_Phase1` : scripts avant la réécriture de la Phase 2 ;
  - `V0_2_Phase2` : scripts à la fin de la V0.2 (4 décembre) ;
  - `V0_3_Wagons` : intérieur des deux wagons avant le retrait des barres (5 décembre).
- **Préserver intégralement** les éléments validés (wagons, station, portes physiques). Contrôle d'intégrité par signature de la carte (**833 parts** depuis le retrait des barres le 5 décembre ; 857 avant) comparée à `V0_1_1`, les écarts connus étant listés dans `docs/en-cours.md`.
- **Aucun asset externe non vérifié**, aucun modèle contenant des scripts. Les sons : seulement des identifiants dont la disponibilité est vérifiée par chargement réel.
- **Ne jamais affirmer qu'un test est réussi sans l'avoir effectué.** Un test solo n'est **jamais** une validation multijoueur ; l'indiquer clairement.
- **Pas de RemoteEvent / RemoteFunction qui permettrait à un client de contourner un verrouillage.** Le serveur est l'autorité sur le voyage, les portes, les stations, les collisions, le monstre, les réparations, la victoire et les événements importants. Les clients n'affichent que le visuel.
  - **RemoteEvent autorisés** (chacun validé par un chef de projet) : `PlayerAction` (phase 3 de la V0.3, validé le 5 décembre par Valentin) : deux actions seulement, `Drop` (lâcher l'objet porté) et `ToggleLamp` (allumer ou éteindre sa lampe), contrôlées par le serveur (limite de fréquence, liste fermée, joueur en partie et porteur de l'objet ou de la lampe).
- **Enregistrement et publication** (décidé le 3 décembre) : **Abderrahim et Valentin peuvent tous deux faire Ctrl+S et publier sur Roblox**, chacun de son côté, sans l'accord de l'autre. **Les assistants ne publient jamais d'eux-mêmes**, seulement sur demande explicite d'un chef de projet ; ils peuvent faire Ctrl+S après une phase validée.
- **Git / GitHub** : voir les règles dédiées au §14 (jamais de secret ni de token versionné, jamais de `.rbxl` dans Git, commits et envois seulement sur demande).

---

## 5. Règles techniques

- Utiliser les outils MCP locaux de Studio en priorité ; **effectuer le travail** plutôt que fournir du code à copier.
- Bonnes pratiques Luau ; séparer serveur / client / modules partagés ; architecture modulaire et évolutive.
- Préserver l'existant, éviter les modifications destructrices ; ne pas reconstruire depuis zéro, **améliorer** modèles, architecture et scripts existants.
- Performances raisonnables sur PC et mobile : budget **< 250 parts de décor mobile** (indicatif, à ajuster par mesures), déplacements par groupes, éviter les opérations inutiles à chaque image.
- Collisions et gameplay : **toujours cohérents avec l'état serveur**.
- **Toutes les valeurs d'équilibrage sont configurables** dans des modules partagés (compte à rebours, agressivité du monstre, nombre de pannes, délais de réanimation…), jamais codées en dur.
- Accessibilité : pas de flash agressif (voyants ≤ 2,5 Hz), respect de `GuiService.ReducedMotionEnabled` (pulsation douce à la place du clignotement), secousses de caméra légères et désactivables (y compris celles du monstre).
- Langue (décidé le 5 décembre, pour l'international ; remplace « tout en français ») : **tout le texte joueur est en anglais** (HUD, panneaux, sous-titres, annonces, avertissements). La **langue source du jeu est l'anglais** ; la **traduction automatique de Roblox** affiche les autres langues, dont le français (Proposé : qualité à vérifier dans les réglages de traduction). Les échanges avec les chefs de projet, les documents et les messages de commit **restent en français**. Noms des gares : question ouverte (`docs/conception.md` §11).

### Conventions d'attributs et de tags (voir `TrainConfig`)
- Tags : `TrainLight`, `StationLight`, `FlickerLight`, `TrainDoor`, `DoorOccupant` (modèle PNJ ou de test pris en compte dans l'encadrement des portes), `EmergencyLight` (veilleuses de secours du wagon B, posées par « Décor » dans `Map.Train.Wagon_2` ; allumées sur les copies du pont, éteintes dans le train du quai).
- Attributs : `DoorState`, `DoorTargetState`, `DoorSide` (`PosZ` / `NegZ`, dans le repère du train), `DoorSync` (JSON répliqué par porte), `DoorNotice` (avis personnel posé sur le **joueur** par le serveur), `PlatformSide`, `LightMode` (`Normal` / `Blackout` / `Surge`, groupe Train et groupe Station).

---

## 6. Communication

- Répondre en **français**, de façon claire et structurée, ton direct, tutoiement.
- Pas d'explications techniques excessives sauf si nécessaires à une décision ou à la résolution d'un problème.
- Éviter compliments systématiques et enthousiasme artificiel ; signaler les mauvaises pratiques, risques de sécurité et limites techniques ; remettre en question une idée si une meilleure approche existe, en expliquant pourquoi.
- Si une information est incertaine, le dire plutôt que d'inventer.
- **Compte rendu type** : ce qui est terminé / ce qui reste / ce qui a été testé (et comment) / problèmes rencontrés / limites / décisions demandées. Donner des chiffres (parts, lumières, durées, mesures).

---

## 7. État du projet

### Monde (V0.1.1 — validée)
- `Workspace.Map` : **833 parts**, 22 lumières (857 jusqu'au retrait des 24 barres le 5 décembre).
  - `Train` (modèle indépendant de la station, pivot `TrainRoot` en (0 ; 3,5 ; 0), 541 parts) : `Wagon_1`, `Wagon_2`, `Soufflet`. Le train est orienté le long de X, quai côté **+Z (PosZ)**. Dans le nouveau concept : `Wagon_1` = **wagon A** (poste de commande, portes fermées et verrouillées au quai), `Wagon_2` (x > 0) = **wagon B** (pièces, **le seul où l'on monte au quai**) — confirmé le 5 décembre par la validation du plan de la phase 1 de la V0.3 (Valentin).
  - **Intérieur des wagons** (mesuré le 5 décembre) : 15 studs de large, 10,5 studs sous plafond ; allée de 10 studs entre les bancs, réduite à 7,6 studs par 12 barres verticales par wagon. Décidé le 5 décembre (Valentin) : **élargir l'allée** en retirant ces barres (garder les mains courantes au-dessus des bancs) et en affinant les bancs si besoin, **sans déplacer les sièges utilisés par le déroulé de la partie** ; l'échelle des wagons (64 × 16) est conservée. Exception autorisée à « préserver intégralement les wagons » (§4) : sauvegarde avant, puis nouvelle signature de référence de la carte. **Fait le 5 décembre** (« Décor et ambiance ») : 24 barres retirées, mains courantes et sièges inchangés, sauvegarde `ServerStorage.Backups.V0_3_Wagons`.
  - `Station` (LAST STOP) : quai de 160×24, auvent, lampes, signalétique, objets abandonnés. Décidé le 4 décembre : le quai sera **fermé par le décor** (`docs/conception.md` §2).
  - `Environnement` : arbres proches et lointains, signal, brume basse.
- À la racine de `Workspace`, hors `Map` : une `Baseplate` et une `Part` (observées le 2 décembre). Restes de tests probables : **ne pas supprimer sans accord**.
- Un seul `SpawnLocation`, dans le wagon 1 (`Interieur`), en (−47 ; 0).
- Portes : 8 modèles `Porte_W{1|2}_X{±…}_{PosZ|NegZ}` (2 vantaux chacun). **PosZ = côté quai (ouvertes par défaut), NegZ = côté nature (fermées et verrouillées à LAST STOP).**
- Éclairage nocturne : `OutdoorAmbient` pour l'extérieur, `Ambient` bas pour l'intérieur ; ciel étoilé conservé ; DepthOfField et SunRays désactivés (mobile).
- Streaming : `StreamingEnabled` conservé. `Train` en **Persistent**, `Station` en **Atomic**. Ne pas rendre d'autres modèles Persistent sans nécessité (comparer plus tard Train Atomic vs Persistent en test de performance).

### Scripts (arborescence)
```
ServerScriptService
├─ ServerMain                (Script : assemble les services)
└─ Services
   ├─ ServiceRegistry        (accès aux instances actives)
   ├─ StationService         (station courante/suivante ; PrepareNext / CancelPrepared)
   ├─ JourneyService         (machine à états serveur du voyage)
   ├─ DoorService            (autorité serveur sur les portes)
   ├─ DebugBridge            (pont de test, Studio uniquement)
   ├─ PassengerService       (V0.3 : autorité serveur sur « qui est à bord » du wagon B)
   └─ MatchService           (V0.3 : machine serveur de la partie, Quai → Intro → Survie → Fin → Retour)
└─ UnitTestRunner            (Script désactivé : l'activer puis Play pour lancer les tests de ServerStorage.UnitTest)
ReplicatedStorage.Shared
├─ TrainConfig               (constantes, tags, attributs, streaming)
├─ Signal                    (utilitaire d'événements)
├─ JourneyDefinitions        (phases, durées, transitions, route, portes)
├─ JourneyState              (lecteur de l'état répliqué)
├─ DoorSync                  (contrat de synchro des portes)
├─ DoorVisuals               (animation visuelle côté client)
├─ BoardingRules             (V0.3 : règles pures du départ, testables)
└─ MatchDefinitions          (V0.3 : réglages du quai et de la partie, dont SoloWhenAlone)
StarterPlayer.StarterPlayerScripts
├─ LightFlickerClient        (vacillement 100 % client, LightMode)
├─ JourneyClient             (état du voyage, attribut JourneyReady)
├─ DoorClient                (animation des portes + HUD d'avertissement)
└─ MatchClient               (V0.3 : affichage seul — décompte du quai, fondus)
Workspace.Provisoire         (V0.3 : SpawnQuai, PontProvisoire, ArriveePont ; à remplacer par le vrai pont)
```
Arborescence relevée dans Studio le 5 décembre, après la phase 1 de la V0.3.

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

**`AutoStart = false`** (`JourneyDefinitions.Settings`). Le voyage ne démarre pas automatiquement tant que portes, embarquement et sécurité ne sont pas tous opérationnels. Les cycles de test se lancent manuellement.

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
| 2 | Pont en formes simples | **Validée le 5 décembre** (Valentin). `Workspace.Pont` (270 parts, tablier de 30 studs), repères `EmplacementWagonA/B` et `ArriveePont`. Pas encore testé en jeu : marche et saut contre les garde-corps | Décor |
| 3 | Boucle de réparation, sans monstre | **Plan validé le 5 décembre** (Valentin), construction en cours. 3 pannes, indices, casiers à code, un objet porté à la fois, lampes, planches, frein anti-troll, compte à rebours du train, victoire et collision. Plan : `docs/superpowers/plans/2026-12-05-v03-phase3-reparation.md` | Systèmes |
| 4 | Le monstre (V1) | Directeur, sauts de toit en toit, faisceau par les fenêtres, balayage du pont, ouïe, frappe, faux signaux (silhouette provisoire) | Systèmes |
| 5 | La mort | À terre et relevé (2 fois), défibrillateur, spectateur, relevé auto en solo, défaite si tous à terre, recalcul de l'agressivité | Systèmes |
| ★ | Premier test réel | Partie complète à 2 ou 3 joueurs : est-ce que ça fait peur, est-ce qu'on a envie de rejouer ? Ajustements | Tests + chefs |
| 6 | Cinématique d'intro | Départ, décor qui défile, tunnel, téléportation, pattes, détachement, passage direct au jeu, version courte | Cinématiques |
| 7 | Fin de partie | Cinématique de victoire ou de collision, résultats, retour au quai, nouveau train | Cinématiques |
| 8 | Son et accessibilité | Sons vérifiés, sous-titres directionnels, vibration mobile, réduction des mouvements | Décor |
| 9 | Habillage | Décor final, modèle du monstre, objets (`docs/conception.md` §12) | Décor |
| 9 bis | Hall et serveurs de partie | Univers à deux places : **Hall** (apparition, couloir de 10 s de marche maximum, quai, train d'équipe + train solo) et **Partie** (pont, wagons, monstre ; 6 joueurs max) ; un serveur réservé par partie (`TeleportService:ReserveServer`), changement de serveur dans le noir du tunnel, retour au hall en fin de partie. **Obligatoire avant le premier test public** (le test entre amis ★ s'en passe) ; place exacte dans le plan à fixer par un chef de projet (`docs/conception.md` §2) | Systèmes (serveurs, téléportations) + Décor (construction du hall et du couloir) |
| 10 | Contrôle qualité et bilan | Test réel à plusieurs, mobile, performances, bilan | Tests |

**Travail en parallèle autorisé** sur des systèmes différents (ex. Décor sur le pont, le hall ou les assets pendant que Systèmes fait les phases 3 à 5), en respectant « un seul système à la fois » (§14). La **création d'assets** (phase 9) peut commencer à tout moment, sans toucher aux systèmes en cours, en suivant `docs/conception.md` §12.

---

## 13. Checklist avant tout compte rendu de phase

- [ ] Travail fait sur la **version en ligne** (`placeId 137362623389121`, Team Create), jamais sur un `.rbxl` local (§14) ; `docs/en-cours.md` mis à jour.
- [ ] Sauvegarde présente avant les changements importants.
- [ ] Scripts créés / modifiés listés (arborescence).
- [ ] Fonctionnalités opérationnelles décrites avec chiffres.
- [ ] Tests réalisés **et leur mode** (solo, instance isolée, vrai joueur, simulation) ; ce qui n'a **pas** pu être testé (multijoueur, mobile, accessibilité).
- [ ] Console sans erreur (les avertissements volontaires des scénarios de test sont indiqués).
- [ ] Intégrité de la V0.1.1 confirmée (signature de la carte).
- [ ] Aucun RemoteEvent ajouté sans validation ; aucune publication ; aucun asset externe.
- [ ] `docs/conception.md` respecté ; toute décision de conception nouvelle signalée au lieu d'être prise seul.
- [ ] Toute proposition de conception s'appuie sur ce que font les jeux à succès, adapté à LAST STOP, avec sources (§3).
- [ ] État précis du projet avant la phase suivante et décisions demandées.
- [ ] **Ne pas enchaîner** avec la phase suivante avant validation.

---

## 14. Dépôt GitHub et collaboration

### Dépôt
- **Dépôt GitHub privé** : `Mousko213IQ/last-stop`. Contenu : `CLAUDE.md` (ce fichier), `docs/conception.md` (le jeu), `docs/prompts-conversations.md` (prompts de démarrage des conversations), `docs/en-cours.md` (qui travaille sur quoi), `assets/` (références et sources des assets, voir `docs/conception.md` §12), `README.md`, `.gitignore`.
- **Clone local d'Abderrahim** : `Documents\LAST STOP\last-stop` (via WSL), à côté du fichier `LAST STOP.rbxl`.
- **Clone local de Valentin** : via GitHub Desktop ; dossiers de travail `E:\Jeux Roblox\`.
- Les deux assistants ont le dépôt rattaché à leur session avec droit d'écriture.
- Option ultérieure : **Rojo** pour synchroniser les scripts Studio avec des fichiers Git, à envisager **après la validation de la Phase 2**.

### Organisation : deux outils, deux rôles
| Besoin | Outil |
|---|---|
| Édition **en direct** de la carte et des scripts dans Studio | **Team Create** (la carte `.rbxl` n'est jamais versionnée dans Git : binaire, non fusionnable) |
| Historique, relecture, documentation, scripts versionnés | **GitHub** (+ Rojo plus tard) |

Si Team Create et Rojo gèrent les mêmes scripts, ils peuvent s'écraser : **une seule source de vérité pour les scripts** devra être choisie avant d'activer Rojo.

### Règles Git pour l'assistant
- **Commit et envoi uniquement sur demande** d'un collaborateur. Pas d'initiative.
- **Une branche par fonctionnalité** (ex. `phase-3-embarquement`, `conception-pont`) avec fusion par pull request ; **chaque chef de projet peut fusionner dans `main`, y compris ses propres PR** : Abderrahim et Valentin ont exactement les mêmes permissions, et l'accord de l'autre n'est pas nécessaire. L'assistant ne retarde pas une fusion et ne la « rappelle » pas à l'autre chef ; il peut fusionner une PR sur demande explicite de son chef de projet.
- **Jamais** de `.rbxl` / `.rbxlx` dans Git. **Jamais** de jeton, mot de passe, clé ou fichier d'environnement dans le dépôt ni dans le chat.
- Les messages de commit sont en français, courts, explicites.
- Un commit n'est jamais un substitut à la sauvegarde `ServerStorage.Backups` avant une opération majeure.
- Ne pas supprimer de branche ni réécrire l'historique (`push --force`, `reset --hard` sur du travail partagé) sans autorisation explicite.
- **`CLAUDE.md` et `docs/conception.md`** ne sont modifiés que sur demande explicite d'un collaborateur, idéalement depuis la conversation « Direction du projet ».

### Une seule version du monde (décidé le 3 décembre)
Problème constaté le 3 décembre : `DoorTestConsole` existait dans la copie locale d'Abderrahim (`LAST STOP.rbxl`) mais **pas dans la version en ligne** partagée. Deux versions du monde = du travail perdu ou écrasé. Règles :
1. **La seule version de référence du monde est la place en ligne** `LAST STOP` (`placeId 137362623389121`), ouverte dans Studio **en Team Create** (Studio → Expériences → LAST STOP). **Personne ne travaille sur un fichier `.rbxl` local.** Un `.rbxl` local ne sert que de **copie de secours exportée**, jamais de base de travail.
2. **Vérification obligatoire par l'assistant au début de chaque session Studio** : appeler `list_roblox_studios` et vérifier que l'instance visée a `persistedToCloud = true` et `placeId = 137362623389121`. **Si ce n'est pas le cas (fichier local, autre place), l'assistant ne modifie rien** et prévient le chef de projet.
3. **Rapatrier ce qui n'existe qu'en local** : si un élément n'existe que dans une copie locale, le chef de projet concerné le copie dans la version en ligne (copier-coller entre deux fenêtres Studio), puis l'assistant vérifie sa présence.
4. **Annoncer avant de travailler** : avant de modifier Studio, l'assistant inscrit dans **`docs/en-cours.md`** le système concerné, le chef de projet, la conversation et la date, puis l'en retire à la fin (statut « terminé »). Il **vérifie d'abord ce fichier** : si le système est déjà pris par l'autre chef de projet, il **ne commence pas** et le signale. Exception à la règle « commit seulement sur demande » : l'assistant peut committer et pousser **directement sur `main`** les seules modifications de `docs/en-cours.md`.
5. **Partager ce qui est fait** : en fin de phase, l'assistant fait Ctrl+S (§4) pour que les changements soient enregistrés dans la version en ligne, et le note dans `docs/en-cours.md`. La **publication** du jeu pour les joueurs reste séparée (§4).

### Règles de collaboration
- **Un seul collaborateur (et son assistant) modifie un même système à la fois**, car les modifications MCP en direct dans Studio peuvent entrer en conflit. Avant de commencer, dire sur quoi on travaille.
- **Qui valide les phases ?** Abderrahim **ou** Valentin, les deux étant chefs de projet à égalité ; une seule validation suffit (décidé le 2 décembre 2026).
- **Qui fait Ctrl+S et les publications ?** Les deux chefs de projet ; les assistants seulement Ctrl+S après une phase validée, et ne publient que sur demande explicite (§4, décidé le 3 décembre).
- Chaque assistant a son propre contexte : **ce fichier et `docs/conception.md` sont la référence commune**. Toute décision prise dans une conversation y est reportée.

### Décisions en attente
1. Moment d'activation de Rojo et choix de la source de vérité des scripts.
2. Questions ouvertes de `docs/conception.md` §11 (faisabilité technique de la cinématique et de la téléportation, devenue un changement de serveur ; histoire ; nom du monstre ; lampes dans le wagon A alors qu'on démarre dans le B ; sens des coups sur le toit).
3. Place de la phase « Hall et serveurs de partie » (9 bis) dans le plan V0.3 (§12).

Décisions prises le 2 décembre 2026 (Valentin et Abderrahim) : départ (maintien 3 s, compte à rebours 15-20 s, pas d'annulation), mort (à terre, défibrillateur à transporter, spectateur, relevé automatique en solo), équilibrage (2-4 d'abord, recalcul de l'agressivité si des joueurs partent, temps de base réglable par palier) et durée (12-15 min). Détail : `docs/conception.md` §6 à §8.

Décisions prises le 3 décembre 2026 (Valentin) : les 3 pannes (fusibles, batterie, frein), le contenu du wagon B, un seul objet porté à la fois, les lampes (une par joueur dans le wagon A, fixées à l'épaule, visibles par le monstre) et la boutique de départ reportée. Détail : `docs/conception.md` §6 et §10. Valentin autorise son assistant à fusionner les pull requests (3 décembre).

Décisions prises le 3 décembre 2026 (Valentin, avec les remarques d'Abderrahim ; l'enchaînement, le banc et le minimum de 2 joueurs sont remplacés par le paragraphe suivant) : monstre (deux sens, un signal et une parade par comportement, « directeur », ne pas bouger ou condamner la fenêtre, reste sur les toits), enchaînement quai → trajet tutoriel → tunnel → pont, quai en salle d'attente (banc = prêt, minimum 2 joueurs), wagon A à l'avant et B à l'arrière, aucune chute possible, 2 relevés puis la 3ᵉ chute tue, sous-titres directionnels et vibration. Les décisions du document « Idées LAST STOP » sont toutes reportées. Détail : `docs/conception.md` §2 à §5, §7 et §11.

Décisions prises le 3 décembre 2026 (Valentin, suite) : **tout mouvement du train en cinématique non jouable** (remplace le trajet tutoriel jouable), **monde construit en entier + téléportation dans le noir du tunnel** (remplace « une seule zone de station »), monter dans le wagon = prêt (compteur, compte à rebours anti-blocage), **jouable en solo** (minimum 1 joueur), **100 studs entre les wagons**, transition directe de la caméra vers le jeu (repli : fondu au noir). Détail : `docs/conception.md` §2 à §4.

Décisions prises le 3 décembre 2026 (Valentin, fin de matinée) : **plan V0.3 en phases** (§12), **direction artistique** « sombre, minimaliste, façon DOORS », maximum de détail sur le monstre, **règles des assets** (tout fait par l'équipe, outils de Studio et Meshy, validation avant intégration, budgets, noms en anglais avec tirets, dossiers `assets/` et `ReplicatedStorage/Assets/`), références du monstre dans `assets/references/`, idée de **petites entités de pression** (à détailler). Détail : `docs/conception.md` §5 et §12.

Décisions prises le 3 décembre 2026 (Valentin, fin de matinée, suite) : **Ctrl+S et publication** par les deux chefs de projet (assistants : Ctrl+S après phase validée, publication seulement sur demande), **un train par serveur** (6 joueurs max ; cible remplacée le 5 décembre par le hall et un serveur réservé par partie), apprentissage en jouant avec **indications optionnelles**, **compte à rebours sans chiffres** (horloge, radio, klaxon), **chat vocal de proximité**, batterie lâchée = **BANG** qui attire le monstre, **badges dès la V0.3**, pas d'événements en V0.3, écran de fin et commandes mobiles, **boutique future avec monnaie en jeu et Robux** (feu vert explicite au moment de la construire). Histoire et nom du monstre en réflexion. Détail : `docs/conception.md` §6, §9 à §11 et §13.

Décision prise le 3 décembre 2026 (Valentin) : l'assistant **conseille avant chaque tâche** la conversation, le modèle et l'effort à utiliser (§3) ; les prompts de démarrage sont versionnés dans `docs/prompts-conversations.md`.

Décision prise le 3 décembre 2026 (Valentin) : **une seule version du monde** (la place en ligne en Team Create, jamais de `.rbxl` local comme base de travail), vérification par l'assistant au début de chaque session, et suivi de « qui travaille sur quoi » dans `docs/en-cours.md` (§14).

Décisions prises le 5 décembre 2026 (Valentin, conversation « Systèmes de jeu », reportées par « Direction du projet » ; remplacent sur ces points celles du 3 décembre) : **on ne monte que dans le wagon B** (portes du A fermées et verrouillées au quai, le A ne s'ouvre que sur le pont), **la partie commence dans le wagon B** ; **entrer dans le B = prêt**, départ **5 s** après « plein » (6/6 ou tous les joueurs présents), sinon **compte à rebours de 20 s à partir de 2 joueurs à bord** ; **train solo** séparé dans le hall ; **décompte chiffré en haut de l'écran sur le quai** (la règle « pas de chiffres » ne vise que la survie) ; **hall de gare** où l'on apparaît, **couloir de 10 s de marche maximum** jusqu'au quai ; **grand hall + un serveur réservé par partie** avant le premier test public (remplace « un train par serveur » et « plusieurs trains par serveur : plus tard ») ; `Wagon_2` = wagon B confirmé. Détail : `docs/conception.md` §2, §3, §4, §8, §10, §11 et §13 ; plan : `docs/superpowers/plans/2026-12-05-v03-phase1-quai-deroule.md`.

Décisions prises les 4 et 5 décembre 2026 (Valentin, conversation « Direction du projet ») :
- **Bug 2, quai sans limites** : option A, **quai fermé par le décor** (mur ou grille derrière le quai, barrières aux deux bouts, heurtoirs sur la voie au-delà du train, sol limité qui se perd dans la brume à la place de la `Baseplate`, murs invisibles en dernier recours, retour automatique sur le quai). La suppression de la `Baseplate` est autorisée dans ce cadre, après vérification que rien n'en dépend. Conversation « Décor et ambiance ».
- **Bug 3, texte « ISSUE CONDAMNÉE »** : augmenter la résolution plutôt que n'afficher le texte que de près. Corrigé le 4 décembre par « Tests et corrections » (la cause était un z-fighting).
- **Bug 4, panneaux au-dessus du passage entre les wagons** : afficher « WAGON 1 » et « WAGON 2 », sans flèches (en anglais : voir §5).
- **`DoorTestConsole`** : non recréée (§11).
- **`TimeScale`** : sens précisé (§9).
- **Textes du jeu en anglais** (§5).
- **Largeur du train** : élargir l'allée, pas le wagon (§7). À revoir avant la phase 3 si ce n'est pas suffisant.
- **Taille des avatars** : proposé de la fixer à ~5 studs (réglages d'avatar de Roblox, « Custom Scale ») ; **non décidé**, à tester.

Décisions prises le 5 décembre 2026 (Valentin, suite) :
- **Phase 1 de la V0.3 validée**, y compris le réglage **« seul sur le serveur = train solo »** (`MatchDefinitions.Settings.SoloWhenAlone`) : tant que le hall et le train solo n'existent pas, un joueur seul sur le serveur peut partir seul.
- **Lampes dans le wagon A** (question ouverte n° 5 de `docs/conception.md` §11) : la partie commence dans le wagon B **sans lampe** ; la première traversée va du B sombre vers le A éclairé ; **veilleuses de secours** dans le B pour qu'il ne soit jamais dans le noir complet. Détail : `docs/conception.md` §6.

Décisions prises le 5 décembre 2026 (Valentin, conversation « Systèmes de jeu », plan de la phase 3 de la V0.3, décisions D1 à D14 ; reportées par « Direction du projet ») :
- **Victoire d'équipe** (D9) : si au moins un joueur est dans le wagon A quand il repart, **toute l'équipe gagne**, y compris ceux restés sur le pont ; le serveur note « à bord » ou « sur le pont » pour les badges. **Remplace** « un absent ne gagne pas ».
- **Réparer à plusieurs selon le poste** (D11) : dynamo et manivelle du frein jusqu'à 2 joueurs (environ ×1,7 à deux, −15 % par réparateur, comme Dead by Daylight) ; fusibles, branchement de la batterie, planches et frein final : seul.
- **Conception, en résumé** : portes des wagons ouvertes et fixes sur le pont (D2) ; casiers à clavier, code à 3 chiffres (D4) ; 2 fusibles à couleurs et symboles, 3 leurres (D5) ; éclairage de secours dans le A tant que les fusibles manquent (D6) ; départ chiffré de 18 s (D7) ; train à 11 min avec horloge, radio, klaxon et phare (D8) ; course reportée à la phase 4 (D10) ; 4 planches, fenêtres des deux wagons (D12). Détail : `docs/conception.md` §4, §6 et §13.
- **Technique** : copies des wagons sur le pont, train de la gare laissé à quai (D1, §8 décision 3) ; RemoteEvent `PlayerAction` (D3, §4) ; tag `EmergencyLight` (D13, §5) ; textes de `MatchClient` passés en anglais dans cette phase (D14).
