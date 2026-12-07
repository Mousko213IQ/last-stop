# LAST STOP — Historique des décisions

> Journal des décisions depuis le 2 décembre 2026, auparavant à la fin de `CLAUDE.md` §14 (déplacé le 6 décembre 2026). Les décisions de conception en vigueur sont dans `docs/conception.md` ; ce journal sert à retrouver **qui a décidé quoi et quand**. Les nouvelles décisions s'ajoutent **à la fin**.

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

Décisions prises le 5 décembre 2026 (Valentin, conversation « Systèmes de jeu », plan de la phase 4 de la V0.3 : le monstre ; reportées le 7 décembre par « Direction du projet », session d'Abderrahim) :
- **Validées explicitement (M1 à M4)** : frappe provisoire « sonné » en attendant la mort (M1, remplacée par la phase 5) ; **le monstre frappe à l'intérieur par la fenêtre où il regarde**, avec un délai d'esquive (M2) ; **course** par une 3ᵉ action `Sprint` de la RemoteEvent `PlayerAction`, vitesse fixée et bruit mesuré par le serveur (M3, modifie `CLAUDE.md` §4) ; **sous-titres directionnels** en phase 4 et **vrais sons dans une courte étape « Décor » avant le test réel ★** (M4).
- **Appliquées par défaut (M5 à M12)**, sans opposition d'un chef : pas d'arrachage des planches en V1 (M5) ; lampe allumée = fenêtre prioritaire (M6) ; coup de pouce léger du directeur (M7) ; réparations qui accélèrent le monstre (M8) ; pic forcé pendant le départ (M9) ; portes du pont inchangées (M10) ; abris du pont demandés au « Décor » (M11) ; yeux-phares sur la silhouette provisoire (M12).
- Phase 4 construite et **validée par Valentin le 6 décembre**. Détail : `docs/conception.md` §4, §5, §13 ; plan : `docs/superpowers/plans/2026-12-05-v03-phase4-monstre.md`.

Décisions prises le 6 décembre 2026 (Valentin, conversation « Systèmes de jeu », plan de la phase 5 de la V0.3 : la mort ; reportées le 7 décembre par « Direction du projet », session d'Abderrahim) :
- **R1 à R12 validées** (« Oui, tout valider ») : à terre immobile et couché (R1) ; relevé de 4 s, un sauveteur, silencieux, progression perdue si on lâche (R2) ; immunités 10 s et 3 s (R3) ; défibrillateur réutilisable, une réanimation par joueur, compteur de chutes inchangé (R4) ; corps qui reste, spectateur ◀ ▶ (R5) ; « solo » = seul joueur encore dans la partie (R6) ; défaite immédiate si tous sont à terre ou morts (R7) ; un joueur à terre dans le A compte pour la victoire, un mort non (R8) ; agressivité recalculée sur les vivants, morts exclus (R9) ; repères à l'écran (R10) ; bouton « Réinitialiser » désactivé (R11) ; tout le monde debout au retour (R12).
- **Validées à la recette** : défaite immédiate à la **2ᵉ chute en solo** ; défaite **même pendant le décompte de départ** si tous sont à terre.
- Phase 5 construite et **validée par Valentin le 6 décembre** ; planches agrandies à la taille de la vitre le même jour (demande de Valentin). Détail : `docs/conception.md` §6, §7, §8 ; plan : `docs/superpowers/plans/2026-12-06-v03-phase5-mort.md`.
- **Contradictions relevées au report** (non tranchées, `docs/conception.md` §5) : 8 ou 10 fenêtres par wagon ; « bras par la fenêtre » rangé en « Plus tard » alors que M2 le fait ; arrachage des planches annoncé pour la phase 4 ; lampe « qui bouge » ou simplement allumée. **Écart** : abris du pont (M11) absents de la version en ligne.

Décisions prises le 7 décembre 2026 (Valentin et Abderrahim, conversation « Direction du projet », session d'Abderrahim) : contradictions relevées au report des phases 4 et 5, tranchées.
- **10 fenêtres latérales par wagon** (20 en tout) : le texte « 8 fenêtres par wagon » de `docs/conception.md` §5 est corrigé.
- **M2 confirmé** : le bras du monstre passe par la fenêtre dès la V1 ; « bras passé par les fenêtres cassées » est retiré de « Plus tard » (§5).
- **M5** : **pas d'arrachage des planches en V1**, à revoir au test réel ★ ; §6 corrigé (il annonçait l'arrachage pour la phase 4).
- **M6 retenu** : une lampe **allumée** derrière une fenêtre attire le monstre, qu'elle bouge ou non (§5 et §6 corrigés).
- **M5 à M12 validées explicitement** (elles avaient été appliquées par défaut pendant la construction de la phase 4).
- **Avant le test réel ★** : abris sur le pont (M11) et sons du monstre (M4), conversation « Décor et ambiance » (inscrit dans `docs/en-cours.md`).
- Corrections de documentation autorisées : `CLAUDE.md` §3 (`roblox-dev` installé chez Abderrahim), §14 (clone d'Abderrahim sous Windows), en-tête (historique depuis le 2 décembre) ; en-têtes des plans des phases 1 et 3 (construites et validées).

## 8 décembre 2026 (Valentin, « Direction du projet »)

- **Portée du balayage** (bug 4 du tour de tests avant ★) : faisceau affiché et portée de repérage **allongés ensemble** à 130 studs, comme le prévoyait la conception (§5, règles de repérage). Règle : ce qu'on voit tue, ce qu'on ne voit pas ne tue pas. À construire dans « Systèmes de jeu » après les sons d'Abderrahim.
- Signature de la carte : **878 parts**, 22 lumières (quai fermé le 7 décembre, dessous des wagons fermé le 8).
