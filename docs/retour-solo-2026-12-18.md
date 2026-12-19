# LAST STOP · Retour solo du 18 décembre 2026

## Trois attaques de la Faucheuse

Tests assistés sur le wagon B en Play solo. Inspection forcée de B3 et mouvement pendant le regard, saisie par la fenêtre. Balayage à x=2964 sur le pont, prise de main. Au centre, enroulement du fil noir puis projection. Arrivée à x=3000, z=±11, une chute par coup, relevé automatique solo observé après la première chute. Nouvelle tentative avec déplacement hors du point visé pendant la préparation, aucune capture ni chute. Suite de tests à 491/491 avec FaucheuseMotion_Test. Vérification visuelle de l'extraction et de la prise directe après correction du suivi de tête.

Les scripts sont dans Studio. Sauvegardes Solo164 dans ServerStorage.Backups. Restent à vérifier la synchronisation à deux joueurs, la réanimation après le lancer, les avatars de tailles différentes et le mobile. Voir [le fonctionnement des prises](../assets/entities/monster-02/README.md).

## Faucheuse, prise sur le wagon

MonsterClient positionne les mains sur le toit (135,10 en Y monde) et les quatre grandes pattes sur les rives au-dessus des fenêtres (132,20 en Y monde). Les appuis se déplacent lors des pas et du saut, une main se libère en attaque. FaucheuseSkin oriente les griffes vers le wagon et calcule chaque taille depuis MeshSize pour éviter une deuxième réduction lors du clonage. Corps noir et éclairage atténué. Aucun changement de vision ou de difficulté. Sauvegardes Solo163_Grip et Solo163_Claws.

## Faucheuse, quatrième passe visuelle

Le client anime la tête en roulis autour du regard, les épaules, les appuis décalés et quatre fils entre cou et sternum. Les paramètres de détection et d'attaque restent ceux de la troisième passe. La durée d'esquive de base en solo est de 1,95 seconde.

Deux rendus coexistent. Lire l'attribut Faucheuse du MonsterClient dans PlayerScripts. Native utilise les pièces locales et les volumes ellipsoïdaux. Blender V4.9 utilise les données de contre-regard.blend pour le crâne, les phares, la bouche, les côtes, les membres et les griffes. Le mouvement est calculé dans Studio, les cinématiques Blender restent séparées. FaucheuseGeometry contient les données produites par assets/entities/monster-02/export-studio.py et FaucheuseSkin reconstruit les maillages côté client.

Après activation de l’API par Valentin, essai en Play solo avec déplacement assisté et déclenchement du saut puis du balayage. Le client indique Blender V4.9, avec 23 MeshParts et tête de secours masquée. Déplacement du crâne de 164,32 studs. Pendant la séquence de frappe, déplacement maximal de 0,305 stud mesuré sur les sommets de la dentition. Aucun essai sur serveur publié. Les sauvegardes Solo160 sont dans ServerStorage.Backups.

## Troisième passe solo

Modifications Studio, sauvegardes Solo159_Avant et Solo159_Silhouette. 487 tests réussis. FootstepMix atténue uniquement la boucle Roblox de pas sur plastique observée au quai (volume 0,65 → 0,21, vitesse 1,85 → 1,18). Le signal de course pour l’IA reste inchangé.

Quatre abris sur le pont, dont deux piles réduites à environ 2,83 × 4,92 × 3,07 studs hors couvercle. C abaisse les hanches de 1,8 stud sur l’avatar testé. Depuis x=3002, les rayons vers la tête depuis x=3060 et 3090 passent debout et sont bloqués baissé. L’autre côté reste exposé.

Faucheuse en pièces locales, thorax aminci, cou courbé, articulations recalculées sur des points communs après transition. Le délai de frappe du palier 1 passe à 1,95 s avant modulation de fin de manche. Le balayage ciblé solo demande 2,4 s dehors et son délai de relance après passage passe à 15 s. Le directeur peut toujours décider d'autres attaques.

## Deuxième passe après essai du joueur

Modifications dans Studio, copies avant intervention sous ServerStorage.Backups.Solo158_*. La Faucheuse est une adaptation en pièces Roblox sur MonsterRig. Les yeux, la mâchoire, les deux rangées de dents, les griffes et les fils suivent les poses. Le rig Blender et ses trois cinématiques de capture restent à importer. Le délai de frappe du palier un passe de 2,2 à 1,65 s, avec la réduction de fin de manche existante.

Les limites du pont ont conservé leurs collisions. Des sièges et tôles remplacent les panneaux rayés aux extrémités. Aux deux piles de caisses, C abaisse le personnage à proximité, une nouvelle pression ou l'éloignement le relève. La protection est directionnelle. Le serveur regarde la tête et la racine, y compris à l'arrêt dehors. Avec l'avatar du test, la tête est descendue de 1,6 stud. Deux rayons côté A ont été bloqués, celui côté B est resté libre. La position basse utilise la hauteur des hanches, sans animation de jambes dédiée.

