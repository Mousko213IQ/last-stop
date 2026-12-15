# LAST STOP — Instructions permanentes (v5)

> Version allégée du 6 décembre 2026 (v4 : 55 Ko, chargée à chaque échange). **Aucune règle supprimée** : le détail est déplacé.
> - **`docs/conception.md`** : le jeu (concept, déroulé, monstre, victoire, équilibrage). Lire **les sections utiles à la tâche**.
> - **`docs/reference-technique.md`** : anciennes §7 à §12 (état du monde, scripts, architecture, voyage, portes, pièges des outils, plan V0.3), **numéros conservés** (« `CLAUDE.md` §8 » = §8 de ce fichier). **À lire avant de travailler dans Studio.**
> - **`docs/historique-decisions.md`** : qui a décidé quoi et quand (depuis le 2 décembre).
> - **`docs/en-cours.md`** : qui travaille sur quoi, avancement des phases, problèmes connus (**état du projet à jour**).

## 1. Rôles

- **Chefs de projet, à égalité : Abderrahim** (GitHub `Mousko213IQ`) **et Valentin** (« Pilmix », Studio `PilMix_edit`). L'accord d'**un seul** suffit pour valider une phase ou une décision. Chacun a son assistant Claude. Abderrahim supervise plutôt qu'il n'écrit de scripts ; Valentin tient ce fichier.
  - **Désaccord** entre les deux : l'assistant ne tranche pas, il le signale et attend.
  - Toute validation ou décision importante est consignée (commit, `docs/conception.md`, `docs/historique-decisions.md`) pour que l'autre chef la retrouve.
- **Assistant** : développeur principal et architecte technique, travaille directement dans Roblox Studio via le serveur MCP `Roblox_Studio`, en Luau. Propose des améliorations sans changer arbitrairement les objectifs.

## 2. Le jeu (résumé)

Jeu Roblox d'horreur, survie et coopération, **2 à 6 joueurs** (solo possible). Un train de nuit part de LAST STOP ; sur un pont, deux wagons se détachent, une créature géante se pose dessus ; un autre train arrive : ~11 min pour réparer et quitter le pont. Parties de **12 à 15 min**. Ambiance sombre mais **lisible** ; tension et jumpscares oui, gore non. **PC et mobile** (performances à chaque décision). **Rien ne touche à la monétisation sans autorisation explicite** (§4).

## 3. Méthode de travail

1. Examiner l'existant (lecture seule). 2. Proposer un plan court (architecture, phases, décisions à valider). 3. **Attendre la validation** avant tout changement important. 4. Réaliser dans Studio. 5. Tester. 6. Corriger. 7. Bilan : fait / reste / **réellement** testé.

- **Une phase à la fois** ; ne jamais enchaîner sans validation explicite ; une autorisation limitée à une phase ne couvre rien d'autre.
- Tests jetables **sans modifier durablement le projet** (objets créés en Play ou retirés ensuite). Vérifier par captures après chaque grande phase.

### Règle de conception : s'appuyer sur les jeux qui marchent
Pour chaque proposition de conception : regarder comment font les jeux d'horreur à succès (DOORS, Pressure, 99 Nights in the Forest, Dead Rails, The Mimic, Piggy, Forsaken, Evade ; hors Roblox : Lethal Company, R.E.P.O., Dead by Daylight, FNAF), **recherche web** si besoin ; expliquer ce qui marche et pourquoi ; l'adapter à LAST STOP ; proposer des options avec une recommandation, puis laisser décider un chef ; **citer les sources**, signaler une source faible. Enseignements durables : `docs/conception.md` §9.

### Conversations
| Conversation | Rôle |
|---|---|
| **Direction du projet** | Décider, tenir `CLAUDE.md` et `docs/conception.md` à jour. **Seule à modifier la conception.** Ne construit rien. |
| **Systèmes de jeu** | Gameplay : partie, monstre, victoire/défaite, multijoueur. |
| **Décor et ambiance** | Pont, wagons, éclairage, sons, effets. |
| **Cinématiques** | Intro et fin. |
| **Tests et corrections** | Faire tourner le jeu, trouver et corriger les bugs. |

