# LAST STOP — Document de conception

> Mise à jour du 2 décembre 2026 (décisions sur le départ, la mort, l'équilibrage et la durée validées par Valentin et Abderrahim ; 3 décembre : pannes, wagon B, transport d'objets et lampes validés par Valentin). Décrit **le jeu** (ce qu'on construit et pourquoi).
> Les **règles de travail** de l'assistant sont dans [`CLAUDE.md`](../CLAUDE.md).
> Statut de chaque point : **Validé** (décidé par l'équipe), **Proposé** (à valider), **Plus tard** (hors première version).

---

## 1. Le concept en une phrase

Une équipe monte dans un train de nuit. Au milieu d'un pont, deux wagons se détachent et s'immobilisent. Une créature géante se pose dessus, trop grande pour entrer. Un autre train arrive sur la même voie : les joueurs ont une dizaine de minutes pour remettre leur wagon en marche et quitter le pont.

**Statut : Validé** (pont, deux wagons, monstre « gardien du wagon », victoire en 4 étapes).

### Ce qui nous distingue

Aucun jeu de train Roblox connu ne repose sur **une créature géante qui enjambe le wagon** (les concurrents sont *Hell Rails: The Scary Train* — passagers inquiétants —, *Dead Rails* — survie et action, zombies —, *The Horror Train*, *Train Eater*, *the endless subway*). Cette silhouette est notre identité : elle doit se reconnaître en une seconde sur une miniature ou un TikTok.

---

## 2. Déroulé d'une partie

**Durée visée : 12 à 15 minutes** (Proposé, voir §8).

| Étape | Durée indicative | Contenu |
|---|---|---|
| 1. Quai | ~30 s | Le train arrive à LAST STOP, les joueurs montent et s'assoient. Réutilise la machine à états du voyage et les portes existantes. |
| 2. Cinématique d'intro | < 60 s, **passable dès la 2ᵉ partie** | Voir §3. |
| 3. Survie et réparation | ~11 min (compte à rebours du train) | Le cœur du jeu (§4 à §6). |
| 4. Fin | ~30 s | Cinématique de victoire ou de collision, résultats, nouvelle partie (un nouveau train arrive au quai). |

---

## 3. Cinématique d'intro (idée de Valentin) — Validé

1. Plan de face sur les joueurs qui entrent ; ils s'assoient sur les bancs ; le train démarre.
2. Ellipse : vue dans le wagon, le train roule.
3. Le train s'engage sur un **pont au-dessus d'un ravin**. D'un coup, les wagons se détachent du reste du train, ralentissent, des **sirènes d'alarme** se déclenchent de tous les côtés, puis s'arrêtent au milieu du pont.
4. Un gros **BOUM** sur le toit. Les joueurs regardent par la fenêtre : de **grandes pattes noires** descendent dans le vide. C'est le monstre du wagon.
5. Les joueurs courent vers l'avant du wagon : **le jeu commence**.

Règles : moins de 60 s, passable après la première partie, aucun flash agressif (voir règles d'accessibilité de `CLAUDE.md`).

---

## 4. Le terrain : le pont — Validé

- Les deux wagons sont immobilisés **au milieu d'un viaduc**, au-dessus d'un ravin plongé dans la brume.
- **Wagon A** (celui où les joueurs démarrent) : poste de commande — frein, électricité, radio, indices.
- **Wagon B** (détaché quelques mètres plus loin) : contient ce qu'il faut pour s'en sortir — pièces, outils, batterie, casiers à code.
- **La seule zone extérieure** : les quelques mètres de voie entre les deux wagons (traversée de 10 à 20 s sous le regard du monstre). Répartition visée : ~80 % du temps à l'intérieur, ~20 % en traversées.
- **Limites du terrain** :
  - des **garde-corps** sur presque tout le pont ;
  - quelques **passages abîmés**, uniquement entre les deux wagons, là où le danger est voulu et visible ;
  - le monstre peut **arracher des morceaux de garde-corps** au fil de la partie ;
  - aux extrémités, la voie se perd dans une brume épaisse : **filet de sécurité annoncé** (« ne quittez pas la zone éclairée ») ;
  - **murs invisibles uniquement** comme dernier filet technique aux bords de la carte (anti-exploit), jamais comme limite principale.
- **Plus tard** : variante « tranchée » (voie au fond d'un passage creusé entre deux parois de roche, monstre qui longe la paroi) comme événement d'une partie suivante.

> Écarté : le tunnel (le monstre géant ne peut pas s'y percher), les murs invisibles comme limite principale, la mort automatique comme seule limite.

---

## 5. Le monstre : « le gardien du wagon » — Validé (règles détaillées : Proposé)

Silhouette : immense, noire, longs membres, tête ronde aux yeux blancs. **Trop grand pour entrer dans un wagon.** Il ne lâche jamais les wagons : c'est son territoire.

### Ses règles (lisibles, apprenables)
| Comportement | Signal pour les joueurs | Bonne réaction |
|---|---|---|
| Saute d'un toit à l'autre (un seul wagon surveillé à la fois) | Choc sourd, pas qui se déplacent sur le toit | L'écouter pour savoir où il est |
| Regarde par une fenêtre ; son œil éclaire l'intérieur | Faisceau lumineux qui entre par la vitre | Ne pas bouger dans le faisceau, se cacher, éteindre la lumière |
| Secoue le wagon | Grondement + secousse (légère, désactivable) | Se tenir ; on lâche ce qu'on porte si on tombe |
| Passe un bras par une fenêtre cassée | Vitre qui se fissure avant de céder | Condamner les fenêtres (planches, plaques) |
| Réagit au bruit (réparations, chutes d'objets) | Il se tourne vers la source | Se couvrir mutuellement pendant les réparations |
| Balaie le pont du regard depuis le toit | Faisceau qui tourne comme un phare | Traverser entre deux balayages |
| Repère un joueur dehors : descend le poursuivre | Rugissement, il quitte le toit | Fuir ; le wagon qu'il quitte est sans surveillance |

### Montée en puissance pendant une partie
| Moment | Comportement |
|---|---|
| Début | Atterrissage (cinématique), observe surtout |
| Milieu | Regarde plus souvent par les fenêtres, premières vitres cassées |
| Fin du compte à rebours | Secoue en continu, bras par les ouvertures, balayage plus rapide |
| Séquence finale | S'accroche au wagon qui part, dernière attaque (cinématique de fin) |

Il ne tue pas d'un coup : il **met à terre** (voir §7).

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
1. **À terre** : un coup du monstre met le joueur au sol. Un coéquipier le **relève sur place en maintenant une touche** quelques secondes, **partout** (dans un wagon comme sur le pont). Sans aide en 30 s, ou deuxième coup pendant qu'il est à terre → **mort**. Un joueur peut être mis à terre et relevé **plusieurs fois** par partie.
2. **Défibrillateur** (idée de Valentin) : un **objet unique posé dans le wagon A**. N'importe quel joueur vivant peut le prendre et **l'apporter jusqu'au corps** pour réanimer le joueur mort, qui **se relève là où il est tombé**.
   - Chaque joueur ne peut être réanimé au défibrillateur **qu'une seule fois** par partie.
   - Possible seulement **jusqu'à la mi-partie** (tant que le compte à rebours du train n'est pas passé sous la moitié).
   - Le défibrillateur **ne fait pas de bruit** (il n'attire pas le monstre).
3. **Mort définitive** (après la mi-partie, ou défibrillateur déjà utilisé pour ce joueur) : **spectateur** jusqu'à la fin de la partie.

**Solo** : personne ne peut relever le joueur, donc **un relevé automatique** au bout de 10 s, **une fois par partie**.

> Écartés : porter le corps d'un joueur à terre jusqu'à un wagon (remplacé par le défibrillateur à transporter, plus simple à programmer) ; réserve de vies commune à l'équipe.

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

1. Comment se passe la transition quai → pont avec l'architecture « train fixe, décor qui défile » (le pont peut-il occuper le « slot » de station) ? Comment séparer physiquement le wagon B du wagon A ?
2. Que devient l'ancienne Phase 6 (« panne dans le tunnel », station B) : abandonnée, ou réutilisée comme montée de tension avant le détachement ?
3. Les 11 décisions du document « Idées LAST STOP » d'Abderrahim à reporter ici.
4. Règles détaillées du monstre (§5, encore au stade Proposé).
