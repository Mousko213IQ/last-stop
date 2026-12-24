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

## 8 décembre 2026 (demandes de Valentin, validées par Abderrahim, « Direction du projet », session d'Abderrahim)

Propositions appuyées sur les jeux de référence (sources dans `docs/conception.md`), options présentées puis validées par Abderrahim (« Je valide tout »), après un ajustement : sièges en **2 + 2** (et non 2 + 1), et sièges qui ne doivent jamais bloquer les joueurs (l'atterrissage du monstre en arrache une partie).
- **Wagons élargis de 16 à 24 studs**, seulement **côté nature** ; **intérieur « grandes lignes »** : sièges 2 + 2 à dossiers hauts (4,2 studs au plus), tablettes, porte-bagages, **allée de 10 studs** conservée, rangées espacées de 4,5 studs, rien devant les portes. Au quai, sièges intacts ; **sur le pont, sièges arrachés par l'atterrissage** autour des postes, des casiers, de la batterie et devant au moins une fenêtre sur deux, plus 2 à 4 au hasard ; débris jamais bloquants. Sièges d'abord en blocs simples, modèles Blender en phase 9. **Remplace** « échelle conservée, on élargit l'allée au lieu du wagon » (5 décembre) et la piste d'habillage « train de nuit » ; exception à « préserver intégralement les wagons » (`CLAUDE.md` §4) : sauvegarde avant, nouvelle signature après.
- **Pont élargi de 30 à 40 studs** (8 studs de passage de chaque côté), copies des wagons recentrées, abris inchangés.
- **Cabine du conducteur** à l'avant du wagon A, d'après la photo (`assets/references/driver-cab-reference.webp`), avec un **gros levier** (environ 4 studs) ; le monstre ne regarde pas par le pare-brise.
- **Levier à reconstruire (option L2)** : toujours démonté, il **remplace la panne « Frein bloqué »** ; 2 pièces (solo, 2-3 joueurs) ou 3 (4-6), toutes dans le wagon B (poignée dans un casier à code, bielle sous un siège ou dans un porte-bagages, goupille) ; poser les pièces, réarmer (long, bruyant, 2 joueurs), tirer 3 s, puis 18 s. Pannes tirées : fusibles et batterie. Aucune action réseau nouvelle.
- **Objets plus lisibles** (tableau de `docs/conception.md` §12) et **casiers avec zoom de la caméra** (option K1, touches de 0,26 à 0,6 stud) ; contour sur l'objet le plus proche.
- **Pour plus tard** : jeu traduit dans la langue de chaque joueur (état vérifié dans Studio, page Localization du Creator Hub à contrôler par un chef) ; animation du joueur qui tire le levier ; liste « cohérence train » rangée dans `docs/conception.md` §12, classée avant ★ / cinématiques / son / habillage.
- **Ordre** : finir le protocole de test en cours, puis 1 et 2 (largeur, intérieur, pont), puis 3 et 4 (cabine, levier), puis 5 (objets, casiers). Une ligne par chantier dans `docs/en-cours.md`.
- Photos de référence rangées dans `assets/references/` (`coach-interior-reference.webp`, `driver-cab-reference.webp`).

## 8 décembre 2026 (Abderrahim, « Décor et ambiance », chantier 1-2a)

Plan `docs/superpowers/plans/2026-12-08-v03-1-2a-elargissement.md` validé par Abderrahim avec les recommandations (« Oui, recommandations »), puis construction validée (« Oui, Ctrl+S et PR », version 100) :
- **D1** : 3 rangées au centre de chaque wagon avec une **baie libre de 6,5 studs** devant la fenêtre du milieu ; **wagon B 14 paires (28 places), wagon A 10 paires (20 places)**, le bout avant du A restant libre pour la cabine.
- **D2** : passage entre les wagons recentré sur le nouvel axe ; **`Obturateur_Passage` déplacé avec le soufflet** (la consigne disait « inchangé », mais il n'est pas sur la face quai).
- **D3** : **heurtoirs** (`Map.Station.Limites`) décalés de 4 studs avec les rails.
- **D4** : siège arraché rangé dans **`ReplicatedStorage.Assets.environment.seat-torn`**.
- **D5** : sangles et manchons retirés avec les mains courantes.
- Exception à « préserver intégralement les wagons » appliquée : sauvegarde `Backups.V0_3_Elargissement_avant`, **nouvelle signature de la carte : 840 parts, 22 lumières** (train 480) ; pont 294 parts inchangé. Coordonnées pour « Systèmes de jeu » (1-2b) : `docs/superpowers/plans/2026-12-08-v03-1-2a-coordonnees.md`. **Signature à reporter dans `CLAUDE.md` §4 et `docs/reference-technique.md` §7 par « Direction du projet ».**

## 9 décembre 2026 (Abderrahim, « Direction du projet »)

- **Report des décisions de la cinématique d'intro** (validées par Abderrahim le 8 décembre dans « Cinématiques ») dans `docs/conception.md` §3 et §11 : coups sur le toit du wagon A vers le wagon B (question 6 résolue) ; téléportation dans le même serveur pour l'instant, noir du tunnel conçu comme point de coupure pour la phase 9 bis (question 1 en partie résolue) ; monstre qui court vers le wagon A ; version courte quand tous les joueurs du train l'ont vue ; côté serveur par « Systèmes de jeu », côté joueur par « Cinématiques » ; construction après le test réel ★.
- **Nouvelle décision en attente** (`CLAUDE.md` §14, `docs/conception.md` §11 question 9) : retenir « a vu l'intro » sur un serveur neuf (DataStore recommandé par Abderrahim, ou information du hall), avec la phase 9 bis.
- **Points à confirmer du 7 décembre** (`docs/conception.md` §7) **confirmés par Abderrahim** : en solo, 2 chutes seulement ; le recalcul de l'agressivité exclut les morts.
- Référence technique §7 mise à jour d'après Studio (scripts, tests, 16 sauvegardes).

## 14 décembre 2026 (Abderrahim, « Direction du projet »)

- **Chantier 1-2b validé** par Abderrahim après sa partie solo à vitesse réelle, avec les **corrections du 14 décembre** (zone « à bord », toit et auvent, monstre posé sur le toit, saut de 1,4 s, regard tourné vers le bruit, transition des poses, volumes des pas et du BOOM). Choix du chantier reportés dans `docs/conception.md` §4, §5 et §12 : au moins 3 fenêtres libres par côté, emprise de 1,5 stud autour des postes, places assises de l'intro, copies centrées sur z = 0, balayage à 130 studs et ses limites.
- **Sons du monstre (M4) validés** (écoute au casque pendant la même partie).
- **Sous-titres des bruits désactivés par défaut** (demande de Valentin, construite le 14 décembre, validée par Abderrahim) : ils deviennent une option d'accessibilité (`docs/conception.md` §5).
- **Reste avant le test ★** : protocole à 2 joueurs et sur mobile, en une fois après le chantier 5.
- **Chantier 4 (levier) lancé** dans « Systèmes de jeu ».
- **À décider par « Direction »** (demandes de Valentin après son test du 14 décembre) : passage ouvert entre les deux wagons, lumières tournantes d'alarme, minuteur et vies « à terre » refaits avec battement de cœur, casiers avec chiffres en grand (à concilier avec l'option K1, avant le chantier 5), animation du frein (déjà « plus tard », devient celle du levier).
- **Casiers : option K2 au lieu de K1** (demande de Valentin, choisie par Abderrahim) : clavier à l'écran façon DOORS au lieu du zoom de la caméra ; **nouvelle action `EnterCode` de `PlayerAction` validée par Abderrahim** (`CLAUDE.md` §4). Raisons : demande de Valentin après avoir joué, nettement meilleur sur mobile, le joueur reste exposé pendant qu'il tape. Détail `docs/conception.md` §6 ; à construire au chantier 5.
- **Bouts des wagons ouverts sur le pont, option P1** (demande de Valentin, choisie par Abderrahim) : l'arrière du A et l'avant du B sont ouverts sur le pont, les portes latérales restent ouvertes : deux routes entre les wagons. Détail `docs/conception.md` §4 ; chantier 6 de `docs/en-cours.md`.
- **Gyrophares d'alarme dans le wagon B, option G1** (demande de Valentin, choisie par Abderrahim) : 2 gyrophares rouges à la place des veilleuses, la lampe reste nécessaire pour les détails ; **G3** (gyrophares réactifs au monstre) noté pour plus tard. Détail `docs/conception.md` §5 et §6 ; chantier 6.
- **Repères « à terre » refaits, option H1** (demande de Valentin, choisie par Abderrahim) : vies en billets compostés, cœur qui bat et ralentit pendant les 30 s ; avant le test ★. Détail `docs/conception.md` §7 ; chantier 7.
- **Animation du levier** (demande de Valentin, choix d'Abderrahim) : **A1 maintenant** (mains du personnage sur la poignée pendant les 3 s, chantier 7, avant ★), **A3 plus tard** (vraie animation publiée par le propriétaire de la place). Avec cette décision, les 5 demandes de Valentin du 14 décembre sont tranchées (casiers K2, bouts ouverts P1, gyrophares G1, repères « à terre » H1, levier A1).

## 14 décembre 2026 (Abderrahim, « Systèmes de jeu », chantier 4)

- **Chantier 4 (levier du conducteur, option L2) validé** par Abderrahim après la recette solo de Valentin (A1 à A26 réussis, Ctrl+S version 131). Retours corrigés avant validation : objet porté visible en vue à la première personne (`Settings.HoldOffset`), pièces au bord des porte-bagages, bielle posée sur la tranche, pièces du levier en ambre lumineux (`Lever.PieceLook`, couleur des silhouettes). Restent hors chantier : protocoles 2 joueurs, 4 à 6 joueurs et mobile (après le chantier 5), mains sur le levier (chantier 7), wagons du pont 2,2 studs au-dessus des rails (proposé au chantier 6), durée de partie solo de 3 min (à revoir par « Direction »).

## 14 décembre 2026, soir (Abderrahim, « Direction du projet »)

- **Retours de Valentin après le chantier 4 rangés** : bug du regard de l'entité → chantier 5 ; wagons du pont 2,2 studs au-dessus des rails → chantier 6 ; lampe qui éclaire davantage le sol → chantier 5 (valeurs) ; alarme rouge → déjà décidée (G1, chantier 6) ; durée d'une partie → plus tard, sur une vraie partie.
- **Bielle : pas d'indice de place (option B2), avec un reflet à la lampe (option B4)** : les pièces du levier brillent dans le faisceau d'une lampe, ce qui oblige à l'allumer (et attire le monstre) ; chantier 5 ; repli sur la zone dans le carnet (B1) si elle reste introuvable au test ★ (`docs/conception.md` §6).
- **Barre d'objets (option I1)** : 2 cases en bas de l'écran (objet tenu, lampe), règle d'un seul objet inchangée ; chantier 7 (`docs/conception.md` §6).

## 15 décembre 2026 — Direction du projet

Décisions d'Abderrahim, avec les détails dans `docs/conception.md` §1, §3, §11 et §12 et `CLAUDE.md` §14.

- **Univers**. GREYSPAN RAIL est la compagnie ferroviaire et Cindervale la région. Les noms des gares seront en anglais et liés à l'univers du jeu. Les noms individuels restent à choisir.
- **Avatars**. Option B retenue, taille normalisée autour de 5 studs. La vérification en jeu reste à faire.
- **Introduction**. Option C retenue pour la phase 9 bis. DataStore mémorise le visionnage par joueur et TeleportData transmet le contexte du groupe. La version courte exige que tous les joueurs aient déjà vu l'introduction.
- **Scripts**. Studio en Team Create reste la référence jusqu'au premier test réel ★. L'équipe réévaluera ensuite l'intérêt de Rojo.
- **Répartition**. Valentin prend en charge l'apparence du monstre. La prochaine discussion avec Abderrahim portera sur la validation et les ajustements du plan 5A à 5F. Le chantier 5 reste en attente.
- **Monstre (15 décembre, Valentin)**. Le [concept 02](../assets/references/monster-02-concept.png) sert de référence pour les longs bras, les pattes arrière repliées, le cou arqué et les yeux-phares. Le nom reste ouvert. La [planche anatomique](../assets/references/monster-02-turnaround.png) est une étude sans échelle.
- **Anatomie du monstre (15 décembre, Valentin)**. Planche à quatre membres validée, avec deux bras et deux pattes arrière. Accord pour l’étude des dimensions. Les cotes proposées attendent une validation distincte.
- **Gabarit du monstre (15 décembre, Valentin)**. Cotes acceptées pour la première modélisation sous réserve du contrôle des calculs, effectué. Le repli du cou en saut et la représentation des frappes lointaines restent à étudier.
- **Modèle du monstre (15 décembre, Valentin)**. V2 retenue pour le squelette Blender. Le nom reste ouvert.

## 22 décembre 2026 (Abderrahim, « Direction du projet »)

- **Nettoyage des consignes de travail**. `CLAUDE.md` et `docs/prompts-conversations.md` ne prescrivent plus de modèle ni de niveau d'effort, ni d'inventaire de plugins. Remplace sur ce point la demande de Valentin du 3 décembre ; le conseil sur la bonne conversation reste.
- **Signature de la carte** : une seule référence, en haut de `docs/en-cours.md`.
- **Protocole de test V0.3** marqué périmé, contenu conservé.

## 22 décembre 2026 (Valentin, première personne et entités)

- **Première personne** retenue pendant la partie après un essai jetable en version 176. Bras et mains visibles. Caméra libre au quai et pour les spectateurs.
- **Veilleur** : complice de la Faucheuse, regard détecté par la caméra. Nouvelle action `Look` de `PlayerAction` validée.
- **Lest** : lutte reprise du prototype de navigateur. Nouvelle action `Struggle` de `PlayerAction` validée.
- **Mue** : attirée par la lampe allumée.
- **Livraison** : construction dans la place en ligne, tout éteint jusqu'au bilan de difficulté. Ordre : première personne, Veilleur, Lest, Mue.
- **Modèles** : envoi des trois entités sur Roblox autorisé, sans publication de la place.
- **Autonomie** : en cas d'imprévu, option la plus simple et réversible, notée puis validée par Valentin.

Détail : [fiches de jeu](fiches/README.md). La conception §5 (« inoffensives ou presque ») est à mettre à jour par « Direction du projet ».

## 22 décembre 2026 (Valentin, vrais modèles des entités)

- **Modèles fabriqués au lancement**. Le Veilleur, le Lest et la Mue sont fabriqués par le jeu, comme la peau de la Faucheuse, sans envoi d'asset. Remplace l'autorisation d'envoi du même jour. L'apparence validée dans Blender ne change pas, tout reste éteint.
- **Fabrication sur le serveur**, qui transmet le résultat aux joueurs, et non sur chaque écran : validée par Valentin. La Faucheuse occupe tout le budget disponible chez le joueur.
- **Apparence en jeu** validée par Valentin. Améliorations possibles plus tard.

Détail : [fabrication au lancement](../assets/entities/export-commun/README.md#fabrication-au-lancement) et [plan](superpowers/plans/2026-12-22-modeles-au-lancement.md).

## 22 décembre 2026 (Abderrahim, « Direction du projet », report)

- **Conception mise à jour** à la demande d'Abderrahim avec les décisions de Valentin du même jour : entités secondaires (§5), lampe et Mue (§6), activation en attente (§10), vue à la première personne (§13). `Look` et `Struggle` ajoutés aux actions autorisées de `CLAUDE.md` §4.
- **Restent ouverts** (§11) : les réglages de Valentin des 18 et 19 décembre, à garder ou non après les essais, et les maillages fabriqués par le code, à trancher avant l'ouverture au public.

## 24 décembre 2026 (Valentin, cinématique d'intro)

- **Construction de l'intro autorisée avant le test ★**, alors que le plan V0.3 la plaçait après.
- **Intro livrée éteinte** : tant que `MatchDefinitions.Phases.Intro.Enabled` vaut `false`, le jeu garde son fondu de 4 s.
- **Fin de l'intro sur la vue actuelle du joueur** : derrière lui, ou première personne si elle est allumée.
- **Arrêt après l'étape 2** (serveur et 9 plans en formes simples) pour juger le rythme. Décor, vrai modèle, sons et version courte définitive attendent son accord.

**Reste ouvert** : à la fin de l'intro le monstre court vers le wagon A (découpage du 8 décembre), mais la partie commence avec lui sur le toit du wagon B (`MonsterDefinitions.Start.Wagon`). Rien n'a été changé ; un chef doit choisir A ou B.

**Retours de Valentin après essai (même jour)** : « pas mal », avec quatre corrections demandées et faites (départ du train, fente sous le toit, impact du monstre, démarche). Valentin demande que cette session **ne fasse que l'intro** ; Abderrahim s'occupe de la suite.

**Deuxièmes retours de Valentin (même jour)** : lumières qui clignotent plus vite et une qui casse ; détachement du wagon A à revoir ; saut du monstre plus naturel (jambes pliées, impact au départ et à l'arrivée) ; **textes de bruits retirés de l'intro** (ils restent une option, éteinte par défaut). Il propose un **modèle de voix féminine** façon annonce de gare pour les stations : à recevoir, puis à choisir avec des droits d'utilisation clairs.

### Nouveau déroulé de l'intro (24 décembre 2026, Valentin)

Remplace sur ces points le découpage validé par Abderrahim le 8 décembre :
- **Coups sur le toit retirés** : rien ne tremble ni ne clignote avant le tunnel. Seule l'annonce grésille puis déraille.
- **Le train entre normalement et en entier dans le tunnel**, plan fixe extérieur plus long.
- **La Faucheuse attend au-dessus de la sortie** et saute sur le toit du wagon B, vue de côté.
- **Les joueurs sont éjectés de leurs sièges**, caméra face à eux ; lumières affolées au choc, puis noir et alarme.
- **L'attelage casse sans second saut** : elle reste sur le wagon B.
- Plan des pattes gardé, plus court. Le joueur se relève avant de reprendre la main.
- Durée : 58 s ; version courte de 20 s (tunnel, saut, choc, attelage, reprise).

### Sons et voix de l'intro (24 décembre 2026, Valentin)

- **Bruits et voix de l'annonce validés à l'oreille par Valentin** en Play solo, version 234.
- **Voix** : deux phrases en anglais générées par Valentin avec ElevenLabs, effet haut-parleur « léger ». La première s'arrête avant le nom de la gare, pas encore choisi.

## 24 décembre 2026 (Valentin, session « Intro »)

- **Le jeu se joue uniquement en première personne**, quai et écran de fin compris. Remplace « caméra libre sur le quai » (22 décembre). Allumé en version 239. `docs/conception.md` reste à mettre à jour par « Direction du projet ».
- **Cris choisis à l'oreille** : Faucheuse, métal qui se tord (« pas mal ») ; Veilleur, murmure de démon ; Lest, échelle qui grince sous l'eau ; Mue, ailes d'insectes. Posés en version 241.
- **Le Veilleur, le Lest et la Mue sont allumés** (version 242). Remplace « aucune entité hostile de plus avant le bilan de difficulté » (17 décembre) et « livrées éteintes » (22 décembre). `docs/conception.md` §5 reste à mettre à jour par « Direction du projet ».

## 24 décembre 2026 (Abderrahim, « Direction du projet », report)

- **Conception mise à jour** à la demande d'Abderrahim avec les décisions de Valentin du même jour : nouveau déroulé de l'intro (§3), entités allumées et cris (§5), état du projet (§10), première personne partout (§13).
- **Wagon où commence la Faucheuse** : le wagon B. Le nouveau déroulé la laisse sur le B, comme `MonsterDefinitions.Start.Wagon` ; la question ouverte par la session « Intro » n'a plus lieu d'être.
- **Restent ouverts** (§11) : la fente sous le plafond des wagons et les droits de la voix de l'annonce.

Retours d'essai du 24 décembre 2026 (Valentin, version 244) : la **Mue** doit immobiliser sa victime ; la **Faucheuse** doit attraper le joueur vu par une fenêtre ; le **Veilleur** ne doit pas disparaître sans que rien ne se passe. Réglages choisis par l'assistant, **à confirmer après un nouvel essai** : visée qui suit la cible jusqu'à 0,2 s de l'impact ; Mue à 16 studs, 2,5 s d'immobilité ; Veilleur en solo, 2 visites et 8 s de regard. `docs/conception.md` §5 est à mettre à jour par « Direction du projet ».

Retours d'essai du 24 décembre 2026 (Abderrahim, transmis par Valentin, version 247) : la **lampe se prend éteinte** (demande d'Abderrahim, sa charge partait sans qu'on le remarque). Corrigés comme des bugs : l'**abri** en caisses cache un joueur accroupi derrière ; la **zone vue pendant le balayage** est dessinée au sol ; les gouttes du Veilleur ne traversent plus le plafond. **Restent à décider** : un compte à rebours chiffré près des billets, contraire à la règle du 5 décembre (« pas de chiffres pendant la survie ») ; comment rendre la lampe utile dans le wagon B.

**Bielle : zone écrite dans le carnet, option B1** (24 décembre 2026, Valentin, version 249) : wagon, porte-bagages ou siège, et bout du wagon. Remplace « pas d'indice de place » (option B2, 14 décembre), après une partie où elle est restée introuvable. Un objet lâché face à un mur n'y disparaît plus (version 248). `docs/conception.md` §6 est à mettre à jour par « Direction du projet ».