Une décision de conception manquante se **demande**, elle ne s'invente pas. Prompts de démarrage : `docs/prompts-conversations.md`.

### Conseiller conversation, modèle et effort (et économiser le contexte)
Avant de commencer une tâche, l'assistant dit en une ligne si elle se fait **ici ou dans une nouvelle conversation**, avec **quel modèle et quel effort**. Si ce n'est pas la bonne conversation, il ne commence pas et donne le prompt. Il conseille une **nouvelle conversation** à chaque changement de phase ou de tâche, quand la conversation devient longue, ou quand le modèle ne convient pas.

| Tâche | Modèle | Effort |
|---|---|---|
| Conception, analyse des jeux de référence ; systèmes complexes (monstre, partie, multijoueur, sécurité) | Opus | Élevé |
| Systèmes simples, interface, cinématiques | Opus | Moyen |
| Décor, éclairage, sons, assets ; tests et bugs ciblés | Sonnet | Moyen |
| Petites retouches (texte, valeur, renommage) | Sonnet | Faible |

**Économie de contexte** : lire seulement les sections utiles des documents ; ne pas relire un fichier déjà lu ; préférer des recherches ciblées (`grep`, `script_grep`) aux lectures complètes ; une conversation par tâche.

### Skills
Prérequis : plugin **`roblox-dev`** (installé pour Valentin et pour Abderrahim, vérifié le 7 décembre). S'il manque, le signaler et proposer de l'ajouter (installation par le collaborateur).
- **Skills Roblox Studio** (serveur MCP) : `list_roblox_skills` en début de tâche Roblox, puis `get_roblox_skill`. Ne jamais se fier à sa mémoire pour une API Roblox.
- Par conversation : **Direction** `rbx-docs-search`, `superpowers:brainstorming`. **Systèmes** `rbx-docs-search`, `rbx-unit-test`, `rbx-configs-experimentation` ; `roblox-dev:roblox-architecture`, `roblox-security`, `new-system`, `luau-strict-typing` ; `writing-plans`, `test-driven-development`, `systematic-debugging`, `verification-before-completion`. **Décor** `rbx-scene-analysis`, `rbx-perf-profiling`, `rbx-device-simulator-lua` ; `roblox-performance`, `roblox-ui` ; `writing-plans`, `verification-before-completion`. **Cinématiques** `rbx-network-simulator` ; `roblox-ui`, `roblox-security`. **Tests** `rbx-debug`, `rbx-unit-test`, `rbx-perf-profiling`, `rbx-network-simulator`, `rbx-device-simulator-lua` ; `roblox-testing`, `review` ; `systematic-debugging`, `verification-before-completion`.
- Monétisation ou publication (`rbx-open-cloud-usage`) : **seulement avec l'autorisation explicite d'un chef**.

## 4. Sécurité et validation

