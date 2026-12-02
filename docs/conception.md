# LAST STOP — Document de conception

> Mise à jour du 2 décembre 2026. Décrit **le jeu** (ce qu'on construit et pourquoi).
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

### Anti-troll (Validé)
Desserrer le frein = **action longue à maintenir**, suivie d'une **annonce dans les deux wagons** et d'un **compte à rebours de 10 s** visible de tous, pour que les joueurs du wagon B puissent revenir.

### Défaites
- Le train arrive avant le départ → **collision** (cinématique).
- Tous les joueurs sont morts.
- Un joueur absent du wagon A au départ est laissé sur le pont et **ne gagne pas**, même si l'équipe réussit.

### Note technique (Abderrahim)
La séquence finale n'a **pas besoin de faire réellement rouler le wagon** : le serveur vérifie qui est à bord, puis une cinématique joue le départ. Cohérent avec la décision « train fixe » (`CLAUDE.md` §8) et évite le problème des joueurs non entraînés par un modèle qui bouge (mesuré en Phase 0).

---

## 7. Mort et réanimation — Proposé

Inspiré de DOORS (idée de Valentin) :
1. **À terre** : un coup du monstre met le joueur au sol. Un coéquipier le **relève en maintenant une touche** quelques secondes. Sans aide en 30 s, ou deuxième coup → mort.
2. **Réanimation jusqu'à la mi-partie** : tant que le compte à rebours n'est pas passé sous la moitié, un mort peut être ramené au **défibrillateur du wagon A**, **une fois par joueur**.
3. **Mort définitive** après la mi-partie : **spectateur** jusqu'à la fin (au plus quelques minutes grâce à la durée courte).

---

## 8. Joueurs, durée et équilibrage — Proposé

### Nombre de joueurs
Jeu pensé pour **2 à 6 joueurs** (maximum 6). Équilibrage initial pour 2 à 4, puis réglage solo et 6 après tests.

| Joueurs au départ | Pannes à réparer | Agressivité du monstre | Fenêtres qui cèdent |
|---|---|---|---|
| 1 | 1 | faible | lentement |
| 2-3 | 2 | moyenne | normalement |
| 4-6 | 3 | élevée | vite |

**Aides en solo** : volets métalliques qui se referment seuls après un délai ; **fusée éclairante** qui fait fuir le monstre une fois par partie ; la radio donne plus d'indices.

### Durée : 12 à 15 minutes par partie
- Sur Roblox, les joueurs de passage partent en moins de 2 min ; les joueurs réguliers restent ~37 min par session (GameAnalytics, 2025). Les 5 % de meilleurs jeux tournent autour de 30 min par session.
- Jeux comparables : Dead Rails 10-20 min par partie (mode court 15-25 min), DOORS 15-30 min par partie.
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

## 10. Feuille de route du contenu — Proposé (à valider par le chef de projet)

### Première version jouable
Un pont, deux wagons, un monstre au comportement simple (saute de toit en toit, regarde par les fenêtres, attaque les joueurs dehors), **3 pannes possibles**, casiers à code, compte à rebours du train, cinématiques d'intro et de fin, à terre / réanimation / spectateur. **Pas de score ni de ré-attelage.**
Objectif : savoir si le jeu fait peur et donne envie de rejouer.

### Ensuite
- Fragments d'histoire (peu coûteux, donnent envie de rejouer) — tôt.
- Équilibrage solo et 6 joueurs.
- Règles complètes du monstre (bras, fenêtres qui cèdent, planches, balayage, bruit).
- **Événements** qui changent les règles d'une partie à l'autre (autre panne, brouillard, monstre plus agressif, nouvelle entité, variante tranchée).

### Plus tard
- **Score et progression** (n'ont d'intérêt qu'avec une sauvegarde : monnaie, équipement, cosmétiques, classement).
- **Bonus « ré-attelage »** (ramener le wagon B et l'atteler) — techniquement lourd avec un train fixe.
- **Fin alternative par radio** (faire freiner le train qui arrive, le rejoindre à pied).
- **Extérieur d'Abderrahim** : grand terrain de nuit, station BRUME-SUR-RAIL, entités du dehors, ressources (chapitre ou événement).
- Mode où un joueur incarne le monstre (asymétrique).

---

## 11. Questions ouvertes

1. Les règles de mort (§7), l'équilibrage (§8) et la durée sont-ils validés ?
2. Que contient exactement le wagon B, et quelles sont les 3 premières pannes ?
3. Comment se passe la transition quai → pont avec l'architecture « train fixe, décor qui défile » (le pont peut-il occuper le « slot » de station) ? Comment séparer physiquement le wagon B du wagon A ?
4. Que devient l'ancienne Phase 6 (« panne dans le tunnel », station B) : abandonnée, ou réutilisée comme montée de tension avant le détachement ?
5. Les 11 décisions du document « Idées LAST STOP » d'Abderrahim à reporter ici.
