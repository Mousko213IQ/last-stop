# LAST STOP — Document de conception

> Mise à jour du 2 décembre 2026 (décisions sur le départ, la mort, l'équilibrage et la durée validées par Valentin et Abderrahim ; 3 décembre : pannes, wagon B, transport d'objets, lampes, monstre, enchaînement quai → pont, mises à terre et accessibilité validés par Valentin). Décrit **le jeu** (ce qu'on construit et pourquoi).
> Les **règles de travail** de l'assistant sont dans [`CLAUDE.md`](../CLAUDE.md).
> Statut de chaque point : **Validé** (décidé par l'équipe), **Proposé** (à valider), **Plus tard** (hors première version).

---

## 1. Le concept en une phrase

Une équipe monte dans un train de nuit. Au milieu d'un pont, deux wagons se détachent et s'immobilisent. Une créature géante se pose dessus, trop grande pour entrer. Un autre train arrive sur la même voie : les joueurs ont une dizaine de minutes pour remettre leur wagon en marche et quitter le pont.

**Statut : Validé** (pont, deux wagons, monstre « gardien du wagon », victoire en 4 étapes).

### Ce qui nous distingue

Aucun jeu de train Roblox connu ne repose sur **une créature géante qui enjambe le wagon** (les concurrents sont *Hell Rails: The Scary Train* — passagers inquiétants —, *Dead Rails* — survie et action, zombies —, *The Horror Train*, *Train Eater*, *the endless subway*). Cette silhouette est notre identité : elle doit se reconnaître en une seconde sur une miniature ou un TikTok.

---

## 2. Déroulé d'une partie — Validé

**Durée visée : 12 à 15 minutes** (§8). **Environ 2 minutes maximum avant de jouer**, raccourcies dès la 2ᵉ partie.

| Étape | Durée indicative | Contenu |
|---|---|---|
| 1. Quai (salle d'attente) | variable | La station LAST STOP sert de **salle d'attente**. **S'asseoir sur un banc = « je suis prêt »**. **Minimum 2 joueurs** pour lancer une partie. Un joueur qui arrive pendant une partie **attend sur le quai** le prochain train. |
| 2. Embarquement et départ | ~30 s | Le train arrive, les joueurs montent et **s'assoient avant le départ**. Réutilise la machine à états du voyage et les portes existantes. |
| 3. Trajet tutoriel | **20 à 30 s jouables** (raccourci dès la 2ᵉ partie) | Annonce déformée ; **coups qui se déplacent sur le toit, du wagon B vers le wagon A** : les joueurs apprennent la présence du monstre avant de le voir (idée d'Abderrahim, reprise de l'ancienne Phase 6). |
| 4. Tunnel puis pont | quelques secondes | **Lumière coupée dans le tunnel** (masque l'échange quai → pont, voir §3). À la sortie, sur le pont : BOUM, le monstre atterrit, les wagons se détachent. |
| 5. Survie et réparation | ~11 min (compte à rebours du train) | Le cœur du jeu (§4 à §6). |
| 6. Fin | ~30 s | Cinématique de victoire ou de collision, résultats, nouvelle partie (un nouveau train arrive au quai). |

> Référence : DOORS démarre dans un hall d'ascenseurs (groupes de 1 à 4 joueurs) et une courte scène d'ascenseur fait la transition. Notre banc joue le rôle de l'ascenseur, et notre trajet celui de la descente, avec en plus l'apprentissage du monstre.

---

## 3. Du quai au pont (idées de Valentin et d'Abderrahim) — Validé

### Ce que vivent les joueurs
1. Plan de face sur les joueurs qui entrent ; ils s'assoient sur les bancs ; le train démarre.
2. **Trajet jouable** (20 à 30 s) : annonce déformée, coups qui se déplacent sur le toit du wagon B vers le wagon A.
3. Le train entre dans un **tunnel** : la lumière se coupe.
4. À la sortie du tunnel, sur un **pont au-dessus d'un ravin** : un gros **BOUM** sur le toit, tout tremble. Les joueurs regardent par la fenêtre : de **grandes pattes noires** descendent dans le vide. C'est le monstre du wagon.
5. Les wagons A et B **se détachent** du reste du train, ralentissent, des **sirènes d'alarme** se déclenchent de tous les côtés, puis ils s'arrêtent au milieu du pont, écartés. Le but : **faire redémarrer le train**.

L'ordre a changé par rapport à la première version : **le BOUM vient d'abord et provoque le détachement** (c'est le monstre qui arrache les wagons).

Règles : partie non jouable (cinématique) de **moins de 60 s**, **passable dès la 2ᵉ partie**, aucun flash agressif (règles d'accessibilité de `CLAUDE.md`).

### Ce qui se passe dans le moteur (train fixe, `CLAUDE.md` §8)
- **Le quai et le pont occupent la même zone autour du train**, qui ne bouge jamais. On ne les voit jamais en même temps.
- Pendant le trajet, le **décor défile** autour du train (effet côté joueur).
- **Pendant la coupure de lumière du tunnel**, le jeu retire le quai et pose le pont, et **décale le wagon B** de quelques mètres en déplaçant avec lui les joueurs qui sont dedans.
- À valider techniquement par la conversation « Systèmes de jeu » (test à plusieurs joueurs).

---

## 4. Le terrain : le pont — Validé

- Les deux wagons sont immobilisés **au milieu d'un viaduc**, au-dessus d'un ravin plongé dans la brume.
- **Wagon A, à l'avant** (celui où les joueurs démarrent) : poste de commande — frein, électricité, radio, indices.
- **Wagon B, à l'arrière**, **du côté où arrive le train** : contient ce qu'il faut pour s'en sortir (§6). Aller chercher les pièces, c'est marcher vers le danger.
- **La seule zone extérieure** : la voie entre les deux wagons. Répartition visée : ~80 % du temps à l'intérieur, ~20 % en traversées.
- **Écart entre les wagons : court, environ 20 à 30 studs** (quelques secondes de course à la vitesse par défaut de 16 studs/s). **La durée d'une traversée (10 à 20 s) vient de l'attente** (guetter le balayage du monstre, contourner les débris, se figer), pas de la distance. Le wagon B reste visible depuis le wagon A. *À confirmer avec le §3 de la réponse de l'assistant d'Abderrahim (« incohérence de distance »).*
- **Aucune chute possible dans le ravin** : garde-corps, **pattes du monstre posées sur les côtés** et **débris** ferment les bords. Le danger d'une traversée vient uniquement du regard du monstre.
- Aux extrémités, la voie se perd dans une brume épaisse : **filet de sécurité annoncé** (« ne quittez pas la zone éclairée »).
- **Murs invisibles uniquement** comme dernier filet technique aux bords de la carte (anti-exploit), jamais comme limite principale.
- **Plus tard** : variante « tranchée » (voie au fond d'un passage creusé entre deux parois de roche, monstre qui longe la paroi) comme événement d'une partie suivante.

> Écartés : le tunnel comme terrain de jeu (le monstre géant ne peut pas s'y percher ; il sert seulement de transition, §3), les murs invisibles comme limite principale, la mort automatique comme seule limite, les passages abîmés et la chute dans le ravin.

---

## 5. Le monstre : « le gardien du wagon » — Validé

Silhouette : immense, noire, longs membres, tête ronde aux yeux blancs. **Trop grand pour entrer dans un wagon.** Il ne lâche jamais les wagons : c'est son territoire.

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

- **Il reste sur les toits** dans la première version et frappe avec ses longs bras, qui atteignent toute la voie entre les deux wagons.
- **Planches limitées** : environ **3 ou 4 planches pour 8 fenêtres par wagon** (réglable). Les joueurs choisissent quelles fenêtres protéger.
- Une **lampe allumée** qui bouge derrière une fenêtre attire son regard (§6).

### Montée en puissance pendant une partie
| Moment | Comportement |
|---|---|
| Trajet tutoriel | Coups sur le toit, du wagon B vers le wagon A (on l'entend sans le voir) |
| Début | Atterrissage (BOUM), observe surtout |
| Milieu | Regarde plus souvent par les fenêtres, balayages plus fréquents |
| Fin du compte à rebours | Balayages plus rapides, frappe plus vite |
| Séquence finale | S'accroche au wagon qui part, dernière attaque (cinématique de fin) |

### Accessibilité
- **Sous-titres qui indiquent la direction** de chaque son du monstre (ex. « ⟵ pas sur le toit », « BOUM ⟶ »).
- **Vibration sur mobile** pour les chocs et les secousses.

### Plus tard
Secousses du wagon, bras passé par les fenêtres cassées, fenêtres qui cèdent, planches arrachées, **descente sur le pont pour poursuivre un joueur** (le wagon qu'il quitte est alors sans surveillance).

---

## 6. Objectif, victoire et défaite — Validé

### Victoire principale : faire repartir le wagon A et quitter le pont avant le train
1. **Comprendre la panne** : tableau de bord, carnet du conducteur et voyants du wagon A indiquent ce qui manque (ex. fusible, batterie de secours, manivelle du frein). **Tiré au hasard à chaque partie** parmi une liste de pannes.
2. **Récupérer les pièces dans le wagon B** : cachées, ou dans des **casiers à code** dont le code est donné par les indices du wagon A (l'équipe doit communiquer).
3. **Réparer dans le wagon A** : chaque réparation fait du bruit et attire le monstre ; les autres couvrent (fenêtres, lumière).
4. **Séquence finale** : desserrer le frein → le wagon repart, le monstre s'accroche, le wagon quitte le pont → **victoire**.

### Les pannes (Validé)
Chaque panne suit le même chemin : **un indice dans le wagon A → un objet dans le wagon B → une réparation dans le wagon A**. Au moins une traversée par panne.

| Panne | Indice (wagon A) | À trouver (wagon B) | Réparation (wagon A) | Ce qui la rend intéressante |
|---|---|---|---|---|
| **1. Fusibles grillés** | Le tableau électrique montre les emplacements morts et leur couleur | Les fusibles de la bonne couleur, dans une boîte qui contient aussi des fusibles inutiles | Insérer chaque fusible (maintien court) ; la lumière revient dans le wagon A | Il faut **bien lire l'indice** : un mauvais fusible ne marche pas, il faut retraverser |
| **2. Batterie de secours vide** | Voyant « batterie » sur le tableau de bord | La batterie, posée au sol | La brancher puis tourner la dynamo (maintien long, bruyant) | La batterie est **lourde** : porteur lent, mains prises, lampe inutilisable. Les autres **l'escortent** |
| **3. Frein bloqué** | Le carnet du conducteur donne le code d'un casier | La manivelle du frein, dans un **casier à code** | Tourner la manivelle (maintien long, très bruyant) | Il faut **communiquer** : un joueur lit le code dans le wagon A, un autre le tape dans le wagon B |

**Variété à chaque partie** : 1, 2 ou 3 pannes tirées selon le nombre de joueurs (§8) ; couleurs des fusibles et code du casier tirés au hasard ; objets placés sur des emplacements aléatoires du wagon B ; ordre des réparations libre.

### Le wagon B (Validé)
- **2 à 3 casiers à code** : l'un contient la manivelle, les autres un fragment d'histoire ou rien.
- **Une boîte de fusibles de rechange** (bonnes couleurs mélangées à de mauvaises).
- **La batterie de secours.**
- **Planches et plaques** pour condamner les fenêtres (à rapporter dans le wagon A : une raison de plus de traverser).
- **Fragments d'histoire** : notes de passagers, affiches, badge du conducteur.
- **Plongé dans le noir** (plus de courant) ; on y entend mieux le monstre sur le toit.

### Transport des objets (Validé)
**Un seul objet porté à la fois** (simple à comprendre et à programmer, multiplie les traversées). La lampe n'en fait pas partie (voir ci-dessous).

### Lampes (Validé)
- **Première version** : un **casier du conducteur** dans le wagon A contient **autant de lampes que de joueurs**.
- La lampe se **fixe à l'épaule** (mains libres) ; elle est **inutilisable pendant le transport de la batterie** (deux mains).
- **Allumer sa lampe rend visible** : un faisceau qui bouge derrière une fenêtre attire le regard du monstre. Choix permanent entre voir (wagon B dans le noir) et rester discret.
- **Plus tard** : boutique avant la partie, façon DOORS (voir §10).

### Anti-troll du départ (Validé)
1. **Maintenir le frein 3 s** pour confirmer. Si le joueur relâche avant la fin, le maintien **revient à zéro** (principe du « maintenir pour confirmer » : on vérifie l'intention, pas l'effort).
2. **Annonce dans les deux wagons** + **compte à rebours de 15 à 20 s** visible de tous (traversée la plus longue + marge), pour que les joueurs du wagon B puissent revenir. Valeur réglable.
3. **Pas d'annulation** une fois le compte à rebours lancé (première version) : sinon un troll peut annuler en boucle jusqu'à l'arrivée du train. Si les tests montrent un besoin, on ajoutera une annulation par vote.

### Réparations (Validé)
La progression d'une réparation est **conservée** quand le joueur lâche (il peut fuir le monstre puis revenir finir).

### Défaites
- Le train arrive avant le départ → **collision** (cinématique).
- Tous les joueurs sont morts **ou à terre en même temps** (plus personne ne peut relever).
- Un joueur absent du wagon A au départ est laissé sur le pont et **ne gagne pas**, même si l'équipe réussit.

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

> Écartés : barre de vie (demanderait des soins et des dégâts par attaque) ; porter le corps d'un joueur à terre jusqu'à un wagon (remplacé par le défibrillateur à transporter, plus simple à programmer) ; réserve de vies commune à l'équipe.

---

## 8. Joueurs, durée et équilibrage — Validé

### Nombre de joueurs
Jeu pensé pour **2 à 6 joueurs** (maximum 6). **Équilibrage initial pour 2 à 4**, puis réglage solo et 6 après tests.
La difficulté est fixée par le nombre de joueurs **au départ** de la partie :

| Joueurs au départ | Pannes à réparer | Agressivité du monstre | Fenêtres qui cèdent |
|---|---|---|---|
| 1 | 1 | faible | lentement |
| 2-3 | 2 | moyenne | normalement |
| 4-6 | 3 | élevée | vite |

**Joueurs qui quittent en cours de partie** : les **pannes restent** (déjà tirées et en cours), mais **l'agressivité du monstre est recalculée** selon le nombre de joueurs restants (pour éviter une défaite quasi certaine et sans faute de l'équipe).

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

### Ensuite
- Fragments d'histoire (peu coûteux, donnent envie de rejouer) — tôt.
- Équilibrage solo et 6 joueurs, aides en solo (volets, fusée, radio).
- Règles complètes du monstre (bras, fenêtres qui cèdent, planches, balayage, bruit).
- **Événements** qui changent les règles d'une partie à l'autre (autre panne, brouillard, monstre plus agressif, nouvelle entité, variante tranchée).

### Plus tard
- **Boutique avant la partie** (façon DOORS) : lampe améliorée, fusée éclairante, planches supplémentaires… Nécessite une **monnaie gagnée en jeu** (victoire, fragments d'histoire) et la **sauvegarde de la progression**. **Tout achat en Robux relève de la monétisation** : décision explicite d'un chef de projet obligatoire (`CLAUDE.md` §4).
- **Score et progression** (n'ont d'intérêt qu'avec une sauvegarde : monnaie, équipement, cosmétiques, classement).
- **Bonus « ré-attelage »** (ramener le wagon B et l'atteler) — techniquement lourd avec un train fixe.
- Annulation du départ par vote (si les tests montrent le besoin).
- **Fin alternative par radio** (faire freiner le train qui arrive, le rejoindre à pied).
- **Extérieur d'Abderrahim** : grand terrain de nuit, station BRUME-SUR-RAIL, entités du dehors, ressources (chapitre ou événement).
- Mode où un joueur incarne le monstre (asymétrique).

---

## 11. Questions ouvertes

1. **Incohérence de distance** signalée par l'assistant d'Abderrahim (§3 de sa réponse) : à confirmer (proposition au §4 : écart court, durée de traversée venant de l'attente).
2. Faisabilité technique de l'échange quai → pont et du décalage du wagon B pendant la coupure de lumière (§3) : à valider par la conversation « Systèmes de jeu ».
3. Découpage en phases de la première version jouable.
4. **Minimum 2 joueurs (§2) contre mode solo (§7, §8)** : avec un minimum de 2 joueurs, le palier « 1 joueur » et le relevé automatique en solo ne servent plus qu'aux parties où l'autre joueur part en cours de route. Garder un vrai mode solo (lancer seul) ou non ?