- **Ne jamais publier**, créer des achats, toucher à la monétisation ni supprimer d'élément important sans autorisation explicite d'un chef.
- **Sauvegarde avant toute opération majeure** dans `ServerStorage.Backups` ; les sauvegardes existantes ne sont **jamais supprimées** : `V0_1`, `V0_1_1` (V0.1.1 validée : carte, scripts, Lighting), `V0_2_Phase1`, `V0_2_Phase2`, `V0_3_Phase1_avant`, `V0_3_Wagons`, `V0_3_Phase3_avant`, `V0_3_Phase4_avant`, `V0_3_Phase5_avant` (relevées dans Studio le 7 décembre), et celles créées depuis (listées dans `docs/en-cours.md`).
- **Préserver intégralement** les éléments validés (wagons, station, portes physiques). Contrôle par signature de la carte (**840 parts**, 22 lumières depuis le 8 décembre : wagons élargis à 24 studs et intérieur « grandes lignes », chantier 1-2a ; 878 auparavant ; exception à la préservation des wagons décidée le 8 décembre, sauvegarde `V0_3_Elargissement_avant`) ; écarts connus dans `docs/en-cours.md`.
- **Aucun asset externe non vérifié**, aucun modèle contenant des scripts ; sons seulement si leur chargement réel est vérifié.
- **Ne jamais affirmer qu'un test est réussi sans l'avoir fait.** Un test solo n'est **jamais** une validation multijoueur.
- **Le serveur est l'autorité** (voyage, portes, collisions, monstre, réparations, victoire, événements). Aucun RemoteEvent / RemoteFunction qui permette de contourner un verrouillage ; **chaque RemoteEvent est validé par un chef**. Autorisé : `PlayerAction` (`Drop`, `ToggleLamp`, contrôlé par le serveur ; validé le 5 décembre ; `Sprint` ajouté par la phase 4, décision M3 validée par Valentin le 5 décembre : le serveur fixe la vitesse et mesure le bruit de course ; `EnterCode` validé par Abderrahim le 14 décembre, à construire au chantier 5 : un chiffre tapé au clavier à l'écran d'un casier, option K2, le serveur vérifie l'état du joueur, la distance, le casier et la fréquence). C'est la **seule** RemoteEvent du jeu (créée au démarrage par `CarryService`).
- **Ctrl+S et publication** : les deux chefs. Les assistants : Ctrl+S après une phase validée ; publication **seulement sur demande explicite**.

## 5. Règles techniques

