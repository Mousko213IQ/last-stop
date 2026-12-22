# Le Veilleur, complice de la Faucheuse

**En une phrase** : il avance quand personne ne le regarde ; s'il t'attrape, il ne te blesse pas, il te livre à la Faucheuse. Rôle et détection par la caméra validés par Valentin le 22 décembre. Modèle : [V2.1](../../assets/entities/veilleur/v2.1/README.md).

| Point | Règle |
|---|---|
| Où | Un seul wagon à la fois, jamais sur le pont |
| Quand | Après la première traversée, jamais pendant un répit de la Faucheuse |
| Signal | Gouttes, puis silhouette au bout du wagon, une main sur un siège |
| Parade | Un seul joueur qui le regarde le fige ; ou quitter le wagon |
| Marche | 3,42 studs/s ; avance et animation se figent et reprennent ensemble |
| Cible | Le joueur debout le plus proche. Jamais un joueur à terre, ni celui qui le relève |
| Saisie | 3 s : lampe éteinte, objet lâché, réparation interrompue, progression gardée |
| Libération | Seul après 3 s, ou dès qu'un coéquipier le regarde |
| Conséquence | Bruit qui attire la Faucheuse vers ce wagon pour sa prochaine action |
| Départ | Après une saisie, ou après assez de regard cumulé ; il disparaît hors de vue |

| Joueurs | Visites par partie | Regard cumulé pour le faire partir |
|---|---|---|
| 1 | 1 | 3 s |
| 2-3 | 2 | 8 s |
| 4-6 | 3 | 12 s |

**Avec la Faucheuse** : il se fige quand elle regarde dans son wagon. Elle ne frappe pas un joueur tenu, ni dans les 4 s suivantes. Le déplacement dû à la saisie ne compte pas comme un mouvement du joueur.

**Regard (`Look`)** : le client envoie seulement les changements « je le regarde / je ne le regarde plus », vers le centre de l'écran. Le serveur vérifie wagon, distance, obstacles et fréquence, avec une tolérance de 0,3 s. Pas de saisie si un regard vient d'arriver. Un tricheur ne peut que le figer.

**À savoir** : dans Blender, il ne se passe qu'environ 1,2 s entre le contact et le relâchement. Prolonger la pose tenue.
