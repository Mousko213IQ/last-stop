# Monstre 02 — gabarit proposé

15 décembre 2026 · Valentin · Décor et ambiance · Étape 2 validée pour le prototype après contrôle des calculs.

## Prototype Blender de l’étape 3

[Modèle](../assets/entities/monster-02/monster-02.blend) · [Générateur](../assets/entities/monster-02/monster-02.py) · [Présentation](../assets/entities/monster-02/monster-02-portrait.png) · [Vue intérieure](../assets/entities/monster-02/monster-02-window.png)

Le fichier conserve la pose de regard à la vitre centrale, phares dirigés vers l’intérieur. Seul le rendu de présentation tourne les phares vers le spectateur. Une unité Blender vaut un stud. La collection `monster-02` contient 10 220 triangles. Masquer `studio-reference-only` pour isoler la créature. Le wagon simplifié sert à vérifier les proportions.

Contrôle après réouverture sous Blender 5.3. Les deux pieds touchent le toit du gabarit à X = ±11, à 6,5 de l’axe côté opposé au regard. Aucun autre contact détecté avec le wagon. Aucun maillage isolé. Le cou mesure 24 le long de sa ligne centrale jusqu’au centre de la tête. Les longueurs des segments sont contrôlées entre les centres des articulations. Pose statique uniquement, sans test de saut ni de frappe.

[Concept](../assets/references/monster-02-concept.png) · [Anatomie validée](../assets/references/monster-02-turnaround.png) · [Coupe et saut](../assets/references/monster-02-dimensions.svg)

## Étape 4 — manipulation du squelette V2

[Fichier articulé](../assets/entities/monster-02/v2/monster-02-rig.blend) · [Pose de contrôle](../assets/entities/monster-02/v2/monster-02-rig-pose.png) · [Script](../assets/entities/monster-02/monster-02-rig.py)

Le fichier s’ouvre en mode Pose dans Blender 5.3. La V2 statique reste indépendante. Le squelette utilise 38 os de déformation et 11 commandes ou auxiliaires. Les 4 960 sommets ont un poids total de 1 chacun.

- Déplacer `root` pour emmener toute la créature. Déplacer `body` pour abaisser le tronc en gardant les appuis dans la limite de portée des membres.
- Déplacer ou tourner `wrist-ik-l/r` et `foot-ik-l/r`. Les guides `elbow-guide` et `knee-guide` orientent la flexion. Les membres gardent leur longueur.
- Tourner `neck-00` à `neck-07`, puis `head`. Les câbles suivent le cou. Les deux phares suivent la tête.
- Tourner chaque paire `digit` et `tip` pour fermer un doigt. Les orteils suivent le pied.

Pour reconstruire depuis la racine du dépôt avec Blender dans le PATH, exécuter `blender -b --factory-startup assets/entities/monster-02/v2/monster-02.blend --python-exit-code 1 -P assets/entities/monster-02/monster-02-rig.py`. Cette commande régénère le fichier articulé et son rendu. Conserver les changements manuels dans une copie.

Le rendu montre une pose temporaire après sauvegarde. Aucun mouvement enregistré. Les essais fixes ne valident ni la marche ni le saut ni le transfert dans Studio.

## Étape 5 — démonstration animée dans Blender

Ouvrir [monster-02-motion.blend](../assets/entities/monster-02/v2/monster-02-motion.blend) et lancer la lecture avec **Espace** dans la vue 3D. Le fichier du squelette reste disponible sans animation. Le [film de présentation](../assets/entities/monster-02/v2/monster-02-motion.mp4) montre les éclairages du rendu. La vue solide de Blender est plus simple.

| Images à 30 i/s | Séquence |
|---|---|
| 1 à 130 | Observation du flanc et passage dans le wagon à l’image 61. La tête descend, s’incline et remonte. |
| 131 à 250 | Marche sur le toit sur 10 studs avec alternance des appuis. Une coupe sépare les deux poses de départ. |
| 251 à 360 | Flexion, impulsion à 273, sommet à 294, contact à 315 et amortissement sur le deuxième wagon. |