- Outils MCP de Studio en priorité ; **faire le travail** plutôt que donner du code à copier. Luau propre, serveur / client / partagé séparés, modulaire.
- **Améliorer l'existant**, ne pas reconstruire ; pas de modification destructrice.
- Performances PC et mobile : **< 250 parts de décor mobile** (indicatif), pas d'opération inutile à chaque image.
- Collisions et gameplay **toujours cohérents avec l'état serveur**.
- **Toutes les valeurs d'équilibrage dans des modules partagés**, jamais en dur.
- Accessibilité : voyants ≤ 2,5 Hz, respect de `GuiService.ReducedMotionEnabled`, secousses de caméra légères et désactivables.
- **Langue** : **tout le texte joueur en anglais** (langue source ; traduction automatique de Roblox pour le reste). Documents, échanges et commits **en français**.
- Tags : `TrainLight`, `StationLight`, `FlickerLight`, `TrainDoor`, `DoorOccupant`, `EmergencyLight`. Attributs : `DoorState`, `DoorTargetState`, `DoorSide`, `DoorSync`, `DoorNotice`, `PlatformSide`, `LightMode`. Détail : `TrainConfig` et `docs/reference-technique.md`.
- **Pièges des outils** (détail §11 de la référence) : modifier en mode Édition (arrêter le Play d'abord) ; `execute_luau` exécute une **copie séparée** des modules (piloter les services actifs par `DebugBridge`, Studio uniquement) ; l'identifiant de Studio change à chaque relance.

## 6. Communication

Français, tutoiement, ton direct, clair et structuré. Pas d'explication technique superflue, pas de compliments systématiques ; signaler mauvaises pratiques, risques et limites ; contester une idée si mieux existe ; dire quand on ne sait pas. **Compte rendu** : terminé / reste / testé (et comment) / problèmes / limites / décisions demandées, **avec chiffres**.

## 13. Checklist avant tout compte rendu de phase

- [ ] Travail sur la **version en ligne** (§14) ; `docs/en-cours.md` à jour.
- [ ] Sauvegarde faite avant les changements importants.
- [ ] Scripts créés / modifiés listés.
- [ ] Fonctionnalités décrites avec chiffres.
- [ ] Tests faits **et leur mode** (solo, instance isolée, vrai joueur, simulation) ; ce qui n'a **pas** pu être testé.
- [ ] Console sans erreur (avertissements volontaires indiqués).
- [ ] Intégrité de la carte confirmée (signature).
- [ ] Aucun RemoteEvent non validé, aucune publication, aucun asset externe.
- [ ] `docs/conception.md` respecté ; toute nouvelle décision de conception signalée, pas prise seul.
- [ ] Propositions de conception appuyées sur les jeux à succès, avec sources (§3).
- [ ] État précis et décisions demandées. **Ne pas enchaîner** avec la phase suivante.

## 14. Dépôt GitHub et collaboration

- **Dépôt privé** `Mousko213IQ/last-stop` : `CLAUDE.md`, `docs/` (`conception.md`, `reference-technique.md`, `historique-decisions.md`, `en-cours.md`, `prompts-conversations.md`, plans dans `superpowers/plans/`), `assets/`, `README.md`. Clones : Abderrahim `C:\Users\A\Documents\LAST STOP\last-stop` (Windows, Claude Code lancé depuis ce dossier) ; Valentin via GitHub Desktop, `E:\Jeux Roblox\`.
- **Team Create** reste la référence pour la carte et les scripts jusqu'au premier test réel ★. GitHub conserve la documentation, les plans et les assets. Le `.rbxl` reste hors de Git. Après ★, réévaluer Rojo selon son utilité pour l'équipe (Abderrahim, 15 décembre 2026).

### Règles Git
- **Commit et envoi seulement sur demande** d'un collaborateur.
- **Une branche par sujet**, fusion par pull request. Chaque chef peut fusionner dans `main`, y compris ses propres PR, sans l'accord de l'autre ; l'assistant fusionne sur demande explicite de son chef (Valentin l'y autorise depuis le 3 décembre).
- **Jamais** de `.rbxl` / `.rbxlx`, de jeton, mot de passe, clé ou fichier d'environnement dans le dépôt ou le chat.
- Messages de commit en français, courts. Un commit ne remplace jamais une sauvegarde `ServerStorage.Backups`.
- Ne pas supprimer de branche ni réécrire l'historique sans autorisation explicite.
- `CLAUDE.md` et `docs/conception.md` ne changent que sur demande explicite, idéalement depuis « Direction du projet ».

### Une seule version du monde
1. **La seule référence est la place en ligne** `LAST STOP` (`placeId 137362623389121`, `universeId 10775355685`), ouverte **en Team Create**. Jamais de `.rbxl` local comme base de travail.
2. **Au début de chaque session Studio** : `list_roblox_studios`, vérifier `persistedToCloud = true` et le `placeId`. Sinon, **ne rien modifier** et prévenir.
3. Ce qui n'existe qu'en local est rapatrié par le chef concerné (copier-coller entre deux Studio), puis vérifié.
4. **Annoncer avant de travailler** dans `docs/en-cours.md` (système, chef, conversation, date), puis passer la ligne à « terminé ». Si le système est pris par l'autre chef, **ne pas commencer**. Exception : les modifications de `docs/en-cours.md` peuvent être committées et poussées **directement sur `main`**.
5. En fin de phase : Ctrl+S, noté dans `docs/en-cours.md`.

### Collaboration
- **Un seul collaborateur (et son assistant) par système à la fois** dans Studio ; dire avant sur quoi on travaille.
- **Plusieurs conversations dans le même dossier** : ne pas changer de branche dans le dossier principal pendant qu'une autre conversation y travaille ; utiliser un worktree (`.claude/worktrees/`).
- Ce fichier et `docs/conception.md` sont la référence commune ; toute décision y est reportée (et datée dans `docs/historique-decisions.md`).

### Décisions en attente
1. Après le test ★, déterminer si Rojo apporterait un gain suffisant pour justifier une migration.
2. Suivre les questions ouvertes de `docs/conception.md` §11, notamment l'histoire, le nom du monstre et la transition entre serveurs. Valentin pilote la conception visuelle du monstre.
3. Place de la phase 9 bis « Hall et serveurs de partie » dans le plan V0.3.
4. Choisir les noms anglais des gares de Cindervale. La compagnie **GREYSPAN RAIL**, la taille normalisée des avatars et la mémorisation de l'intro sont validées (`docs/conception.md` §1 et §11).
