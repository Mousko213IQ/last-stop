# LAST STOP · Retour solo du 18 décembre 2026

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
