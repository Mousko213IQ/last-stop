# LAST STOP — Document de conception

> Mise à jour du 2 décembre 2026 (décisions sur le départ, la mort, l'équilibrage et la durée validées par Valentin et Abderrahim ; 3 décembre : pannes, wagon B, transport d'objets, lampes, monstre, mises à terre et accessibilité validés par Valentin ; cinématique d'intro, monde complet, mode solo, écart des wagons, direction artistique, règles des assets et expérience de jeu (§13) décidés par Valentin le 3 décembre ; 5 décembre : embarquement dans le wagon B, règles du départ, décompte du quai, hall de gare et serveurs de partie décidés par Valentin dans la conversation « Systèmes de jeu » ; 4 et 5 décembre, conversation « Direction du projet » : quai fermé par le décor, textes du jeu en anglais, allée des wagons élargie ; phase 1 de la V0.3 validée avec le réglage « seul sur le serveur = train solo », lampes dans le wagon A et veilleuses de secours dans le wagon B ; plan de la phase 3 : victoire d'équipe, réparations à deux sur les postes longs, fusibles, comptes à rebours, planches ; 7 décembre, conversation « Direction du projet » : report des décisions des phases 4 (monstre, M1 à M12) et 5 (mort, R1 à R12) validées par Valentin les 5 et 6 décembre, contradictions avec le texte existant signalées puis tranchées par Valentin et Abderrahim le 7 décembre, M5 à M12 validées explicitement ; 8 décembre, conversation « Direction du projet » : demandes de Valentin validées par Abderrahim : wagons élargis à 24 studs et intérieur « grandes lignes », pont à 40 studs, cabine du conducteur, levier à reconstruire, objets plus lisibles, cohérence « train » ; 22 décembre : première personne et trois entités secondaires, décidées par Valentin ; 24 décembre, Valentin : première personne partout, entités allumées, nouveau déroulé de l'intro). Décrit **le jeu** (ce qu'on construit et pourquoi).
> Les **règles de travail** de l'assistant sont dans [`CLAUDE.md`](../CLAUDE.md).
> Statut de chaque point : **Validé** (décidé par l'équipe), **Proposé** (à valider), **Plus tard** (hors première version).

---

## 1. Le concept en une phrase

Une équipe monte dans un train de nuit. Au milieu d'un pont, deux wagons se détachent et s'immobilisent. Une créature géante se pose dessus, trop grande pour entrer. Un autre train arrive sur la même voie : les joueurs ont une dizaine de minutes pour remettre leur wagon en marche et quitter le pont.

**Univers ferroviaire** (validé par Abderrahim le 15 décembre 2026). La compagnie **GREYSPAN RAIL** dessert la région de **Cindervale**. Les gares portent des noms anglais liés à l'univers du jeu. Les anciens noms français sont des repères de travail. Les autres noms de lieux, les horaires et le slogan restent à définir.

**Statut : Validé** (pont, deux wagons, monstre « gardien du wagon », victoire en 4 étapes).

### Ce qui nous distingue

Aucun jeu de train Roblox connu ne repose sur **une créature géante qui enjambe le wagon** (les concurrents sont *Hell Rails: The Scary Train* — passagers inquiétants —, *Dead Rails* — survie et action, zombies —, *The Horror Train*, *Train Eater*, *the endless subway*). Cette silhouette est notre identité : elle doit se reconnaître en une seconde sur une miniature ou un TikTok.

---

## 2. Déroulé d'une partie — Validé

**Durée visée : 12 à 15 minutes** (§8). **Environ 1 minute de cinématique avant de jouer la 1ʳᵉ fois**, raccourcie dès la 2ᵉ partie.

| Étape | Durée indicative | Contenu |
|---|---|---|
| 0. Hall de gare | ≤ 10 s de marche | Le joueur **apparaît dans le hall de gare**, relié au quai par un **couloir de 10 s de marche maximum** (6 à 8 s visés, soit ~100 à 130 studs). Voir « Hall et serveurs de partie » ci-dessous. |
| 1. Quai (salle d'attente) | variable | La station LAST STOP sert de **salle d'attente**. Le train attend à quai. **On ne monte que dans le wagon B** : ses portes côté quai sont ouvertes, celles du wagon A restent **fermées et verrouillées**. **Entrer dans le wagon B = « je suis prêt »** ; un **décompte affiché en haut de l'écran** indique les joueurs à bord et le temps avant le départ (ex. « 2/6 à bord · Départ dans 12 s »), lisible sur mobile. Un tableau dans le décor du quai pourra s'y ajouter plus tard. |
| 2. Départ | 5 à 20 s | Le train part **5 s après qu'il est plein** (6/6) **ou que tous les joueurs présents sont montés**. Sinon, un **compte à rebours anti-blocage de 20 s** (réglable) démarre **à partir de 2 joueurs à bord**, et s'annule si on repasse sous 2 (seuil de 2 plutôt que 3, pour ne pas bloquer les duos d'amis). Ceux qui ne sont pas montés, et ceux qui arrivent pendant une partie, **attendent sur le quai** le prochain train. **Solo** : un **train solo** séparé dans le hall (1 place, départ 5 s après être monté), comme les ascenseurs solo de DOORS. |
| 3. Cinématique d'intro | **< 60 s** (1ʳᵉ fois), ~20 s ensuite | **Non jouable** : voir §3. |
| 4. Survie et réparation | ~11 min (compte à rebours du train) | Le cœur du jeu (§4 à §6). |
| 5. Fin | ~30 s | Cinématique de victoire ou de collision, résultats, retour au quai (au hall dans la version cible, voir ci-dessous), un nouveau train arrive. |

> Écarté : le trajet tutoriel **jouable** de 20 à 30 s (idée d'Abderrahim). Tout ce qui se passe quand le train bouge est **dans la cinématique**, pour éviter les problèmes de joueurs sur un objet en mouvement (décision de Valentin, 3 décembre). Les éléments du tutoriel (annonce déformée ; coups sur le toit, retirés le 24 décembre, §3) sont repris dans la cinématique.
>
> Remplacé le 5 décembre : « monter dans *le* wagon », le compte à rebours qui démarrait dès le premier joueur monté et le départ « quand tous les joueurs du serveur sont à bord » (voir les étapes 1 et 2 ci-dessus).

### Hall et serveurs de partie (décidé le 5 décembre) — Validé, à construire avant le premier test public
**Cible** : un **grand hall + un serveur réservé par partie**, sur le modèle de DOORS (le lobby envoie chaque groupe d'ascenseur dans son propre serveur ; mécanisme décrit sur le [DevForum Roblox](https://devforum.roblox.com/t/how-do-i-lock-servers-like-rooms-does/3799264), source communautaire, pas une description officielle du jeu).
- **Deux lieux** : le **Hall** (apparition, couloir de 10 s maximum, quai, **train d'équipe** de 6 places et **train solo** d'une place ; ~20 à 30 joueurs) et la **Partie** (pont, wagons, monstre ; 6 joueurs maximum). Tailles de serveur à régler au moment de la construction.
- **Le noir du tunnel devient le moment du changement de serveur** : le groupe du train est envoyé dans un serveur réservé ([`TeleportService:ReserveServer`](https://create.roblox.com/docs/reference/engine/classes/TeleportService#ReserveServer), documentation Roblox) au lieu d'être téléporté sur le pont du même serveur (§3).
- **En fin de partie**, retour au hall ; le train du hall revient à quai pour le groupe suivant.
- **D'ici là** (première partie jouable, test entre amis) : un seul train par serveur, sans hall ; le joueur apparaît sur le quai ; un joueur arrivé pendant une partie attend le train suivant. Le solo passe par le réglage **« seul sur le serveur = train solo »** (`MatchDefinitions.Settings.SoloWhenAlone`, validé le 5 décembre) : un joueur seul sur le serveur peut partir seul.

### Limites du quai (décidé le 4 décembre) — Validé
Comme les halls de DOORS ou de Pressure, la zone d'attente est **petite et fermée par le décor**, pas par des murs invisibles. **Option A** : le quai seul, avec un mur ou une grille derrière, des barrières aux deux bouts, des heurtoirs sur la voie au-delà du train (côté voie, le train fait mur), un **sol limité qui se perd dans la brume** à la place de la `Baseplate` actuelle (2 048 × 2 048 studs, cause du bug), des murs invisibles en dernier recours et un **retour automatique sur le quai** pour qui tombe ou s'éloigne. Le hall et son couloir (ci-dessus) s'y raccorderont plus tard.
> Écartés : un hall de gare tout de suite (plus à construire et à fermer), la carte ouverte avec retour automatique seul (mur invisible déguisé, décor vide).
> À traiter plus tard : un joueur arrivé pendant une partie attend jusqu'à 15 min sur le quai (spectateur de la partie en cours ?).

---

## 3. La cinématique d'intro (idée de Valentin) — Validé

### Ce que voient les joueurs (non jouable)
1. **Les joueurs s'assoient** sur les ~~bancs~~ **sièges** du **wagon B** (de vrais sièges depuis l'intérieur « grandes lignes » du 8 décembre, §12), le seul où l'on monte (placés automatiquement ; décidé le 5 décembre, auparavant le wagon A).
2. **Les portes se ferment.**
3. **Le train part** : la gare s'éloigne derrière les fenêtres.
4. **Trajet calme** : les joueurs discutent, avec de petites animations des avatars (tête qui tourne, gestes) ; le **chat reste ouvert**, et les messages s'affichent en bulles au-dessus des avatars assis. L'**annonce** grésille puis déraille. Rien d'autre ne prévient du danger.
5. **Le train entre en entier dans le tunnel**, percé dans une colline rocheuse et vu de l'extérieur, puis c'est le noir.
6. **À la sortie, la Faucheuse guette** sur un rebord au-dessus de la voûte : ses yeux s'allument, elle **saute sur le toit du wagon B** (BOUM).
7. **Les joueurs sont éjectés de leurs sièges** ; les lumières s'affolent, puis noir et alarme. De **grandes pattes noires** passent devant les fenêtres.
8. **L'attelage casse** : le wagon B freine, le wagon A s'éloigne et s'arrête à **100 studs**. La Faucheuse **reste sur le wagon B**, où commence la partie.
9. **Passage au jeu** : le joueur se relève et reprend la main dans sa vue à la **première personne** (§13).

> **Déroulé décidé par Valentin le 24 décembre.** Il remplace, dans le découpage validé par Abderrahim le 8 décembre, les **coups sur le toit** du wagon A vers le wagon B et la **course finale du monstre vers le wagon A**.
>
> **État (version 242)** : construite avec décor, bruits et voix, mais **éteinte** ; le jeu garde un fondu d'environ 4 s. Restent la version courte définitive, un essai à plusieurs et un essai sur téléphone. Détail : [plan de la phase 6](superpowers/plans/2026-12-08-v03-phase6-intro.md).

Règles : **moins de 60 s** la 1ʳᵉ fois (**58 s** depuis le 24 décembre ; 59 s dans le découpage du 8 décembre) ; **version raccourcie (~20 s)** ~~dès la 2ᵉ partie sur le même serveur~~ **quand tous les joueurs du train l'ont déjà vue** (précisé le 8 décembre : s'il y a un nouveau, la version longue se joue pour tous ; option : « Skip » seulement si tous votent ; la mémorisation entre sessions est définie au §11, point 9) ; aucun flash agressif ; secousses légères et désactivables (`CLAUDE.md` §5) ; les textes des bruits et de l'annonce suivent l'option de sous-titres, éteinte par défaut (Valentin, 24 décembre).

### Ce qui se passe dans le moteur (`CLAUDE.md` §8)
- **Le monde est construit en entier** : la gare LAST STOP, l'entrée du tunnel et le pont sont **trois vrais endroits** de la carte.
- **Pendant le trajet**, le train reste immobile au quai ; les joueurs sont assis et ne contrôlent rien. Le décor qui défile (copie visuelle du quai qui s'éloigne, arbres, poteaux, brume, puis l'entrée du tunnel) est **joué côté joueur**, comme un décor de cinéma derrière une voiture immobile.
- **Dans le noir du tunnel**, le serveur **téléporte d'un coup le train et tous les joueurs sur le pont**, et pose les wagons A et B à 100 studs l'un de l'autre. Le pont est **chargé chez les joueurs avant** la téléportation (moins d'une demi-seconde pour un modèle de cette taille, d'après les mesures de la Phase 0). **Version cible** (§2, « Hall et serveurs de partie ») : ce moment devient le **passage du serveur du hall au serveur de la partie**. Décidé le 8 décembre (Abderrahim, « Cinématiques ») : on garde pour l'instant la **téléportation dans le même serveur**, mais le noir du tunnel est conçu comme **le point de coupure** ; en phase 9 bis, les plans 1 à 5 se joueront sur le serveur du hall, le noir deviendra un écran de chargement « tunnel » (`TeleportAsync`, `customLoadingScreen`), les plans 6 à 9 sur le serveur de partie, avec gestion de l'échec ([doc Roblox](https://create.roblox.com/docs/projects/teleport)) ; durée réelle du changement de serveur à mesurer.
- **Répartition** (8 décembre) : le côté serveur de l'intro est écrit par « Systèmes de jeu » (un seul auteur sur `MatchService` / `MatchDefinitions`), le côté joueur par « Cinématiques ». Le compte à rebours de 11 min démarre à la fin de l'intro. ~~Construction après le test réel ★.~~ **Construite le 24 décembre**, avant ★, sur accord de Valentin.
- **Avantages** : un monde qu'on comprend d'un coup d'œil dans Studio, plus simple à déboguer, et de nouveaux lieux faciles à ajouter (tranchée, BRUME-SUR-RAIL, extérieur) : il suffit de téléporter le train ailleurs.
- À valider par une proposition technique et un test à plusieurs joueurs (conversation « Systèmes de jeu » et « Cinématiques »).

---

## 4. Le terrain : le pont — Validé

- Les deux wagons sont immobilisés **au milieu d'un viaduc**, au-dessus d'un ravin plongé dans la brume.
- **Wagon A, à l'avant** : poste de commande — frein, électricité, radio, indices ; depuis le 8 décembre, une **cabine du conducteur** à l'avant, avec le **levier du départ** (§6 et §12). **Fermé jusqu'au pont** : ses portes restent verrouillées au quai, il ne s'ouvre que sur le pont (pour redémarrer le train).
- **Wagon B, à l'arrière**, **du côté où arrive le train** : **celui où les joueurs démarrent** (on y monte au quai, la partie commence dedans ; décidé le 5 décembre, auparavant le wagon A). Contient ce qu'il faut pour s'en sortir (§6).
- **Effet sur le principe « aller chercher les pièces, c'est marcher vers le danger »** : il ne vaut plus pour la **première traversée**, qui va du B (sombre, côté du train qui arrive) vers le A (indices, lumière, lampes). Il reste vrai pour **tous les retours vers le B** (chercher les pièces après avoir lu les indices). Conséquence : l'équipe découvre le wagon B **avant de savoir ce qu'elle y cherche** ; à exploiter (repérer les casiers et la batterie dès le début). Décidé le 5 décembre : les lampes restent dans le wagon A ; la première traversée se fait sans lampe, dans la pénombre des veilleuses de secours (§6, Lampes).
- **Portes sur le pont** (décidé le 5 décembre, première version) : **ouvertes et fixes** pendant la survie, des deux côtés des deux wagons. Face au monstre (phase 4, M10, validé le 7 décembre) : **inchangées**, il ne regarde que par les **10 fenêtres latérales** de chaque wagon ; un joueur dans l'encadrement d'une porte compte comme **dehors** (visible au balayage).
- **Bouts des wagons ouverts sur le pont** (décidé le 14 décembre, demande de Valentin, option P1 choisie par Abderrahim) : sur les copies du pont, **l'arrière du wagon A et l'avant du wagon B**, qui étaient attelés et se font face, sont **arrachés et ouverts** (soufflet déchiré). Avec les portes latérales, toujours ouvertes, il y a **deux routes** entre les wagons : l'allée en ligne droite ou le côté. Comme l'entrée principale et les sorties de secours de Lethal Company ([wiki](https://lethal-company.fandom.com/wiki/Fire_Exit)) : un choix de route selon l'endroit où regarde le monstre, et pas d'embouteillage. **Inchangés** : les 100 studs de voie à découvert (au moins 5 s de course), le regard du monstre (seulement par les fenêtres latérales), les bouts fermés au quai et le mur invisible de Valentin. **Une marche ou des débris en rampe** pour remonter dans le wagon (plancher à 3,5 studs du rail, pénible sur mobile). Option écartée : bouts ouverts et portes latérales fermées (une seule route, on perd le choix). À construire après le chantier 5 (`docs/en-cours.md`, chantier 6).
- **La seule zone extérieure** : les 100 studs de voie entre les deux wagons. Répartition visée : ~80 % du temps à l'intérieur, ~20 % en traversées.
- **Écart entre les wagons : 100 studs** (réglable ; décidé par Valentin : au moins 5 s de course pour mettre la pression). Un wagon mesure 64 studs : le wagon B est à un peu plus d'une longueur de wagon, **visible depuis le wagon A** (le huis clos est préservé).
- **Pont élargi** (décidé le 8 décembre, avec l'élargissement des wagons à 24 studs, §12) : **tablier de 30 à 40 studs**, pour garder **8 studs de passage** de chaque côté des wagons ; les **copies des wagons sont recentrées** sur le pont. Mesuré le 8 décembre : tablier de 30 studs, rails à ±3,6, garde-corps à ±14,5, murs invisibles à ±15,5, débris jusqu'à ±11, abris à ±5,7. Le pont garde ses 294 parts (dalles, poutres porteuses, garde-corps, débris, murs invisibles et traverses de piles agrandis ou déplacés) ; **les abris ne bougent pas**. Copies des wagons centrées sur **z = 0** (`RepairDefinitions.BridgeAxisZ`, chantier 1-2b) : 8 studs de passage de chaque côté jusqu'au garde-corps.

| Situation | Vitesse | Traversée |
|---|---|---|
| En courant (construit en phase 4, M3 : **Maj gauche** sur PC, bouton **« Run »** sur mobile ; refusé avec la batterie ; bruyant) | 20 studs/s | **5 s** |
| En marchant (vitesse par défaut Roblox) | 16 studs/s | ~6 s |
| En portant la batterie | ~10 studs/s | **~10 s** |

  À cela s'ajoute l'attente entre deux balayages du monstre. Conséquences : un pont assez long, et un monstre capable de frapper sur toute la voie (bras très longs, ou position à cheval au milieu) : à régler à la construction. Construit en phase 4 : frappe portée à **130 studs** depuis le corps (toute la voie).
- **Abris sur le pont** (phase 4, M11, validé le 7 décembre) : les débris actuels entre les wagons font 1 à 2 studs de haut, un avatar ~5. Décision : **demander au « Décor » 4 à 6 abris de 5 à 6 studs** (caisses empilées, bloc de béton, morceau de pilier) ; les **pattes du monstre sont visuelles** en V1 et **ne protègent pas**.
  > ✅ **Abris construits le 7 décembre** (6 abris dans `Workspace.Pont.Abris`, validés par Abderrahim ; détail dans `docs/en-cours.md`).
- **Aucune chute possible dans le ravin** : garde-corps, **pattes du monstre posées sur les côtés** et **débris** ferment les bords. Le danger d'une traversée vient uniquement du regard du monstre.
- Aux extrémités, la voie se perd dans une brume épaisse : **filet de sécurité annoncé** (« ne quittez pas la zone éclairée »).
- **Murs invisibles uniquement** comme dernier filet technique aux bords de la carte (anti-exploit), jamais comme limite principale.
- **Plus tard** : variante « tranchée » (voie au fond d'un passage creusé entre deux parois de roche, monstre qui longe la paroi) comme événement d'une partie suivante.

> Écartés : le tunnel comme terrain de jeu (le monstre géant ne peut pas s'y percher ; il sert seulement de transition, §3), les murs invisibles comme limite principale, la mort automatique comme seule limite, les passages abîmés et la chute dans le ravin.

---

## 5. Le monstre : « le gardien du wagon » — Validé

Silhouette : immense, noire, longs membres, tête ronde aux yeux blancs. **Trop grand pour entrer dans un wagon.** Il ne lâche jamais les wagons : c'est son territoire.

**Références visuelles** : `assets/references/monster-guardian-sketch-valentin.png` (croquis d'origine) et `assets/references/monster-guardian-gemini-v1.png` (première représentation, à améliorer). **Attention** : sur l'image v1, le visage (rond, noir, yeux blancs lumineux, grand sourire) rappelle beaucoup **Rush de DOORS**. À différencier pour ne pas passer pour une copie. Piste proposée : **des yeux comme des phares de train** (ronds, éblouissants, avec un faisceau), ce qui relie son visage à sa mécanique de regard et au thème ferroviaire ; bouche différente (pas de sourire, ou grille de métal tordue).

### Ce qu'on reprend des jeux de référence
- **DOORS** : chaque monstre a **un signal reconnaissable et une parade précise** (sortir de sa cachette quand les cris de Rush s'arrêtent, détourner le regard d'Eyes) ; le jeu envoie parfois **de faux signaux** (lumières qui clignotent sans Rush) ; Figure, aveugle, repère les joueurs au bruit.
- **Lethal Company** : **un sens de détection par monstre** (vue, bruit, mouvement hors du champ de vision) ; le **son**, et même son absence, sert d'alerte.
- **Alien: Isolation** : deux systèmes, un **« directeur »** qui sait où sont les joueurs et rythme la pression (**jauge de menace**), et le monstre qui doit **trouver les joueurs avec ses propres sens, sans jamais tricher**.

### Principes
1. **Deux sens seulement** : la **vue** (le faisceau de son œil, visible de tous) et l'**ouïe** (le bruit l'attire vers un wagon ou un côté).
2. **Un signal et une parade pour chaque comportement**, sans exception. Jamais de mise à terre sans signal annonciateur.
3. **Un « directeur » côté serveur** alterne calme, tension et pics, et accélère à l'approche du train. Le monstre ne sait que ce que ses sens détectent.
4. **De faux signaux** de temps en temps (des pas sur le toit, puis rien).

### Comportements de la première version
| Comportement | Signal | Parade |
|---|---|---|
| **Saute d'un toit à l'autre** (un seul wagon surveillé à la fois) | BOUM, puis des pas qui se déplacent | L'écouter pour savoir quel wagon il surveille |
| **Regarde par une fenêtre** | Le faisceau balaie l'intérieur quelques secondes avant de se fixer | **Ne plus bouger dans le faisceau** (« 1, 2, 3, soleil ») **ou condamner la fenêtre** avec une planche ou une plaque (son regard est bloqué, il passe à une autre fenêtre) |
| **Balaie le pont du regard** | Le faisceau tourne comme un phare, avec un grondement | Traverser entre deux balayages, s'abriter derrière les piliers, les débris ou ses pattes |
| **Réagit au bruit** (réparation, objet qui tombe, course) | Il se tourne vers la source | Se couvrir pendant les réparations, marcher plutôt que courir |
| **Frappe** (joueur repéré) | Grognement, puis le bras arrive | Être hors de portée ; le coup **met à terre** (§7) |

- **Il reste sur les toits** dans la première version et frappe avec ses longs bras, qui doivent atteindre toute la voie entre les deux wagons (100 studs ; §4).
- **Planches limitées** : **4 planches pour 10 fenêtres latérales par wagon** (20 en tout ; réglable ; nombre de fenêtres corrigé le 7 décembre, auparavant « 8 », et nombre de planches fixé à 4 le 5 décembre, §6). Les joueurs choisissent quelles fenêtres protéger.
- Une **lampe allumée** derrière une fenêtre attire son regard, qu'elle bouge ou non (M6, retenu le 7 décembre ; §6).

### Première version construite (phase 4 de la V0.3) — Validé
Plan : `docs/superpowers/plans/2026-12-05-v03-phase4-monstre.md`. **M1 à M4 validées par Valentin le 5 décembre** ; **M5 à M12 validées explicitement par Valentin et Abderrahim le 7 décembre** (appliquées par défaut pendant la construction). Phase construite et **validée par Valentin le 6 décembre**.

**Architecture** (comme *Alien: Isolation*) : un **directeur** serveur (jauge de menace, cycle **montée → pic → répit** comme *Left 4 Dead*, agressivité selon le palier et le temps restant) qui **choisit l'action suivante, jamais une cible** ; le **monstre** ne repère un joueur que par ses **deux sens** (faisceau + ligne de vue, bruit). Le répit (25 s) est garanti : ni regard, ni balayage, ni frappe, seulement des pas et des faux signaux.

| # | Décision | Statut |
|---|---|---|
| M1 | Frappe sans mort : « sonné » provisoire 3 s, objet lâché, 8 s d'immunité. **Remplacé par la phase 5** (« à terre », §7) | Validé (5 déc.), remplacé |
| M2 | **Le monstre frappe à l'intérieur, par la fenêtre où il regarde** : joueur repéré en bougeant dans le faisceau → grognement, faisceau rouge, **délai d'esquive** (2,2 s / 1,8 s / 1,4 s selon le palier) → le bras passe par la vitre (sans la casser en V1) et frappe si le joueur est **encore dans le faisceau et en ligne de vue**. Parades : sortir du cône, se coller à la paroi entre deux fenêtres, avoir condamné la fenêtre | Validé (5 déc.) |
| M3 | **Course** : 3ᵉ action `Sprint` de `PlayerAction` (`CLAUDE.md` §4). Le serveur fixe la vitesse (refusée avec la batterie, en survie seulement, fréquence limitée) et **mesure** la vitesse réelle : au-delà de **18 studs/s**, bruit de rayon **25 studs**, triche ou non | Validé (5 déc.) |
| M4 | **Signaux** : sous-titres directionnels + faisceau + légère secousse de caméra ; chaque signal émet un événement prêt pour l'audio (`MonsterJumpLand`, `MonsterSteps`, `MonsterSweepStart`, `MonsterGrowl`…). **Vrais sons dans une courte étape « Décor » avant le test réel ★** (bibliothèque Roblox, chargement vérifié) | Validé (5 déc.) ; **étape sons pas encore faite** |
| M5 | **Pas d'arrachage des planches en V1** (avec 4 planches pour 20 fenêtres, condamner ne bloque jamais le monstre) ; à revoir au test ★ | Validé (7 déc.) |
| M6 | **Une lampe allumée attire** : derrière une fenêtre du wagon surveillé, elle rend cette fenêtre **prioritaire** pour le prochain regard ; le repérage reste « bouger dans le faisceau » | Validé (7 déc.) |
| M7 | Coup de pouce **léger** du directeur : lors d'un saut, 60 % de chances de choisir le wagon le plus peuplé ; toujours annoncé par le BOUM | Validé (7 déc.) |
| M8 | **Chaque panne réparée raccourcit ses pauses de 8 %** (*Pressure*) | Validé (7 déc.) |
| M9 | **Pic forcé pendant les 18 s du départ** : balayages du pont rapprochés | Validé (7 déc.) |
| M10 | Portes ouvertes du pont inchangées face au monstre (§4) | Validé (7 déc.) |
| M11 | Abris de 5 à 6 studs demandés au « Décor » ; pattes visuelles qui ne protègent pas (§4) | Validé (7 déc.) ; **abris absents** (§4) |
| M12 | Visage de la silhouette provisoire : **yeux-phares** (deux disques blancs d'où part le faisceau) | Validé (7 déc.), **provisoire** (le modèle final reste à faire, phase 9) |

**Règles de repérage** (valeurs dans `MonsterDefinitions`, réglables sans décision) : regard par une fenêtre = balayage puis fixation ; **grâce de 0,35 s**, puis repéré si le personnage s'est déplacé de plus de **1,5 stud en 0,6 s** (seul le déplacement compte, **pas la caméra** : jouable sur mobile et tolérant à la latence) ; cône de 14°, portée 45 studs. Balayage du pont : cône de 10°, portée 130 studs, repéré si **visible** hors d'un wagon, même immobile. **Ce qu'on voit tue, ce qu'on ne voit pas ne tue pas** (décidé par Valentin le 8 décembre) : le faisceau affiché et la portée de repérage ont **la même longueur**, 130 studs, toute la longueur du pont ; la phase 4 avait réduit la portée à 52 studs pour coller au faisceau affiché, ce qui laissait sans danger la moitié du pont éloignée du monstre. Construit au chantier 1-2b (validé le 14 décembre) en visant plus loin : `SweepRange` 130, `BeamLength` 130, `SweepAimDist` 115. **Limites connues** : à moins de ~45 studs du monstre, le faisceau passe au-dessus des têtes alors que le joueur reste repéré ; la lumière (`SpotLight`) est plafonnée à 60 studs par Roblox, au-delà seul le faisceau est visible. Regard par une fenêtre : il vise l'axe du wagon (`PeekDepth` 10). Valeurs réglables dans `MonsterDefinitions`. Le bruit **tourne le monstre vers un wagon ou un côté**, il ne désigne pas un joueur. **Première traversée calme** (§6) : aucune action dangereuse tant qu'aucun joueur n'est entré dans le wagon A + 8 s (45 s au plus). Faux signaux : 15 % des actions en montée, 35 % en répit.

> **Contradictions relevées le 7 décembre, tranchées le même jour** (Valentin et Abderrahim) : (1) **10 fenêtres latérales par wagon** (texte corrigé) ; (2) M2 validé : le bras passe par la fenêtre dès la V1, retiré de « Plus tard » ; (3) M5 : **pas d'arrachage des planches en V1**, à revoir au test ★ (§6 corrigé) ; (4) M6 retenu : une lampe **allumée** attire le monstre, qu'elle bouge ou non (§6 corrigé) ; (5) M5 à M12 validées explicitement.

### Montée en puissance pendant une partie
| Moment | Comportement |
|---|---|
| Cinématique d'intro | Guette à la sortie du tunnel, puis saute sur le toit du wagon B (§3) |
| Début | Prend possession du train (cinématique), puis observe surtout |
| Milieu | Regarde plus souvent par les fenêtres, balayages plus fréquents |
| Fin du compte à rebours | Balayages plus rapides, frappe plus vite |
| Séquence finale | S'accroche au wagon qui part, dernière attaque (cinématique de fin) |

Construit en phase 4 (valeurs de `MonsterDefinitions`) : pauses entre deux actions **14-20 s / 9-14 s / 6-10 s** selon le palier (1 / 2-3 / 4-6 joueurs) ; pauses ×0,85 après la moitié du compte à rebours, ×0,7 et délai d'esquive −0,2 s dans les **2 dernières minutes** ; chaque panne réparée raccourcit les pauses de 8 % (M8) ; pic forcé pendant les 18 s du départ (M9). Palier recalculé au prochain choix d'action (§8, étendu aux morts par R9, §7).

### Accessibilité
- **Sous-titres qui indiquent la direction** de chaque son du monstre (ex. « ⟵ pas sur le toit », « BOUM ⟶ »). **Construits en phase 4** (M4), en attendant les vrais sons. **Désactivés par défaut depuis le 14 décembre** (demande de Valentin, validée par Abderrahim) : les vrais sons sont là, les sous-titres deviennent une option d'accessibilité (attribut `SoundCaptions`, pour le futur menu de réglages).
- **Vibration sur mobile** pour les chocs et les secousses.

### Entités secondaires (décidé le 22 décembre, Valentin) — Validé, allumées le 24 décembre
Remplace les « petites entités de pression, inoffensives ou presque » (idée des rats). Trois créatures **gênent, retiennent ou exposent** les joueurs ; **aucune ne met à terre directement**. La Faucheuse (le monstre principal) reste la menace centrale.

| Entité | Où | Ce qu'elle fait | Signal | Parade |
|---|---|---|---|---|
| **Le Veilleur**, complice de la Faucheuse | Un wagon à la fois, jamais le pont | Avance quand personne ne le regarde ; tient un joueur 3 s, puis le bruit attire la Faucheuse vers ce wagon | Gouttes, puis murmure et silhouette au bout du wagon | Un seul joueur qui le regarde le fige ; quitter le wagon ; la cabine du A est un abri |
| **Le Lest** | Garde-corps du pont, entre les wagons | Attrape la cheville et retient le joueur, exposé au balayage suivant s'il ne se libère pas | Grincement sous l'eau, crochet qui racle, puis masse sombre | Rester à plus de 4 studs du garde-corps ; sinon lutte (2 appuis réussis) ou aide d'un coéquipier |
| **La Mue** | Porte-bagages des wagons | Réveillée par une lampe : ailes devant la vue 2,5 s et 20 s de lampe en moins | Antennes qui tremblent et bruit d'ailes d'insectes, 1,5 s | Éteindre ou détourner sa lampe |

| Joueurs | Visites du Veilleur | Saisies du Lest | Cocons de la Mue |
|---|---|---|---|
| 1 | 1 | 1 | 1 |
| 2-3 | 2 | 2 | 2 |
| 4-6 | 3 | 3 | 3 |

**Règles communes**
- **Une seule active à la fois**, jamais pendant la première traversée, les 2 dernières minutes, les 18 s du départ ou la fin de partie.
- **La Faucheuse est prioritaire** : aucune entité n'impose une parade contraire à la sienne au même moment.
- **Le regard compte pour le Veilleur seulement** : la caméra du joueur le signale, le serveur contrôle le wagon, la distance et les obstacles. Pour la Faucheuse, rien ne change : la caméra ne compte pas.
- **Allumées dans le jeu par Valentin le 24 décembre** (version 242), avant le bilan de difficulté : remplace la règle « aucune entité hostile de plus avant ce bilan » (17 décembre). La difficulté reste à juger en jouant, seul puis à deux. Chacune garde son interrupteur.
- **Un cri par créature**, choisi à l'oreille par Valentin : métal qui se tord (Faucheuse), murmure (Veilleur), échelle qui grince sous l'eau (Lest), ailes d'insectes (Mue). Volume en jeu à juger.
- Valeurs de départ, **à régler en jouant**. Détail, choix de construction à valider et limites : [fiches de jeu](fiches/README.md).

### Plus tard
- **Gyrophares réactifs** (option G3, idée du 14 décembre, à essayer après le test ★) : les gyrophares du wagon B accélèrent quand le monstre s'énerve et ralentissent au répit ; un signal de plus à lire, avec les faux signaux.
Secousses du wagon, fenêtres qui cèdent, planches arrachées (M5 : à revoir au test ★), **descente sur le pont pour poursuivre un joueur** (le wagon qu'il quitte est alors sans surveillance).

---

## 6. Objectif, victoire et défaite — Validé

### Victoire principale : faire repartir le wagon A et quitter le pont avant le train
1. **Comprendre la panne** : tableau de bord, carnet du conducteur et voyants du wagon A indiquent ce qui manque (ex. fusible, batterie de secours, manivelle du frein). **Tiré au hasard à chaque partie** parmi une liste de pannes.
2. **Récupérer les pièces dans le wagon B** : cachées, ou dans des **casiers à code** dont le code est donné par les indices du wagon A (l'équipe doit communiquer).
3. **Réparer dans le wagon A** : chaque réparation fait du bruit et attire le monstre ; les autres couvrent (fenêtres, lumière).
4. **Séquence finale** : desserrer le frein (depuis le 8 décembre : tirer le levier reconstruit de la cabine) → le wagon repart, le monstre s'accroche, le wagon quitte le pont → **victoire**.

**Victoire d'équipe** (décidé le 5 décembre, Valentin, « c'est un jeu d'équipe ») : si **au moins un joueur est dans le wagon A** à la fin du compte à rebours du départ, **toute l'équipe gagne**, y compris les joueurs restés sur le pont. Sinon, c'est la collision. Le serveur note pour chaque joueur s'il était **à bord** ou **sur le pont** : cela sert aux **badges** (ex. « tout le monde à bord », un succès réservé à ceux qui étaient à bord).
**Qui compte comme « dans le wagon A »** (phase 5, R8, validé le 6 décembre) : un joueur **à terre** dans le A compte (le wagon part avec lui) ; un joueur **mort** ne compte pas. Une issue par joueur `Dead` s'ajoute à « à bord » et « sur le pont » (badges).

### Les pannes (Validé)
Chaque panne suit le même chemin : **un indice dans le wagon A → un objet dans le wagon B → une réparation dans le wagon A**. Au moins une traversée par panne.

| Panne | Indice (wagon A) | À trouver (wagon B) | Réparation (wagon A) | Ce qui la rend intéressante |
|---|---|---|---|---|
| **1. Fusibles grillés** | Le tableau électrique montre les emplacements morts et leur couleur | Les fusibles de la bonne couleur, dans une boîte qui contient aussi des fusibles inutiles | Insérer chaque fusible (maintien court) ; la lumière revient dans le wagon A (en attendant, le A est en **éclairage de secours**, faible et rouge-orangé, toujours plus clair que le B) | Il faut **bien lire l'indice** : un mauvais fusible ne marche pas, il faut retraverser |
| **2. Batterie de secours vide** | Voyant « batterie » sur le tableau de bord | La batterie, posée au sol | La brancher puis tourner la dynamo (maintien long, bruyant) | La batterie est **lourde** : porteur lent, mains prises, lampe inutilisable. Les autres **l'escortent** |
| ~~**3. Frein bloqué**~~ | ~~Le carnet du conducteur donne le code d'un casier~~ | ~~La manivelle du frein, dans un casier à code~~ | ~~Tourner la manivelle~~ | **Remplacée le 8 décembre** par le **levier du conducteur à reconstruire**, présent à chaque partie (ci-dessous) : la manivelle devient l'une de ses pièces, le casier à code et le maintien long et bruyant sont conservés |

### Levier du conducteur à reconstruire (décidé le 8 décembre, demande de Valentin, validé par Abderrahim) — à construire avant le test ★
- **Le départ se fait avec un gros levier** dans la **cabine du conducteur** à l'avant du wagon A (§12, « Train grandes lignes »). Il remplace le « frein » final actuel (une tige d'environ 3 studs) : **environ 4 studs de haut, poignée d'environ 1,2 stud**, visible depuis l'allée. Repère : le levier unique du vaisseau de Lethal Company, tiré pour atterrir et repartir ([wiki](https://lethal.miraheze.org/wiki/Ship/en)).
- **Il est toujours démonté** au début de la partie : il faut **retrouver ses pièces et le reconstruire avant de pouvoir le tirer**. Un objectif fixe, visible dès la première traversée, puis un dernier geste tendu : comme les sorties de Dead by Daylight, à ouvrir après les générateurs (20 s de maintien, [wiki](https://deadbydaylight.fandom.com/wiki/Exit_Gates), [Steam](https://steamcommunity.com/app/381210/discussions/0/1734336452586318290/)), et les pièces cachées à réunir pour s'échapper dans Piggy ([wiki, chapitre Station](https://piggy.fandom.com/wiki/Station_-_Chapter_2)).
- **Il remplace la panne « Frein bloqué »** (option L2) : la charge de travail reste celle d'avant (1, 2 puis 3 tâches selon le nombre de joueurs). Options écartées : une 4ᵉ panne tirée au hasard (le levier ne serait pas toujours cassé) ; le levier en plus des 3 pannes (trop long pour un train à 11 min).
- **Pièces**, toutes dans le **wagon B** (la règle « indice dans le A → objet dans le B → réparation dans le A » est conservée), chacune est un **objet porté** :
  - **2 pièces** en solo et à 2-3 joueurs, **3 pièces** à 4-6 joueurs ;
  - la **poignée** dans un **casier à code** (on garde la communication de l'ancienne panne : le code est dans le carnet de bord de la cabine) ;
  - la **bielle** sous un siège ou dans un porte-bagages, place tirée au hasard ;
  - à 4-6 joueurs, une **goupille** dans un porte-bagages.
- **Indice** : les **silhouettes des pièces manquantes** sur le levier, et le **carnet de bord** (code du casier).
  - **Pas d'indice de place pour la bielle** (décidé le 14 décembre, option B2 choisie par Abderrahim, après le retour de Valentin : « la bielle est dure à trouver », le carnet ne donnant que le casier de la poignée) : les pièces brillent en ambre (chantier 4) et le contour sur l'objet le plus proche (chantier 5) doivent suffire. **Avec l'option B4** (même jour) : **reflet à la lampe** : les pièces du levier **brillent nettement quand le faisceau d'une lampe les touche** (reflet métallique) et restent discrètes sinon. Chercher la bielle oblige donc à allumer sa lampe, qui attire le regard du monstre (M6) : une recherche risquée, sans indice gratuit. Effet calculé chez chaque joueur (pièce dans le cône de sa lampe), aucune action réseau ; chantier 5. Écartés : la zone de la bielle dans le carnet (B1, solution de repli si la bielle reste introuvable au test ★), sa place exacte (B3).
- **Reconstruction** : poser chaque pièce (maintien court, seul) ; puis **réarmer** le levier (maintien long et **très bruyant**, jusqu'à 2 joueurs : l'ancienne manivelle, moment de tension avec le monstre) ; enfin **tirer le levier 3 s** (anti-troll, seul), puis le départ chiffré de 18 s.
- **Pannes tirées** : il n'en reste que deux, **fusibles** et **batterie** (§8). Limite connue : à 4-6 joueurs, les deux sont toujours tirées ; la variété vient alors des emplacements des pièces, jusqu'à l'ajout de nouvelles pannes.
- **Aucune RemoteEvent ni action nouvelle** : tout passe par les invites existantes, contrôlées par le serveur.
- Durée de 12 à 15 min et équilibrage solo **à vérifier au test ★**.

**Fusibles** (décidé le 5 décembre) : **2 emplacements morts** par défaut, 4 couleurs, chaque couleur a aussi **un symbole** (●▲■◆) pour les joueurs daltoniens ; la boîte du B contient les 2 bons fusibles et **3 leurres**. Un fusible compte comme un objet porté ; un mauvais fusible est refusé et reste en main.

**Casiers à code** (décidé le 5 décembre) : **clavier à 10 touches** (utilisable au doigt sur mobile), **code à 3 chiffres** ; le code saisi s'efface après 3 chiffres faux, sans blocage.
**Lisibilité des casiers** (option K1 décidée le 8 décembre, **remplacée le 14 décembre par l'option K2**, demande de Valentin après son test, validée par Abderrahim) : les touches 3D mesurent **0,26 stud** (clavier de 1 × 1,3), illisibles sur PC et inutilisables au doigt sur mobile. **K2 : clavier à l'écran, façon DOORS** (cadenas de la bibliothèque, porte 50, décrit par Valentin qui y a joué ; les pages du wiki ne décrivent pas la saisie, [Locks](https://doors-game.fandom.com/wiki/Locks) : source faible) :
- en utilisant le casier (invite à 7 studs), une **fenêtre s'ouvre par-dessus le jeu** : **10 grosses touches** utilisables au doigt, **l'écran du code en grand**, une touche pour fermer. Le wagon reste visible derrière : **le joueur reste exposé** pendant qu'il tape (c'est la tension de DOORS) ;
- la fenêtre se ferme si le joueur s'éloigne à plus de 7 studs, tombe à terre, est frappé, ou quand le casier s'ouvre ;
- chaque touche envoie **un chiffre** au serveur par une nouvelle action **`EnterCode`** de `PlayerAction` (**validée par Abderrahim le 14 décembre**, `CLAUDE.md` §4). Le serveur vérifie : joueur vivant, à 7 studs au plus du casier, casier fermé, chiffre de 0 à 9, **au plus 4 chiffres par seconde**. Règles inchangées : code à 3 chiffres, effacé après 3 chiffres faux, sans blocage. Essayer les 1 000 codes à cette vitesse prend environ 12 minutes, plus qu'une partie ;
- les coéquipiers voient les chiffres tapés sur **l'écran 3D du casier** (recopié par le serveur), agrandi de 1 × 0,3 à **2 × 0,6** ; casier agrandi de 1,6 × 5 à **2,2 × 6** (comme le casier du conducteur). Le clavier 3D reste un décor. **Abandonnés** : le zoom de la caméra et les touches 3D de 0,6 stud de K1. Textes en anglais.

**Variété à chaque partie** : 1 ou 2 pannes tirées selon le nombre de joueurs, plus le levier à reconstruire (§8, depuis le 8 décembre) ; couleurs des fusibles et code du casier tirés au hasard ; objets placés sur des emplacements aléatoires du wagon B ; ordre des réparations libre.

### Le wagon B (Validé)
- **2 à 3 casiers à code** : l'un contient la manivelle, les autres un fragment d'histoire ou rien. Depuis le 8 décembre : l'un contient la **poignée du levier** ; les autres pièces du levier sont **sous les sièges ou dans les porte-bagages**.
- **Une boîte de fusibles de rechange** (bonnes couleurs mélangées à de mauvaises).
- **La batterie de secours.**
- **Planches et plaques** pour condamner les fenêtres (à rapporter dans le wagon A : une raison de plus de traverser). Première version (décidé le 5 décembre) : **4 planches**, toutes dans le B, une planche = un objet porté ; on condamne n'importe quelle fenêtre latérale **des deux wagons** (maintien court) ; une planche posée ne s'enlève pas ; **le monstre ne l'arrache pas en première version** (M5, validé le 7 décembre ; à revoir au test ★). Planches agrandies à la taille de la vitre le 6 décembre (demande de Valentin).
- **Fragments d'histoire** : notes de passagers, affiches, badge du conducteur.
- **Plongé dans le noir** (plus de courant) ; on y entend mieux le monstre sur le toit. **Veilleuses de secours** faibles (décidé le 5 décembre) : le wagon n'est **jamais dans le noir complet**, on distingue les formes, les casiers et l'allée, mais pas les détails (codes, couleurs des fusibles) sans lampe.
- **Gyrophares d'alarme** (décidé le 14 décembre, demande de Valentin, option G1 choisie par Abderrahim) : **2 gyrophares rouges au plafond du wagon B**, à la place des veilleuses, allumés au détachement (les sirènes de l'intro, §3), rotation lente. On voit l'allée et les formes, et ça met la pression ; la lumière rouge écrase les couleurs, donc **la lampe reste nécessaire** pour les codes et les fusibles. Le wagon A reste le refuge éclairé (tutoriel de la première traversée). Accessibilité (`CLAUDE.md` §5) : **au plus 1 éclat par seconde** ; **lueur rouge fixe, sans rotation**, avec le réglage « mouvements réduits ». Performances : 4 lumières de plus, ombres désactivées, rotation calculée chez chaque joueur. Source : convention du genre (alarmes rouges tournantes), **source faible**. Écarté : des gyrophares dans les deux wagons (le A perd son rôle de refuge). Plus tard : gyrophares réactifs (option G3, §5 « Plus tard »). À construire au chantier 6 (`docs/en-cours.md`).

### Transport des objets (Validé)
**Un seul objet porté à la fois** (simple à comprendre et à programmer, multiplie les traversées). La lampe n'en fait pas partie (voir ci-dessous).
**Barre d'objets** (décidé le 14 décembre, demande de Valentin, option I1 choisie par Abderrahim) : en bas de l'écran, **2 cases** : l'**objet tenu** (icône et nom, « G : drop » sur PC) et la **lampe** (allumée ou éteinte, « F » sur PC) ; sur mobile, les boutons existants. **La règle d'un seul objet ne change pas.** Écartés : un vrai inventaire à plusieurs objets, façon DOORS (moins de traversées, donc moins de tension) ; rien du tout. À construire au chantier 7, dans le même style que les repères « à terre » (§7).
**Lâcher la batterie** : elle ne se casse pas, mais fait un **grand BANG qui attire le monstre** (cohérent avec son ouïe, §5). Inspiré de R.E.P.O., où les objets lourds et fragiles transforment la panique en chaos drôle et tendu.

### Lampes (Validé)
- **Première version** : un **casier du conducteur** dans le wagon A contient **autant de lampes que de joueurs**.
- La lampe se **fixe à l'épaule** (mains libres) ; elle est **inutilisable pendant le transport de la batterie** (deux mains).
- **Allumer sa lampe rend visible** : une lampe allumée derrière une fenêtre attire le regard du monstre, qu'elle bouge ou non (M6, retenu le 7 décembre : la fenêtre devient prioritaire pour son prochain regard). Choix permanent entre voir (wagon B dans le noir) et rester discret.
- **Une lampe allumée peut aussi réveiller la Mue** (décidé le 22 décembre, Valentin ; §5) : une deuxième raison de l'éteindre.
- **Départ sans lampe** (décidé le 5 décembre, Valentin) : la partie commence dans le wagon B, **sans lampe**. La **première traversée** va du B sombre vers le A éclairé, que l'on voit par les fenêtres : un but évident, qui sert aussi de tutoriel. Le directeur du monstre reste **calme** pendant cette première traversée. Les lampes restent dans le casier du conducteur du wagon A.
- **Plus tard** : boutique avant la partie, façon DOORS (voir §10).

### Anti-troll du départ (Validé)
1. **Maintenir le frein 3 s** pour confirmer (depuis le 8 décembre : **tirer le levier** de la cabine, une fois reconstruit, §6 « Levier du conducteur »). Si le joueur relâche avant la fin, le maintien **revient à zéro** (principe du « maintenir pour confirmer » : on vérifie l'intention, pas l'effort).
2. **Annonce dans les deux wagons** + **compte à rebours de 15 à 20 s** visible de tous (traversée la plus longue + marge), pour que les joueurs du wagon B puissent revenir. Valeur réglable. Décidé le 5 décembre : **18 s, chiffrées en haut de l'écran** (elles doivent pouvoir être lues depuis le wagon B ; la règle « pas de chiffres » ne vise que le train qui arrive, §13).
3. **Pas d'annulation** une fois le compte à rebours lancé (première version) : sinon un troll peut annuler en boucle jusqu'à l'arrivée du train. Si les tests montrent un besoin, on ajoutera une annulation par vote.

### Réparations (Validé)
La progression d'une réparation est **conservée** quand le joueur lâche (il peut fuir le monstre puis revenir finir).

**Réparer à plusieurs, selon le poste** (décidé le 5 décembre, Valentin) : les deux réparations longues, **la dynamo et la manivelle du frein** (depuis le 8 décembre : le **réarmement du levier**), acceptent **jusqu'à 2 joueurs** (environ **×1,7** à deux : chaque réparateur perd 15 % d'efficacité, comme les générateurs de Dead by Daylight). Les gestes courts ou précis se font **seul** : fusibles (un emplacement par joueur, donc deux joueurs peuvent en poser deux en même temps), branchement de la batterie, planches et **frein final** (anti-troll). Pourquoi : réparer à deux va plus vite mais laisse moins de monde pour couvrir les fenêtres.

### Défaites
- Le train arrive avant le départ → **collision** (cinématique).
- Tous les joueurs sont morts **ou à terre en même temps** (plus personne ne peut relever). Précisé par la phase 5 (R7, validé le 6 décembre) : défaite **immédiate** dès que tous les joueurs **encore dans la partie** sont à terre ou morts, sauf si un relevé automatique solo est en attente ; écran de fin « Everyone is down. » ; une seule fin par partie (la première décidée l'emporte). Validé aussi par Valentin le 6 décembre : cette défaite s'applique **même pendant le décompte de 18 s du départ** (frein relâché) ; elle l'emporte donc sur R8 : un joueur à terre dans le wagon A ne sauve pas l'équipe si, à un moment du décompte, tous les joueurs restants sont à terre ou morts.
- ~~Un joueur absent du wagon A au départ est laissé sur le pont et ne gagne pas~~ : **remplacé le 5 décembre par la victoire d'équipe** (voir « Victoire principale » ci-dessus). Personne dans le wagon A au départ → collision.

### Note technique (Abderrahim)
La séquence finale n'a **pas besoin de faire réellement rouler le wagon** : le serveur vérifie qui est à bord, puis une cinématique joue le départ. Cohérent avec la décision « train fixe » (`CLAUDE.md` §8) et évite le problème des joueurs non entraînés par un modèle qui bouge (mesuré en Phase 0).

---

## 7. Mort et réanimation — Validé

Trois étages :
1. **À terre** : un coup du monstre met le joueur au sol. Un coéquipier le **relève sur place en maintenant une touche** quelques secondes, **partout** (dans un wagon comme sur le pont). Sans aide en 30 s, ou deuxième coup pendant qu'il est à terre → **mort**. Un joueur peut être **relevé 2 fois** par partie ; **la 3ᵉ chute est une mort** (comme dans Left 4 Dead). Une icône montre les chutes restantes. Valeur réglable.
2. **Défibrillateur** (idée de Valentin) : un **objet unique posé dans le wagon A**. N'importe quel joueur vivant peut le prendre et **l'apporter jusqu'au corps** pour réanimer le joueur mort, qui **se relève là où il est tombé**.
   - Chaque joueur ne peut être réanimé au défibrillateur **qu'une seule fois** par partie.
   - Possible seulement **jusqu'à la mi-partie** (tant que le compte à rebours du train n'est pas passé sous la moitié).
   - Le défibrillateur **ne fait pas de bruit** (il n'attire pas le monstre).
   - Si son porteur est mis à terre ou meurt, il **lâche le défibrillateur sur place** ; un coéquipier peut le ramasser. Il ne peut pas être perdu (aucune chute possible dans le ravin, §4).
3. **Mort définitive** (après la mi-partie, ou défibrillateur déjà utilisé pour ce joueur) : **spectateur** jusqu'à la fin de la partie.

**Solo** : personne ne peut relever le joueur, donc **un relevé automatique** au bout de 10 s, **une fois par partie**.

### Règles de la première version (phase 5 de la V0.3) — Validé
Plan : `docs/superpowers/plans/2026-12-06-v03-phase5-mort.md`. **R1 à R12 validées par Valentin le 6 décembre** (« Oui, tout valider », telles que recommandées) ; phase construite et **validée par Valentin le 6 décembre**. Elle remplace le « sonné » provisoire de la phase 4 (M1, §5).

| # | Règle |
|---|---|
| R1 | **À terre = immobile, couché, sur place** : le serveur ancre et couche le corps (pas de triche de déplacement), le corps ne bloque pas l'allée. Le joueur lâche son objet, **garde sa lampe** (il peut l'éteindre pour se cacher) et peut écrire dans le chat. Écarté : ramper (DbD, Evade) |
| R2 | **Relevé** : maintien de **4 s** sur l'invite « Help up », **un seul sauveteur** à la fois ; les 30 s sont **en pause** pendant le maintien ; lâcher, s'éloigner ou être mis à terre **perd la progression** (*Left 4 Dead*) ; relevé **silencieux** (n'attire pas le monstre) |
| R3 | **Immunité** : 10 s après une mise à terre, 3 s après un relevé ou une réanimation. Ensuite, un joueur à terre peut être repéré (au balayage s'il est dehors) et un 2ᵉ coup le tue |
| R4 | **Défibrillateur réutilisable** : un seul objet pour l'équipe, chaque joueur réanimé **une fois** ; maintien de **3 s** sur l'invite « Revive », défibrillateur en main (il y reste ensuite). Le réanimé se relève sur place, **compteur de chutes inchangé**, 3 s d'immunité. Un maintien commencé avant la mi-partie va à son terme |
| R5 | **Mort** : le corps reste couché sur place (cible du défibrillateur), sa lampe s'éteint. **Spectateur** d'un coéquipier vivant, ◀ ▶ pour changer ; message selon qu'une réanimation est encore possible ou non (en anglais) ; retour au quai avec tout le monde |
| R6 | **« Solo » = le seul joueur encore dans la partie** au moment de la chute (parti seul, ou resté seul après des **départs** du serveur), pas quand les autres sont **morts** (ils restent dans la partie comme spectateurs). Relevé automatique 10 s, une fois, **compte comme une chute** |
| R7 | **Défaite immédiate** quand tous les joueurs encore dans la partie sont à terre ou morts (§6, « Défaites ») |
| R8 | Un joueur à terre dans le wagon A compte pour la victoire, un mort non (§6) |
| R9 | **Agressivité recalculée sur les joueurs vivants** (à terre compris, morts exclus), pas seulement sur les départs du serveur (§8) |
| R10 | **Repères à l'écran** : chutes restantes en haut à gauche (la dernière en rouge = dernière chance) ; à terre : écran assombri, barre de 30 s ; coéquipiers à terre et corps réanimables signalés **à travers les murs** |
| R11 | Bouton **« Réinitialiser » de Roblox désactivé** pendant la partie ; un personnage qui réapparaît quand même est remis dans son état et à sa place |
| R12 | En fin de partie, les minuteries s'arrêtent ; au retour au quai, **tout le monde est debout** |

**Repères à l'écran refaits** (décidé le 14 décembre, demande de Valentin, option H1 choisie par Abderrahim ; remplace la forme de R10, pas ses règles) : **vies = billets de train**, un par chute possible, **composté** à chaque chute, le dernier en rouge (en accord avec l'interface façon gare de la phase 9 ; d'abord des formes dessinées dans l'interface, sans image externe). **À terre** : un **cœur qui bat** au centre de l'écran, avec le son et une vignette rouge qui pulse ensemble ; le battement **ralentit** à mesure que les 30 s passent et **se stabilise** pendant un relevé ; la barre fine reste pour le temps exact. Comme le battement de cœur de *Left 4 Dead* à la dernière chance ([wiki](https://left4dead.fandom.com/wiki/Health)). Accessibilité : 0,5 à 2 battements par seconde (sous 2,5 Hz) ; avec « mouvements réduits », pas de pulsation de l'écran (le son et la barre restent). Aucune règle ni action réseau nouvelle. Écartés : tout repousser à la phase 9 ; un battement sourd même debout à la dernière vie (pénible si elle dure). Avant le test ★ (chantier 7 de `docs/en-cours.md`).

**Défaite à la 2ᵉ chute en solo** (validée par Valentin le 6 décembre, conséquence de R6 et R7) : le relevé automatique ne sert qu'une fois ; à la 2ᵉ chute, personne ne peut relever le joueur seul, donc **défaite immédiate**, sans attendre les 30 s. En solo, un joueur a donc **2 chutes** par partie, contre 3 en équipe.

Valeurs (`LifeDefinitions`, réglables) : 30 s à terre, 2 relevés (3ᵉ chute = mort), relevé 4 s, défibrillateur 3 s jusqu'à la moitié du compte à rebours, relevé solo 10 s une fois, immunités 10 s / 3 s.

> ✅ **Points confirmés par Abderrahim le 9 décembre** (signalés le 7 décembre) : aucune contradiction franche avec le texte ci-dessus. Deux précisions changent le sens perçu de règles déjà écrites : (1) **le solo ne laisse que 2 chutes** (le texte ci-dessus pouvait laisser croire que le relevé automatique s'ajoutait aux 2 relevés) ; (2) **R9 étend le recalcul de l'agressivité aux morts**, alors que §8 ne parle que des joueurs qui quittent la partie (§8 est complété en ce sens).

> Écartés : barre de vie (demanderait des soins et des dégâts par attaque) ; porter le corps d'un joueur à terre jusqu'à un wagon (remplacé par le défibrillateur à transporter, plus simple à programmer) ; réserve de vies commune à l'équipe.

---

## 8. Joueurs, durée et équilibrage — Validé

### Nombre de joueurs
Jeu pensé pour **2 à 6 joueurs** (maximum 6), **jouable en solo** comme DOORS (minimum 1 joueur). **Équilibrage initial pour 2 à 4**, puis réglage solo et 6 après tests.
**Solo et départ** (5 décembre) : le **train d'équipe** ne lance son compte à rebours qu'à partir de **2 joueurs à bord** (§2) ; le solo passe par un **train solo** séparé dans le hall. Tant que le hall n'existe pas, un joueur seul sur le serveur part seul (`MatchDefinitions.Settings.SoloWhenAlone`, validé le 5 décembre).
La difficulté est fixée par le nombre de joueurs **au départ** de la partie :

| Joueurs au départ | Pannes à réparer | Agressivité du monstre | Fenêtres qui cèdent |
|---|---|---|---|
| 1 | 1 | faible | lentement |
| 2-3 | 2 | moyenne | normalement |
| 4-6 | 3 | élevée | vite |

**Depuis le 8 décembre** (levier du conducteur, §6) : la panne « Frein bloqué » est remplacée par le **levier à reconstruire**, présent à chaque partie. La charge de travail ne change pas :

| Joueurs au départ | Tâches |
|---|---|
| 1 | le levier seul (2 pièces) |
| 2-3 | le levier (2 pièces) + 1 panne (fusibles ou batterie) |
| 4-6 | le levier (3 pièces) + les 2 pannes |

**Joueurs qui quittent en cours de partie** : les **pannes restent** (déjà tirées et en cours), mais **l'agressivité du monstre est recalculée** selon le nombre de joueurs restants (pour éviter une défaite quasi certaine et sans faute de l'équipe). **Étendu par la phase 5** (R9, validé le 6 décembre) : le recalcul compte les **joueurs vivants** (à terre compris, **morts exclus**), pour qu'une équipe déjà affaiblie n'affronte pas le palier du départ.

**Compte à rebours du train** : un **temps de base unique (~11 min)**, **réglable séparément pour chaque palier** (1, 2-3, 4-6 joueurs). Le tableau ci-dessus garde une charge de travail proche par joueur ; les valeurs seront ajustées après les tests.

**Aides en solo** (Plus tard, après la première version) : volets métalliques qui se referment seuls après un délai ; **fusée éclairante** qui fait fuir le monstre une fois par partie ; la radio donne plus d'indices. En première version, seul le **relevé automatique** (§7) aide le joueur solo.

### Durée : 12 à 15 minutes par partie (Validé)
- Sur Roblox, les joueurs de passage partent en moins de 2 min ; les joueurs réguliers restent ~37 min par session ([GameAnalytics, rapport Roblox 2025](https://www.gameanalytics.com/reports/2025-roblox-report)). Dans la moitié des jeux, une session moyenne ne dépasse pas 6 min, contre ~30 min pour les 5 % les meilleurs ([GameDev Reports, chiffres GameAnalytics 2023](https://gamedevreports.substack.com/p/gameanalytics-key-roblox-and-games)).
- Jeux comparables : Dead Rails 10-20 min par partie, DOORS 15-30 min ([Earnaldo, blog comparatif, source moins solide](https://earnaldo.com/blog/dead-rails-vs-doors)) ; mode court de Dead Rails 15-25 min ([Pro Game Guides](https://progameguides.com/?p=1039634)).
- **Cinématique d'intro de moins d'une minute, passable dès la 2ᵉ partie : indispensable.**
- Objectif : **2 parties par session** pour un joueur régulier ; accroche dans les 2 premières minutes (cinématique courte, passable).
- Le compte à rebours du train (~11 min) et toutes ces valeurs restent **réglables** et seront ajustés après les premiers tests.

---

## 9. Ce qui fait marcher un jeu d'horreur Roblox (référence)

Issu de l'analyse des jeux à succès (DOORS, 99 Nights in the Forest, Dead Rails, Pressure, The Mimic, Piggy, Forsaken, Evade, Apeirophobia, Roadside Shawarma).

### À appliquer
- **Parties courtes et rejouables**, avec de la variété (pannes tirées au hasard, événements).
- **Entités aux règles apprenables** : signal lisible + bonne réaction. Le joueur progresse en les maîtrisant.
- **Une ressource ou une contrainte qui crée la tension** (pour nous : le compte à rebours du train, l'état des fenêtres).
- **Codes connus du public Roblox** + **notre nouveauté** (le monstre géant sur le wagon).
- **Coopération 2 à 6 joueurs** avec rôles qui émergent (réparer, couvrir, traverser) et moments de chaos entre amis.
- **Huis clos dense** : beaucoup de choses à faire dans un petit espace (comme Roadside Shawarma, Five Nights at Freddy's, The Intruder).
- **Le son avant l'image** (coups sur le toit, grincements, respiration).
- **Rendu soigné** (éclairage, brume) ; **horreur « légère »** adaptée au public : tension et jumpscares oui, gore non.
- **Histoire en fragments** (carnet du conducteur, affiches, annonces) qui fait théoriser la communauté.
- **Moments faits pour les clips** (BOUM sur le toit, œil à la fenêtre, séquence finale).
- **Mobile d'abord** (contrôles tactiles, performances).
- **Mises à jour régulières**, événements, chapitres.

### Leçons de l'analyse du 3 décembre
- **Hell Rails: The Scary Train** (concurrent direct dans un train, jeu à règles en solo, barman dans un train de passagers étranges) : pic à **3 000 joueurs simultanés** en juillet 2026, puis **−29 % sur 30 jours** ([RoWatcher](https://rowatcher.com/games/10415720978/hell-rails-the-scary-train/dying)). Le thème du train attire, mais un jeu à règles qu'on finit par connaître s'essouffle : **la coopération, le monstre et la variété d'une partie à l'autre** sont notre différence.
- **R.E.P.O.** : physique des objets (lourds, fragiles) qui transforme la panique en chaos comique ; **chat vocal de proximité** ; pic à **266 908 joueurs simultanés** ([YourStory](https://yourstory.com/2025/03/everyones-playing-repo-addictive-indie)).
- **Rétention des jeux d'horreur Roblox** : rejouabilité, peur et jeu entre amis ([DevForum](https://devforum.roblox.com/t/how-do-horror-games-succeed/3375294)) ; DOORS fait revenir avec **badges et succès** ([DevForum](https://devforum.roblox.com/t/struggling-to-grow-my-horror-game/3067454)) ; la peur baisse une fois les schémas des monstres mémorisés ([RoWatcher](https://rowatcher.com/news/which-roblox-games-keep-players-hooked-the-longest)) ; les quêtes quotidiennes seraient le levier le plus efficace si elles tiennent en une session de 15 à 45 min ([RoWatcher](https://rowatcher.com/news/roblox-retention-by-genre-which-games-keep-players-longest), source moins solide).

### Leçons des phases 4 et 5 (5 et 6 décembre)
- **Pressure** (rencontre *Searchlights*) montre qu'une boucle « réparer sous un faisceau qui accélère à chaque réparation » tient sur Roblox ([Urbanshade Wiki](https://urbanshade.org/Searchlights), wiki de fans, chiffres à confirmer en jeu).
- Une détection « ne plus bouger » doit **tolérer la latence** : photo de la position + courte grâce + seuil de déplacement, plutôt que « vitesse > 0 = repéré » ; ne pas compter la caméra (injouable sur mobile) ([DevForum](https://devforum.roblox.com/t/squid-game-red-light-green-light-game/1492673), source communautaire).
- Un **« dernier avertissement » visible** (*Left 4 Dead* : après 2 mises à terre, la 3ᵉ tue) rend la dernière chute juste ([Prima Games](https://primagames.com/eguides/left-4-dead-2-eguide/essentials/movement-and-combat/health-and-life)).
- **Un mort qui regarde reste engagé** (DOORS : spectateur d'un joueur restant) au lieu de quitter la partie ([Gamer Tweak](https://gamertweak.com/revive-doors-roblox), source de fans).

### À éviter
- Jumpscares sans mécanique derrière (tendance en déclin).
- Morts sans signal annonciateur.
- Intro longue non passable.
- Clichés seuls (noir total + sang + cri).
- Copier un jeu existant sans nouveauté.
- Jeu injouable sur mobile ou trop lourd.
- Contenu trop violent pour le public Roblox.
- Jeu sorti puis abandonné.

---

## 10. Feuille de route du contenu — Validé dans ses grandes lignes (découpage en phases à faire)

### Première version jouable
Un pont, deux wagons, un monstre au comportement simple (saute de toit en toit, regarde par les fenêtres, attaque les joueurs dehors), **3 pannes possibles**, casiers à code, compte à rebours du train, anti-troll du départ, cinématiques d'intro et de fin, à terre / défibrillateur / spectateur, relevé automatique en solo, recalcul de l'agressivité quand des joueurs partent. **Pas de score, pas de ré-attelage, pas d'aides solo supplémentaires.**
Trois mécanismes de mort à construire (à terre, défibrillateur, spectateur) : à prévoir dans le planning.
Objectif : savoir si le jeu fait peur et donne envie de rejouer.
**État au 7 décembre** : quai, pont, réparations, monstre et mort construits et validés (phases 1 à 5 de la V0.3), en formes simples ; cinématiques d'intro et de fin encore provisoires (fondu au noir). **Avant le test réel ★**, deux compléments décidés en phase 4 restent à faire par le « Décor » : les **vrais sons du monstre** (M4) et les **abris du pont** (M11, §4).
**Ajouté le 8 décembre** (demande de Valentin, validé par Abderrahim), **avant le test réel ★**, dans cet ordre, après la fin du protocole de test en cours : (1 et 2) **wagons élargis à 24 studs et intérieur « grandes lignes »**, **pont à 40 studs** (§4, §12) ; (3) **cabine du conducteur** ; (4) **levier à reconstruire** (§6) ; (5) **objets plus lisibles et casiers avec clavier à l'écran** (option K2 depuis le 14 décembre ; §6, §12). Une ligne par chantier dans `docs/en-cours.md`.

### Avant le premier test public (décidé le 5 décembre)
- **Hall de gare et un serveur réservé par partie** (§2, « Hall et serveurs de partie »), avec train d'équipe et train solo. Le premier test entre amis peut se faire sans.

### Ajouté en décembre (état au 24 décembre, version 242)
- **Allumés** : première personne (§13) et trois entités secondaires (§5).
- **Construite, éteinte** : cinématique d'intro (§3).
- **À faire avant le test réel ★** : essai solo d'Abderrahim, duo entre deux vraies personnes, essai sur téléphone.

### Ensuite
- Fragments d'histoire (peu coûteux, donnent envie de rejouer) — tôt.
- Équilibrage solo et 6 joueurs, aides en solo (volets, fusée, radio).
- Règles complètes du monstre (bras, fenêtres qui cèdent, planches, balayage, bruit).
- **Événements** qui changent les règles d'une partie à l'autre (autre panne, brouillard, monstre plus agressif, nouvelle entité, variante tranchée).

### Plus tard
- **Boutique avant la partie** (façon DOORS) : lampe améliorée, fusée éclairante, planches supplémentaires… Elle fonctionnera **avec la monnaie gagnée en jeu et avec les Robux**, construites ensemble (décidé le 3 décembre). Nécessite la **sauvegarde de la progression**. La partie Robux relève de la monétisation : **feu vert explicite d'un chef de projet au moment de la construire** (`CLAUDE.md` §4).
- **Quêtes quotidiennes et monnaie** : en même temps que la boutique.
- ~~**Plusieurs trains par serveur**~~ : remplacé le 5 décembre par le hall et un serveur réservé par partie (ci-dessus).
- **Score et progression** (n'ont d'intérêt qu'avec une sauvegarde : monnaie, équipement, cosmétiques, classement).
- **Bonus « ré-attelage »** (ramener le wagon B et l'atteler) — techniquement lourd avec un train fixe.
- Annulation du départ par vote (si les tests montrent le besoin).
- **Fin alternative par radio** (faire freiner le train qui arrive, le rejoindre à pied).
- **Jeu traduit dans la langue de chaque joueur** (demande de Valentin, 8 décembre) : voir §13, « Langue », ce qui existe et ce qui manque.
- **Animation du départ** (demande de Valentin, 8 décembre) : quand un joueur tire le levier (« release brake »), on voit son personnage **tirer vraiment** dessus. Animation jouée chez les joueurs quand le serveur valide le geste ; phase 8 ou 9. **Mis à jour le 14 décembre** (demande de Valentin, choix d'Abderrahim) : **d'abord l'option A1, au chantier 7, avant le test ★** : pendant les 3 s, les **mains du personnage sont posées sur la poignée** et suivent la poignée qui descend (contrôle des membres par `IKControl`, à vérifier dans la documentation Roblox), rien à publier, quelle que soit la taille de l'avatar ; visible de tous, comme les grilles de sortie de Dead by Daylight ([wiki](https://deadbydaylight.fandom.com/wiki/Exit_Gates)). **Plus tard (option A3)** : une vraie animation qui la remplace, **publiée sur Roblox par le propriétaire de la place** (sinon elle ne se joue pas chez tout le monde).
- **Sièges arrachés pendant la partie** : chaque saut du monstre arrache un siège de plus (§12, « Train grandes lignes ») ; pas en première version.
- **Extérieur d'Abderrahim** : grand terrain de nuit, station BRUME-SUR-RAIL, entités du dehors, ressources (chapitre ou événement).
- Mode où un joueur incarne le monstre (asymétrique).

---

## 11. Questions ouvertes

1. *(En partie résolu le 8 décembre : téléportation dans le même serveur pour l'instant, noir du tunnel conçu comme point de coupure, §3.)* Faisabilité technique de la cinématique : décor qui défile, téléportation du train et des joueurs vers le pont dans le noir du tunnel, transition directe de la caméra vers le jeu (§3). À valider par les conversations « Systèmes de jeu » et « Cinématiques ». Avec la cible du 5 décembre, la téléportation devient un **changement de serveur** (hall → partie) : sa durée et son rendu dans le noir du tunnel sont à vérifier.
2. **Histoire** : qui est le monstre, pourquoi « LAST STOP », que racontent les fragments d'histoire ? En réflexion (Valentin et Abderrahim). Non bloquant avant la phase 9.
3. **Nom du monstre** (noms de travail : « le Gardien », puis « la Faucheuse » dans les documents et les scripts depuis décembre) : en réflexion. Non bloquant avant la phase 9.
4. Aides au solo (volets, fusée, radio) : plus tard (§8).
5. ~~**Départ dans le wagon B, lampes dans le wagon A**~~ : **résolu le 5 décembre** (Valentin) : les lampes restent dans le wagon A, départ du B sans lampe, veilleuses de secours dans le B (§6).
6. ~~**Sens des coups sur le toit pendant la cinématique**~~ : **résolu le 8 décembre** (Abderrahim, « Cinématiques ») : du wagon A vers le wagon B, le monstre se rapproche des joueurs (§3). **Sans objet depuis le 24 décembre** (Valentin) : les coups sont retirés de l'intro.
7. **Noms des gares** (langue validée le 15 décembre). Choisir les noms anglais en accord avec Cindervale avant la signalétique finale.

8. **Taille des avatars** (option B validée le 15 décembre). Viser une taille commune d'environ 5 studs. Vérifier en jeu la compatibilité des apparences, le passage des portes, les abris et la visibilité par les fenêtres.
9. **Introduction déjà vue** (option C validée le 15 décembre, à intégrer avec la phase 9 bis). Le serveur conserve dans un DataStore le fait que chaque joueur a terminé l'introduction. Le hall transmet le contexte du groupe au serveur de partie via `TeleportData`. Seule la sauvegarde persistante fait foi pour la progression. La version courte (~20 s) est réservée aux groupes dont tous les membres ont déjà vu l'introduction. Sinon, le groupe voit la version complète de 59 s.
10. **Réglages de Valentin du 18 et du 19 décembre, en essai dans le jeu** et pas encore dans ce document : lampe de 120 s avec 4 recharges partagées de 60 s, accroupissement, 4 abris au lieu de 6, trois prises de la Faucheuse, frappes plus rapides (les délais de M2, §5, ne sont plus ceux du jeu). À reporter ici ou à annuler après le bilan de difficulté. Détail : [retour solo du 18 décembre](retour-solo-2026-12-18.md) et [Faucheuse](../assets/entities/monster-02/README.md).
11. **Maillages fabriqués par le code** (Faucheuse et entités secondaires) : gardés pour les essais (Valentin, 22 décembre). À trancher avant l'ouverture au public, car Roblox demande de ne pas charger depuis le code de contenu proche d'un asset ([annonce](https://devforum.roblox.com/t/4541898)).
12. **Fente sous le plafond des wagons** : parois du passage à 8,5 studs pour un plafond à 10,5. Masquée pendant l'intro, visible dans la vraie carte. À corriger seulement sur accord d'un chef.
13. **Voix de l'annonce** (générée par Valentin avec ElevenLabs) : droit d'usage commercial à confirmer par Valentin avant l'ouverture au public.

> Résolu le 3 décembre : écart entre les wagons (100 studs, §4) ; mode solo (minimum 1 joueur, §2 et §8) ; découpage en phases (`CLAUDE.md` §12) ; expérience de jeu (§13).

---

## 12. Direction artistique et assets — Validé

### Direction artistique : « sombre, minimaliste, façon DOORS »
- **Style** : réalisme stylisé **minimaliste** mais clairement horrifique. Formes simples et nettes, matériaux Roblox (métal, béton, tôle) avec textures légères. **C'est la lumière qui fait l'ambiance**, pas la précision des modèles.
- **Priorité de détail** : **le maximum sur le monstre**, le minimum nécessaire sur les objets et le décor.
- **Couleurs** : **bleu nuit et gris acier** (le monde, comme le train actuel) ; **jaune sodium** (lampadaires, bandes du train) ; **rouge** (alarmes, danger) ; **blanc pur réservé au monstre** (yeux) : seule chose vraiment blanche du jeu, repérable instantanément.
- **Lumière** : sombre mais toujours lisible (on voit où aller et ce qui est dangereux) ; la brume donne la profondeur.
- **Monstre** : noir mat qui absorbe la lumière, mouvements saccadés, silhouette reconnaissable de loin (voir §5).
- **Interface** : minimaliste, police inspirée de la signalétique ferroviaire, **en anglais** (décidé le 5 décembre, voir §13).
- **Son** : industriel (grincements de métal, vent dans le ravin), silences pesants entre les alertes.
- Les joueurs peuvent baisser la **qualité graphique** dans les réglages Roblox (distance d'affichage, ombres, effets), mais cela ne simplifie pas les modèles eux-mêmes : les budgets ci-dessous restent nécessaires.

### Règles des assets
- **Tout est fait par l'équipe** (ou généré par nos outils) et **propre au jeu**. **Aucun asset externe**, aucun asset dont les droits ne sont pas clairs, aucun modèle contenant des scripts.
- **Outils autorisés** : tous ceux que l'assistant sait utiliser, notamment les **outils de génération de Roblox Studio** (modèles 3D, textures, matériaux, animations) **Meshy** (installé pour Valentin le 3 décembre ; **vérifier ses conditions d'utilisation** pour s'assurer que les modèles générés appartiennent à l'équipe et sont utilisables dans un jeu) et **Blender** (utilisé par Abderrahim depuis le 7 décembre pour les objets, voir ci-dessous).
- **Méthode Blender** (assets objets, 7 décembre) : un **script Python** par asset (`assets/objects/<nom>/<nom>.py`) qui le **régénère entièrement**, lancé en ligne de commande (`blender --background --factory-startup --python …`) ; **aucun modèle téléchargé, aucun add-on** ; une seule matière avec une palette de 256 × 128 px intégrée ; export FBX (1 unité Blender = 1 stud, pivot au centre de la base, face avant vers −Z dans Studio) et 2 aperçus PNG. Dans le dépôt : `<nom>.py`, `<nom>.fbx`, `<nom>-palette.png` et les aperçus. Import dans Studio sans script, rangé dans `ReplicatedStorage/Assets/objects/<nom>`. **Une fiche courte** (forme, détails, couleurs, triangles, dimensions) est validée avant de modéliser. Détail : `docs/en-cours.md` et les messages des PR n° 22 à 24.
- **À vérifier avant de multiplier les imports** : les identifiants de mesh et de texture créés par l'import doivent se charger **chez tous les collaborateurs** (et donc chez les joueurs), pas seulement dans le Studio de celui qui a importé.
- **Pas de blanc pur** sur les objets : il est réservé aux yeux du monstre.
- **Validation** : chaque asset est montré (capture) à un chef de projet **avant d'être intégré** au jeu.
- **Assets provisoires** : les phases 1 à 5 utilisent des formes simples (blocs, silhouette du monstre). Les assets définitifs les remplacent ensuite **sans bloquer le développement**, à condition de respecter les dimensions du jeu.

### Dimensions à respecter
- Wagon : ~~**64 × 16 studs**~~ **64 × 24 studs depuis le 8 décembre** (voir « Train grandes lignes » ci-dessous) ; plancher à 3,5 studs ; écart entre les wagons sur le pont : **100 studs**. ~~Échelle conservée le 5 décembre (« le train fait métro, pas assez large ») : on élargit l'allée au lieu du wagon.~~ **Remplacé le 8 décembre** : on élargit le wagon.
- **Allée intérieure : au moins 10 studs**, **sans barres verticales** (décidé le 5 décembre ; elles réduisaient l'allée à 7,6 studs alors qu'un avatar peut faire 4,6 studs de large, et elles font « métro »). ~~Mains courantes au-dessus des bancs conservées.~~ Les bancs et leurs mains courantes disparaissent avec l'intérieur « grandes lignes » (8 décembre).
- Repères d'échelle : un avatar standard mesure environ 5 studs de haut (les grands avatars ~6,7) ; Roblox compte 1 stud ≈ 28 cm. Le style « métro » vient surtout des proportions (wagon 4 fois plus long que large) et des doubles portes coulissantes. ~~Piste pour l'habillage (phase 9) : codes du train de nuit (portes aux extrémités, couloir latéral, compartiments, toit arrondi).~~ **Remplacé le 8 décembre** par l'intérieur « grandes lignes » à allée centrale.

### Train grandes lignes (décidé le 8 décembre, demande de Valentin, validé par Abderrahim) — à construire avant le test ★
Références : [`assets/references/coach-interior-reference.webp`](../assets/references/coach-interior-reference.webp) (intérieur) et [`assets/references/driver-cab-reference.webp`](../assets/references/driver-cab-reference.webp) (cabine).

**Mesures avant travaux** (Studio, 8 décembre) : wagon de 64 × 16 studs, 15 studs à l'intérieur, 11 studs du plancher au plafond ; 8 banquettes de 9 studs le long des parois (40 parts par wagon) ; 10 fenêtres de 6 × 5, bas de la vitre à 3,7 studs du plancher ; 2 portes par côté, à 16 studs de chaque bout ; train de la gare : 541 parts (carte : 878).

**Largeur**
- **Sièges en 2 + 2** de part et d'autre d'une **allée centrale de 10 studs** (la règle du 5 décembre est respectée) : 2 paires de 6,5 studs (accoudoirs compris), soit **24 studs** de large (16 auparavant). Option écartée : 22 studs avec une allée de 8 (le porteur de la batterie bloque à moitié l'allée).
- **Élargi seulement du côté nature (−Z)** : la face côté quai ne bouge pas, donc le quai, ses limites, le passage fermé entre les wagons et les portes côté quai restent intacts. Les voies de la gare (rails à ±3,5) et le soufflet se décalent avec le train. Côté nature, près du train, seuls une branche d'arbre et un émetteur de brume sont à vérifier (relevé du 8 décembre).
- **Exception à « préserver intégralement les wagons »** (`CLAUDE.md` §4), comme le 5 décembre : **sauvegarde avant**, puis **nouvelle signature** de la carte.

**Intérieur jouable**
- Sièges à **dossiers hauts avec appui-tête**, **tablettes**, **porte-bagages** au-dessus des fenêtres, comme sur la photo.
- **Rangées espacées de 4,5 studs** (environ 2,5 studs pour les jambes : un joueur se glisse entre deux rangées) : environ **10 rangées par wagon**, moins dans le A (cabine).
- **Rien devant les portes** : 3 studs libres de chaque côté (portes et emplacements de replacement).
- **Dossiers de 4,2 studs au plus.** Le monstre voit un joueur s'il voit **sa tête ou le centre de son corps** (code relu le 8 décembre ; seuls les personnages, les objets portés et les vitres laissent passer son regard). Un joueur debout a la tête vers 4,5 à 5 studs : des dossiers de cette hauteur ne le cachent presque jamais. **Aucune exception dans le code** ; à vérifier par des tirs de rayons, comme pour les abris.
- **Au quai, tous les sièges sont intacts** (décor de l'intro, joueurs assis).
- **Sur le pont, l'atterrissage du monstre a arraché une partie des sièges** (copies des wagons, décidé à chaque partie par le serveur), pour que les sièges ne gênent jamais le jeu :
  - **toujours arrachés** : autour de chaque poste de réparation, des casiers et des emplacements de la batterie (emprise du siège à **moins de 1,5 stud** de celle du poste ; dans le wagon B, seulement les emplacements tirés pour la partie) ; devant **au moins une fenêtre sur deux** (sinon impossible de poser les planches : une invite porte à 7 studs, mesuré, et un joueur au milieu de l'allée est à environ 11,5 studs de la vitre). Règle construite : **par côté, jamais deux fenêtres voisines bloquées**, la fenêtre du milieu toujours libre, soit **au moins 3 fenêtres par côté et 6 par wagon** ;
  - **2 à 4 sièges de plus tirés au hasard** par wagon : le wagon change d'une partie à l'autre ;
  - **les débris ne bloquent jamais** (sièges couchés, mousses, morceaux de cadre : sans collision, ou bas et franchissables) ; **l'allée de 10 studs reste toujours libre** ;
  - **les places assises de l'intro restent intactes** (les joueurs y apparaissent après la téléportation) : `Paire_R4_PosZ`, `Paire_R4_NegZ` et `Paire_R1_PosZ` du wagon B, 6 places ;
  - habillage (phase 9) : le **toit enfoncé** au-dessus des sièges arrachés raconte l'atterrissage.
- **Parts** : d'abord en **blocs simples** (3 parts par paire : assise, dossier, tablette), environ 20 paires par wagon plus les porte-bagages, soit environ 30 parts de plus par wagon que les banquettes ; à peu près autant sur le pont (un siège arraché devient 1 ou 2 débris). **Modèles 3D Blender en phase 9** (une paire en un seul MeshPart, moins de 1 500 triangles), quand le chargement des modèles importés chez tous les collaborateurs sera réglé.
- **Recalé au chantier 1-2b** (validé par Abderrahim le 14 décembre, règles des sièges ci-dessus dans `SeatTearRules`) : portes côté nature (8 studs plus loin), emplacements de replacement des portes, postes de réparation et emplacements des objets, perches du monstre (toit plus large ; il doit toujours enjamber le wagon), zone qui détecte les joueurs à bord, murs invisibles sous les wagons (quai et pont), places assises de l'intro, tests unitaires qui supposent un wagon de 64 × 16.

**Cabine du conducteur** (avant du wagon A, à la place de la paroi « ISSUE CONDAMNÉE »)
- D'après la photo : **pupitre** de toute la largeur, **5 à 6 cadrans ronds**, **voyants de couleur**, rangées d'**interrupteurs**, fenêtres sur le côté et **pare-brise** sur la brume et la voie ; cloison avec une **ouverture sans porte**. Le panneau « ATTENTION AU GABARIT » de la photo devient **« MIND THE CLEARANCE »**.
- Le **gros levier** (§6, « Levier du conducteur ») : on garde la structure de la photo (levier chromé en bas à droite du pupitre), **nettement agrandi** : environ 4 studs, poignée d'environ 1,2 stud, visible depuis l'allée par l'ouverture.
- La cabine **entoure ce qui est déjà à l'avant du wagon A** : tableau de bord et ses voyants, carnet du conducteur, horloge, frein final et manivelle (entre 28 et 31 studs du centre du wagon).
- **Le monstre ne regarde pas par le pare-brise** (règle M10 : seulement les 10 fenêtres latérales).
- Environ 40 parts.

**Lisibilité des objets** (mesuré le 8 décembre)

| Objet | Avant | Décidé |
|---|---|---|
| Touches du clavier des casiers | 0,26 stud | clavier à l'écran (option K2, §6) ; le clavier 3D reste un décor |
| Écran du code | 1 × 0,3 | 2 × 0,6 |
| Fusible | 0,5 × 1,3 | environ 0,8 × 2 |
| Manivelle et pièces du levier | 0,3 d'épaisseur | 0,6 d'épaisseur au moins |
| Carnet de bord | 1,4 × 1,0, à plat | ×1,5, debout sur un support |
| Casier à code | 1,6 × 5 | 2,2 × 6 |
| Batterie (2 × 1,5 × 1,3), planche (5 × 1) | — | sans changement |

Et un **contour lumineux** (`Highlight`) sur **l'objet utilisable le plus proche seulement** : un seul contour, déplacé par le client. Les fiches des assets Blender (`assets/objects/`) suivent ces dimensions.

### Cohérence « train » (proposé le 8 décembre, demande de Valentin ; classement validé par Abderrahim)
Pour que chaque mécanique ressemble à un vrai objet de train :

| Élément | Quand |
|---|---|
| Cabine et levier ; pièces cachées dans les porte-bagages et sous les sièges ; carnet de bord et fiche de dépannage comme indices ; armoire électrique (habillage du tableau des fusibles) | **Avant le test ★** (vient avec les chantiers du 8 décembre) |
| Signal qui passe au rouge à l'approche du train (sans chiffres) | Avant le test ★ **seulement s'il est simple à faire**, sinon phase 9 |
| Toit qui s'enfonce et lumières qui sautent à l'atterrissage du monstre, soufflet déchiré | Cinématique d'intro (phase 6, construite le 24 décembre, éteinte) |
| Phare du train et rails qui vibrent | Le phare est déjà prévu (§13) ; les rails qui vibrent en phase 8 (son) ou 9 |
| Robinet de frein avec sifflement d'air, sons ferroviaires | Phase 8 (son) |
| Caténaires sur le pont (servant aussi d'abris), câbles, vide en dessous | Phase 9 |
| Interface façon gare (tableau à palettes, horloge, billets compostés) | Phase 9 |
| Compagnie ferroviaire fictive | **GREYSPAN RAIL** (région de Cindervale). Logo à concevoir en phase 9. |
- **Monstre** : doit **enjamber un wagon** et **frapper sur toute la voie entre les deux wagons** ; il doit avoir un **squelette (rig)** pour être animé.

### Budget de taille (fluidité sur mobile, réglable)
| Type d'asset | Triangles maximum | Texture maximum |
|---|---|---|
| Petit objet (fusible, lampe) | ~2 000 | 512 px |
| Gros objet (batterie, casier) | ~5 000 | 1024 px |
| Élément de décor (pilier, morceau de pont) | ~5 000 | 1024 px |
| Monstre | ~20 000 | 1024 px |

Les limites propres à Roblox (par modèle importé) sont à vérifier dans sa documentation avant chaque import.

### Rangement et noms
- **Noms en anglais, en minuscules, avec des tirets**, sans suffixe « -asset » (le dossier l'indique déjà). Ex. : `monster-guardian`, `defibrillator`, `fuse-red`, `battery`, `brake-crank`, `lamp`, `plank`, `bridge`, `tunnel-entrance`, `debris-01`.
- **Dans Studio** : `ReplicatedStorage/Assets/` avec les dossiers `entities/`, `objects/`, `environment/`, `ui/`, `audio/music/`, `audio/sfx/`.
- **Dans le dépôt GitHub** : `assets/` avec `references/` (dessins, images de référence), `entities/`, `objects/`, `environment/`, `ui/`, `music/`, `sfx/` (fichiers sources).
- En cas de doute sur un nom ou un emplacement : **demander à un chef de projet**.
- Les fichiers lourds (sons, sources Blender) alourdissent Git : si leur nombre augmente, activer **Git LFS**.

---

## 13. Expérience de jeu — Validé (3 décembre)

### Serveurs
- **Première partie jouable** (jusqu'au test entre amis) : **un seul train par serveur**, **6 joueurs maximum**.
- **Cible avant le premier test public** (décidé le 5 décembre, remplace « plusieurs trains par serveur : plus tard ») : **grand hall + un serveur réservé par partie** (§2, « Hall et serveurs de partie ») ; hall ~20 à 30 joueurs, partie 6 joueurs.

### Vue du joueur (décidé les 22 et 24 décembre, Valentin) — Validé, allumée
- **Tout le jeu se joue à la première personne**, quai et écran de fin compris, bras et mains visibles (24 décembre ; remplace la caméra libre sur le quai).
- **Deux exceptions** : la cinématique d'intro et la vue d'un joueur mort, qui suit un coéquipier.
- Aucune règle de repérage, de vitesse ou de difficulté ne change.
- **Confort** : l'horizon reste stable, les balancements sont légers et s'arrêtent avec l'option « mouvements réduits ».
- Reste à vérifier : confort sur un vrai téléphone, partie à deux. Détail et choix à valider : [fiche](fiches/premiere-personne.md).

### Apprentissage
- Le joueur **apprend en jouant**, comme dans DOORS : pas de tutoriel imposé.
- **Indications optionnelles** (activables ou non par chaque joueur) : la **radio** qui guide (« trouvez ce qui est en panne… »), le **carnet du conducteur**, de courtes **indications à l'écran** près des objets.

### Interface
- **Sur le quai** (avant la partie) : le **décompte du départ est affiché en haut de l'écran** avec des chiffres (joueurs à bord, secondes avant le départ ; décidé le 5 décembre, §2). La règle ci-dessous ne vise que la survie.
- **Pendant la survie, pas de compte à rebours chiffré** à l'écran : des **repères dans le décor** (une **horloge** dans le wagon A, des **annonces radio** du type « 5 minutes », le **klaxon du train** qui se rapproche). Première version (décidé le 5 décembre) : **11 min** pour tous les paliers ; **horloge à aiguille** dans le A (secteur rouge = arrivée) ; **radio** en sous-titres à 5 min, 2 min, 1 min et 30 s ; **klaxon** en sous-titre, de plus en plus fréquent ; **phare du train** qui grandit au bout de la voie, dans la brume. Seule exception chiffrée : le départ après le frein (18 s, §6).
- **Écran de fin** : survivants, temps restant, fragments d'histoire trouvés, badges gagnés. **Pas de score sauvegardé** en première version.
- **Commandes mobiles** : boutons **interagir**, **porter / lâcher**, **lampe**, **courir**. Sur PC : **G** pour lâcher, **F** pour la lampe, **Maj gauche** pour courir (course construite en phase 4, bouton mobile **« Run »**). Spectateur (phase 5) : **◀ ▶** (flèches gauche et droite sur PC, boutons tactiles) pour changer de coéquipier suivi.

### Langue (décidé le 5 décembre)
- **Tout le texte du jeu est en anglais**, pour viser l'international : affichages à l'écran, panneaux, sous-titres, annonces, avertissements. Le titre « LAST STOP » l'était déjà.
- **Langue source : l'anglais**, avec la **traduction automatique de Roblox** pour les autres langues, dont le français (Proposé : qualité à vérifier).
- Environ **98 textes** dans la carte et l'interface (compté le 5 décembre), plus ceux qu'écrivent les scripts : panneaux → « Décor et ambiance », affichages et annonces → « Systèmes de jeu ».
- Les exemples de textes en français dans ce document (sous-titres, radio) sont des intentions, à écrire en anglais dans le jeu.
- **Vérifié le 8 décembre** (demande de Valentin : un jeu traduit dans la langue de chaque joueur ; **Plus tard**, §10) :
  - **Prêt à être capturé** : sur 324 éléments d'interface, seuls 2 n'ont pas `AutoLocalize` (des outils internes de Studio) ; les textes créés par les scripts l'ont aussi par défaut. La capture automatique ne prend que ces textes, et un texte peut mettre plusieurs jours à apparaître ([doc Roblox](https://create.roblox.com/docs/production/localization/automatic-translations)).
  - **Manque** : aucune table de traduction dans la place et aucun script ne passe par le traducteur de Roblox. Les **52 textes construits avec des valeurs** (`"LOCKER %d"`, `"Holding: %s"`, carnet `"locker %d, code %s"`…) seront mal traduits (une entrée par valeur) : il faudra des **clés avec `Translator:FormatByKey`**, ou l'outil de traduction des textes dynamiques ([doc Roblox](https://create.roblox.com/docs/production/localization/auto-translate-dynamic-content)).
  - **Page Localization du Creator Hub : vérifiée par Abderrahim le 9 décembre** : langue source **English**, capture automatique des textes **activée**. L'affichage des traductions (« Use Translated Content ») et le choix des langues restent à régler quand les 52 textes construits avec des valeurs passeront par des clés.

### Communication entre joueurs
- **Chat vocal de proximité** de Roblox activé pour les joueurs qui y ont droit (conditions d'âge et d'éligibilité à vérifier dans la documentation Roblox). Plus tard, le monstre pourra **entendre les voix**.
- Le chat écrit reste disponible (bulles au-dessus des avatars, y compris pendant la cinématique, §3).

### Progression et rejouabilité
- **Badges dès la première version** (ex. première victoire, survivre sans être mis à terre, victoire en solo, tous les fragments d'histoire) : peu coûteux, levier prouvé chez DOORS (§9).
- **Pas d'événements** en première version : seules les pannes et les codes tirés au hasard varient. Événements après le premier test.
- Quêtes quotidiennes, monnaie et boutique : plus tard (§10).