F prioritaire hors saisie de texte. Autonomie de 120 s allumée, quatre recharges partagées de 60 s au maximum, deux par wagon. Une pile est consommée immédiatement, l'excédent est perdu. En Play solo, arrêt et rallumage, recharge, arrêt à 0 % et refus de rallumage à vide contrôlés. Le défibrillateur a été posé à 0,45 stud devant le joueur et repris deux fois avec E après déplacement assisté. Revoir sur mobile, R6 et en coopération.

## Premier essai

Valentin, place 137362623389121 ouverte en v157. Partie gagnée en 2 à 3 minutes sur 11. Le parcours carnet, casier, poignée et bielle suffit. La compréhension est celle d’un développeur connaissant la carte. À vérifier auprès d’un nouveau joueur. Planche et interruptions fonctionnelles. Lumière satisfaisante. Peu de son, seul avertissement remarqué à cinq minutes. Peu de pression au milieu avant les deux dernières minutes. Essai de chute bloqué.

| Critère | Note sur 10 |
|---|---:|
| Ambiance | 5 |
| Peur et stress | 2 |
| Compréhension | 7,5 |
| Difficulté | 2 |
| Variété | 1 |
| Monstre | 3 |
| Interface | 5 |
| Envie de rejouer | 1 |

## Modifications Team Create à valider

Sauvegarde des quatre modules et des deux suites concernées dans ServerStorage.Backups.Solo157_AvantCorrectifs. Aucun changement de publication. Les scripts restent dans Studio.

- BridgeService ajoute les limites au démarrage. Deux barricades à 148 studs du centre, garde-corps rehaussés à 5,75 studs et collisions continues jusqu’à 25 studs au-dessus du tablier. Les deux itinéraires et les rampes restent disponibles. Tester les brèches visuelles et les angles à la course.
- RepairService pose une bande diagonale alternée. Boarded reste actif sur toute la baie. Planks_Test vérifie les deux propriétés.
- CarryService fixe le défibrillateur par son volume à la main droite, avec repli R6 puis racine. En Play, essai isolé de prise du modèle réel, soudure RightHand confirmée. Refaire en marchant avec avatar atypique et après lâcher.
- MonsterService limite à 8 s les pauses ordinaires en solo après le répit et réoriente la pose par défaut vers le passage. Si le joueur reste dehors 1,5 s et le monstre est perché depuis 1 s, un balayage annoncé peut démarrer. Les 10 s après le passage limitent cette relance ciblée, les autres décisions restent possibles. Le cône, les obstacles et la frappe gardent leurs règles. MonsterService_Test couvre la relance.

## Contrôles et suite

En Play avec déplacement assisté au centre, sans forcer le balayage, frappe observée puis retour debout après 10 s. Une deuxième chute a figé la manche. Contrôles par rayons à 12 studs au-dessus du tablier, limites à ±19 latéralement et ±147,5 longitudinalement. Refaire une partie naturelle, noter le premier danger et le délai pour rejoindre un abri. Vérifier la défaite et le retour au quai sans assistance.

Proposition pour le prochain essai de contenu, à valider après ce contrôle. Remplacer la bielle jaune parfois perchée près de la vitre par un coffre de maintenance fixé dans B. Le carnet de A indique le symbole du circuit à isoler. Dans B, actionner le coupe-circuit correspondant libère le coffre avec un bruit identifiable. Varier le symbole et la position. Mesurer la compréhension et le détour avant de modifier le chrono. Alternative rapide à comparer séparément, tirer une panne existante en solo.

Prévoir ensuite une passe audio sur le vent, les vibrations du tablier, l’approche du monstre et les avertissements radio. Vérifier les sous-titres, les indices de progression et la distinction entre faux bruit et attaque. Les modèles Blender validés et le QTE du Lest sont encore des prototypes hors jeu.

## Dernier contrôle

487/487 après mise à jour du test de planche et ajout du cas solo. Deuxième partie assistée avec passage dans A puis avatar immobile au centre. Balayage à environ 9,5 s après placement, chute à 17 s, nouveau balayage dès 25 s, relevé à 27 s, frappe en préparation à 30 s, défaite à 32,5 s et quai à 45,5 s. Chronométrage par échantillons de 0,5 s. La seconde alerte a donc commencé avant le relevé. Mesurer la possibilité de regagner un abri en conditions normales. Play arrêté et quatre modifications relues en mode Édition, version affichée 157. Aucun numéro de nouvelle sauvegarde cloud confirmé.