Le montage dure 12 secondes, sans son. Une seule action Blender contient les trois études. La coupe à 131 repositionne le corps dans l’axe du toit. Il faudra encore créer le raccord jouable entre ces poses. Le saut suit le déplacement du pivot dans le script, sans simulation de physique. Les appuis et les caméras restent propres au gabarit. Aucun fichier n’a été importé dans Roblox.

### Variante de marche à grands pas

Valentin souhaite des pas plus longs et plus lourds. Le [fichier de la variante](../assets/entities/monster-02/v2/monster-02-heavy.blend) s’ouvre sur la marche à l’image 131. [Extrait de quatre secondes](../assets/entities/monster-02/v2/monster-02-walk.mp4) · [Montage complet](../assets/entities/monster-02/v2/monster-02-heavy.mp4).

La variante conserve la durée de la marche. Chaque membre avance deux fois de 6 studs au lieu de quatre fois de 2,5. Le déplacement total du corps sur le toit passe donc de 10 à 12 studs dans cette étude Blender. Les pieds arrière touchent le toit trois images avant les mains opposées. Le tronc descend de 1,72 stud sous sa position neutre, puis la tête suit avec trois images de retard. Le cadrage latéral permet de voir le déplacement par rapport au toit.

Après réouverture, les quatre points de contrôle restent fixes pendant les phases d’appui à 0,001 stud près. Le point de départ du saut reste identique. Les paramètres du jeu restent inchangés.

### Variante agrandie et prises latérales

[Scène animée](../assets/entities/monster-02/v2/monster-02-grip.blend) · [Film](../assets/entities/monster-02/v2/monster-02-grip.mp4) · [Saut au ralenti](../assets/entities/monster-02/v2/monster-02-grip-slow.mp4)

Étude demandée par Valentin le 15 décembre, à valider. L’échelle de présentation est de 118 % pour le monstre seul. Le maillage et le squelette V2 d’origine sont conservés. Les mains crochètent le rebord inférieur, les orteils arrière prennent appui sur le haut de l’encadrement. Les prises alternent le long des fenêtres. La longueur des pas dépend de leur espacement.

| Images | Mouvement sur le gabarit |
|---|---|
| 1 à 106 | La créature se décale sur le flanc et inspecte la vitre voisine de la main. Vue intérieure à partir de 67. |
| 107 à 203 | Marche sur les flancs. Les deux mains se déplacent de 8,5 studs chacune et les pattes arrière de 17 studs chacune. |
| 204 à 231 | Recul puis poussée. La caisse du wagon B s’enfonce, bascule et revient avec un rebond amorti. |
| 232 à 274 | Vol en 42 intervalles à 30 images/s. Le corps s’étire et bascule, les pattes arrière se replient, les mains anticipent le contact. |
| 274 à 336 | Les mains se fixent au wagon A à 274 et les pieds à 282. La caisse reçoit l’impact, puis le mouvement s’amortit. |

Les centres des wagons restent distants de 164,32 studs au repos. Dans cet essai, le pivot avance de 5 studs pendant l’impulsion et termine les 5 derniers studs après le contact. La portion libre couvre donc 154,32 studs horizontalement. Sa vitesse horizontale reste constante pendant le vol, avec une élévation parabolique de 30 studs. L’accélération de départ, le freinage, le mouvement des membres et les suspensions sont animés dans Blender.

Le déplacement vertical maximal au centre des caisses est de 0,95 stud au départ et 1,12 à l’arrivée. Roues et rails restent fixes. La suspension est une proposition visuelle. Avant une intégration, il faudra réconcilier la pose avec les repères du serveur, les zones du regard et la position des joueurs. Aucune modification du jeu, de la caméra en jeu ou des collisions.

Pour reconstruire la variante seule, lancer depuis la racine du dépôt les commandes suivantes. Le premier script accepte aussi les options `-- --render` pour le film à vitesse normale et `-- --render --optix` sur matériel compatible.

