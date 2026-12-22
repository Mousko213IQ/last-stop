# Le Lest, poids au bout du pont

**En une phrase** : trop près du garde-corps, il attrape ta cheville et te retient avant le passage de la Faucheuse. Lutte validée par Valentin le 22 décembre. Modèle : [V3](../../assets/entities/lest/v3/README.md), [essai jouable](../../assets/entities/lest/v3/qte.html).

| Point | Règle |
|---|---|
| Où | Garde-corps du pont, sur la lisse basse, jamais près d'une rampe ou d'un abri |
| Signal | Grincement de câble et crochet qui racle, puis masse sombre visible sur la lisse |
| Parade | Marcher à plus de 4 studs du garde-corps |
| Saisie | Le joueur ne peut plus avancer, garde sa vue, son objet et sa lampe |
| Lutte | Curseur sur une barre : réussir 2 fois dans la zone (32 % de la barre), environ 4 s au total |
| Commande | Espace sur PC, grand bouton sur téléphone |
| Coéquipier | Il peut le libérer tout de suite en maintenant une touche près de lui |
| Échec | Le Lest lâche après le balayage : le joueur a été exposé, la Faucheuse applique ses règles habituelles |

**Équité** : la saisie ne commence que si le prochain balayage laisse la durée complète de la lutte plus 2 s pour s'abriter. Jamais deux joueurs tenus à la fois. En solo, une seule saisie par partie ; 2 à 2-3 joueurs ; 3 à 4-6.

**Réseau (`Struggle`)** : le serveur fixe l'heure de départ et la vitesse du curseur, et juge chaque appui avec une petite tolérance de latence ; un seul appui compté par passage. Le client n'envoie jamais « réussi ».