```powershell
blender -b --factory-startup assets/entities/monster-02/v2/monster-02-rig.blend --python-exit-code 1 -P assets/entities/monster-02/monster-02-grip.py
blender -b --factory-startup assets/entities/monster-02/v2/monster-02-grip.blend --python-exit-code 1 -P assets/entities/monster-02/check-grip.py
blender -b --factory-startup assets/entities/monster-02/v2/monster-02-grip.blend --python-exit-code 1 -P assets/entities/monster-02/grip-replay.py -- --render
```

Les tests de contact suivent une griffe de chaque membre par rapport à la caisse mobile. Le contrôle de pénétration teste les sommets contre des volumes simplifiés, sans couvrir les auto-intersections ni les positions intermédiaires entre images.

### Reproduction du premier montage et de la marche lourde

Depuis la racine du dépôt, avec Blender 5.3 accessible dans le PATH, la première commande reconstruit le fichier animé et la vidéo. Conserver les retouches manuelles dans une copie. La seconde relit la scène sauvegardée et contrôle le format vidéo.

```powershell
blender -b --factory-startup assets/entities/monster-02/v2/monster-02-rig.blend --python-exit-code 1 -P assets/entities/monster-02/monster-02-motion.py -- --render
blender -b --factory-startup assets/entities/monster-02/v2/monster-02-motion.blend --python-exit-code 1 -P assets/entities/monster-02/check-motion.py -- --movie
```

Pour régénérer le montage avec les grands pas, ajouter `--heavy` après `--render` et passer `monster-02-heavy.blend` à la commande de vérification. Pour reproduire l’extrait seul, rendre les images 131 à 250 dans un fichier distinct.

Le contrôle des 360 images vérifie les caméras, le saut et les cibles des poignets et chevilles (erreur maximale observée inférieure à 0,00003 stud). Il compare aussi les sommets aux volumes simplifiés des caisses, du sol et des aérations. Il ne couvre ni les auto-intersections ni les positions intermédiaires entre images.

## Mesures dans LAST STOP

Lecture en mode Édition de la place cloud 137362623389121. Toutes les cotes sont en studs. Comme dans `BridgeService`, X suit la voie vers l’autre wagon, Z traverse le wagon et Y vaut zéro sur le plancher. Les cotes des copies sont déduites des originaux et des repères du pont.

| Élément | Cote |
|---|---|
| Plancher des deux wagons | 64 × 24. Centre décalé de +0,06 en X par rapport au centre de l’enveloppe |
| Enveloppe complète X × Y × Z | 64,32 × 17,10 × 25,20 |
| Toit central | 64 × 17, surface à Y = 11,60. Feu d’antenne à 14,90 au plus haut |
| Vitres par flanc | 5 centres à X ≈ −25,44 / −8,44 / 0,06 / 8,56 / 25,56, Y = 6, Z = ±11,50 |
| Ouverture visuelle | Vitres de 6 × 5 au milieu et 7 × 5 aux extrémités, Y de 3,50 à 8,50 |
| Pont après chantier 6 | Largeur 40, garde-corps à Z = ±19,50. Tablier à Y = −3,50, ballast à −3,00 et dessus des rails à −2,20. Rails centrés à Z = ±3,60 |

Le plancher est à Y = 123,50 dans Studio. Le gabarit `monster-02-bridge.blend` prend le centre du plancher B comme origine, avec Z vertical dans Blender. Les centres des planchers sont espacés de 164,32 studs. Les 100 studs entre enveloppes donnent 100,32 entre seuils et 81,32 entre pieds des rampes. Chaque ouverture mesure 6 × 8,5. Chaque rampe descend de 3 sur 9,5 studs horizontaux.

La variante du 16 décembre conserve le mouvement de la V2 avec les cibles des membres recalculées sur des caisses fixes. Les passages reprennent les 84 pièces par accès de `BridgeService.addPassage`. Le reste du wagon et les garde-corps restent simplifiés. Le contrôle image par image porte sur les enveloppes des caisses et les maillages du pont et des accès. Le point bas du monstre reste à +3,60 au-dessus du plancher pendant cette séquence. La portée des futures frappes au sol et les collisions en jeu restent à tester.

## Cotes proposées pour le modèle à quatre membres

| Élément | Dimension | Raison |
|---|---|---|
| Tête et phares | Sphère Ø 5, deux phares Ø 1,1 espacés de 2,4 entre centres | Reprendre les dimensions actuelles de `MonsterRig` |
| Cou | 24 de longueur développée, diamètre de 2,4 à 1,6 | Garder une arche même lorsque la tête descend vers une vitre |
| Tronc | 12 entre épaules et bassin, 7 entre épaules, épaisseur centrale 2 | Préserver le corps fin et la largeur d’épaules existante |
| Bras | 16 + 14 jusqu’au poignet, doigts de 4 au maximum | Garder les 30 de portée visuelle du point de main. Les doigts ne modifient pas la détection |
| Pattes arrière | 12 + 10 + 6, appui de 2 × 2 par pied | Permettre le repli des segments pour prendre appui sur le toit |

Le modèle provisoire anime quatre pattes en plus des deux bras. La planche validée en montre deux en plus des bras. Conserver les deux bras et les deux pattes arrière. Le futur affichage devra remplacer la logique des quatre pieds provisoires. Ne pas déplacer le regard ni les cibles du serveur pour adapter la silhouette.

## Contrôles de faisabilité

- **Appuis.** Sur chacun des deux wagons, 10 carrés de 2 × 2 centrés en X = −22, −11, 0, 11, 22 et Z = ±6,5. Grille de 5 × 5 rayons verticaux par carré, pas de 0,5. Les 500 rayons ont rencontré `Toit_Centre` à 11,60. Pour le départ et la réception, essayer les deux pieds à X = −11, Z = ±6,5 et les mains à X = 11, Z = ±6,5 dans le sens du saut. Inverser les X à la réception dans le repère du wagon cible. Ces points échantillonnés ne garantissent pas le dégagement des membres en mouvement.
- **Fenêtres.** Pour les 20 vitres, `MonsterPose` place le pivot à Y = 18,5, Z = ±7 et la tête à Y = 10, Z = ±19,5. Distance directe de 15,12 entre les repères. Le cou de 24 laisse environ 8,88 pour la courbure si sa base est au pivot. L’axe fixe traverse le plan de la vitre à Y = 10 − 8 × 7 / 18 ≈ 6,89. Il reste 1,61 sous le haut de la vitre. Calcul de l’axe central uniquement.
- **Cou replié.** Au repos et en saut, la distance entre les deux repères tombe à 3,16 (3 devant, 1 au-dessus). En balayage elle vaut 6,02 (4 devant, 4,5 au-dessus). Prévoir un cou à plusieurs articulations qui se replie en S. Vérifier les intersections avec le tronc et les câbles avant de figer les longueurs.
- **Saut.** Les repères X du pont valent 2917,84 et 3082,16. Le vide entre enveloppes vaut 164,32 − 64,32 = 100. Le pivot parcourt 164,32 horizontalement en 1,4 s, soit 117,37 studs/s à vitesse de jeu normale. Pour une progression u de 0 à 1, Y = 18,5 + 120u(1 − u). À 0,7 s, le pivot est à 48,5 au-dessus du plancher. Les mains doivent quitter les bords et les pieds se replier dès l’impulsion. Le trajet est piloté par le script.
- **Frappe.** Le point de main provisoire est plafonné à 30 depuis l’épaule. Un bras rigide de cette taille ne peut pas couvrir seul les 100 studs de voie. La portée du faisceau de 130 n’est pas une longueur de bras. La représentation des frappes lointaines reste à examiner avec les systèmes de jeu avant l’intégration.

Sources internes lues dans Studio le 15 décembre 2026 — `BridgeService`, `RepairDefinitions`, `MonsterDefinitions`, `MonsterPose`, `MonsterRig`, `MonsterService`. Aucune modification du jeu, aucun essai en Play. Reste à vérifier sur un squelette les appuis, les transitions, la trajectoire des doigts et la visibilité depuis le wagon.
