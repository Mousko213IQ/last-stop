# LAST STOP — monstre 02

**Version de référence pour les premiers essais · V4.9**

Validée par Valentin le 17 décembre 2026. Les trois prises sont intégrées dans Studio et testées en solo. Les variantes ci-dessous restent des études Blender.

### Réglages Studio du 19 décembre

En solo, le fil noir frappe 0,91 s après le repérage, contre 1,40 s pour les deux prises proches. En fin de partie, ces délais passent à 0,78 s et 1,20 s. Le fil se déploie sur les 13 dernières images de la préparation. La cible peut encore quitter le point visé.

Après un saut, la Faucheuse se pose à −12 studs du centre du toit et avance jusqu’à +4. Les griffes alternent leurs appuis pendant la marche et les approches vers le pont ou une fenêtre. La position atteinte est conservée à la pause.

## V4.9 — Deux variantes avant la prise

Deux maquettes muettes de 6 s, sans cible. Les prises de la V4.8 restent inchangées. Ces essais n’ajoutent aucune action dans Studio.

- [Balayage interrompu](v4/balayage-interrompu.mp4) · [Blender](v4/balayage-interrompu.blend). La tête s’incline pendant le freinage. Entre les images 74 et 117, le regard reste fixé au milieu des rails. Le cou se redresse avant la reprise dans le même sens. Rester derrière l’abri jusqu’au passage du faisceau. Le cône est un repère de maquette. En jeu, limiter la lumière comme la détection aux obstacles visibles.
- [Inspection oblique](v4/inspection-oblique.mp4) · [Blender](v4/inspection-oblique.blend). La tête pivote vers l’épaule avant de se décaler sur le côté. Le monstre regarde derrière le bord de la vitre puis se retire. Cette version utilise l’inclinaison comme signal, sans griffe supplémentaire. Tester uniquement aux fenêtres où un abri reste sûr sur toute la trajectoire.

### Choix des variantes à tester

[Simulation indépendante](simulation-variantes.py) à lancer avec `python simulation-variantes.py`. Elle reçoit une inspection prévue et sa progression dans la partie. Elle ne reçoit aucune position de joueur. Aucune variante pendant le premier quart. Sur le pont, autoriser l’arrêt dès 25 % si un abri a été vérifié. À la vitre, autoriser le contre-regard dès 50 % et l’inspection oblique dès 75 % si l’abri a été vérifié.

Essai initial à 35 % des inspections éligibles, avec au moins une inspection normale entre deux variantes. Quand les deux variantes de vitre sont possibles, éviter la dernière variante utilisée. Les répits et fenêtres condamnées annulent l’inspection. Le départ conserve sa séquence habituelle. Les seuils restent à régler après les tests à plusieurs.

Les 1 000 séquences de 40 événements synthétiques contrôlent ces garde-fous. Elles ne mesurent ni le taux de survie ni la difficulté réelle. Pour reproduire les rendus et vérifier les films, utiliser Blender 5.3 depuis ce dossier. Omettre `-- --optix` sans GPU compatible.

```sh
blender -b v4/monster-02-captures-black.blend --python-exit-code 1 -P comportements.py -- --optix
blender -b v4/monster-02-weight.blend --python-exit-code 1 -P comportements.py -- --optix
blender -b v4/balayage-interrompu.blend --python-exit-code 1 -P check-comportements.py
blender -b v4/inspection-oblique.blend --python-exit-code 1 -P check-comportements.py
```

## Essai sonore du scan

[Vue depuis le wagon, 6 secondes](v4/scan.mp4) · [Battements seuls](v4/coeur-scan.wav) · [Mix avec le souffle du wagon](v4/scan-mix.wav)

Le regard ralentit devant la vitre. Six battements doubles se rapprochent puis s’effacent lorsque la tête se détourne. En jeu, réserver cet effet au joueur près de la zone inspectée, même caché. Le son reste local et ne révèle personne au monstre. Le couper dès la mise à terre pour laisser la place au cœur de réanimation. Volume à écouter en jeu avec les bruits du train.

Pour recréer les deux pistes et le film dans Blender 5.3, lancer depuis ce dossier (retirer `-- --optix` sans GPU compatible).

```sh
blender -b v4/monster-02-weight.blend --python-exit-code 1 -P scan.py -- --optix
```

## Contre-regard dès la mi-partie

[Film de 9 secondes](v4/contre-regard.mp4) · [Scène avec son intégré](v4/contre-regard.blend) · [Battements seuls](v4/coeur-contre-regard.wav)

À partir de la mi-partie, chaque inspection de fenêtre peut se prolonger par un contre-regard. La variante peut revenir plusieurs fois pendant la seconde moitié. Pour les premiers tests, laisser au moins une inspection normale entre deux retours. Conserver les répits et ignorer les fenêtres condamnées.

Les deux yeux s’éteignent ensemble pendant 0,10 s à 2,63 puis 2,90 s, en plein scan face à la vitre. Aucun clic. Le joueur fait un pas de côté sous le regard. Vers 7 s, le monstre le repère et avance la tête en ouvrant la bouche. Les battements du joueur détecté passent progressivement à 150 par minute. Les autres joueurs proches gardent le rythme du scan. Sans détection, laisser les battements retomber.

La scène montre une détection. La règle actuelle permet de rester immobile à la fenêtre. [Variante à tester avec de vrais abris](../../../docs/essai-cachettes-et-pannes.md). Le signal et le faisceau restent à tester dans Studio.

```sh
blender -b v4/monster-02-weight.blend --python-exit-code 1 -P scan.py -- --optix --contre-regard
```

### Entités secondaires

En attente des essais de difficulté. Les futures entités devront constituer une menace pour les joueurs. Priorité aux tâches coopératives.

## V4.8 — Captures et mise à terre

Trois attaques principales validées par Valentin. [Film avec fil noir, 17 secondes](v4/monster-02-captures-black.mp4) · [Scène Blender](v4/monster-02-captures-black.blend) · [Aperçu](v4/fil-noir.png).

Ancienne version avec fil rouge · [Film](v4/monster-02-captures.mp4) · [Scène Blender](v4/monster-02-captures.blend)

Les trois plans illustrent une capture réussie avec un mannequin articulé. Le délai illustré entre le début de l’alerte et la saisie est de 1,8 s. Le joueur est libéré à l’image locale 105 et atteint le tablier à 138. Le mouvement des bras et des jambes accompagne le lancer. La [croix en fin de plan](v4/captures-0159.png) indique une mise à terre avec possibilité de réanimation.

| Début | Variante | Images de saisie, de lancer et de réception |
|---|---|---|
| 0 s | [Extraction par la fenêtre](v4/captures-0078.png), jambes repliées | 55, 105, 138 |
| 5,67 s | [Prise directe près de la rampe](v4/captures-0257.png) | 225, 275, 308 |
| 11,33 s | [Fil du poignet](v4/captures-0402.png), enroulement, traction et reprise à la main | 395, 445, 478 |

Le fil remplace l’allongement du bras de la V4.7. Le mannequin retombe à mi-distance entre les wagons, sur le côté du tablier, à 11 studs de l’axe. Les contrôles portent sur ce mannequin et le gabarit Blender. La zone doit encore être confrontée aux abris, aux débris et aux autres joueurs de la place réelle.

### Intégration dans Studio · 18 décembre

Les scripts Studio adaptent les courbes de `captures.py` aux coordonnées des wagons et de la cible. La visée conserve le temps d’esquive du palier. Une cible vue par la fenêtre est extraite par la baie. Sur le pont, la prise directe couvre un rayon horizontal de 22 studs autour du bord du wagon côté passage. Plus loin, le poignet projette le fil noir. Les images 55, 105 et 138 correspondent à la confirmation serveur, au lâcher et à la réception. Le joueur reste libre avant confirmation. La prise dure ensuite 83/30 s.

Le calcul partagé se trouve dans `ReplicatedStorage.Shared.FaucheuseMotion`. `MonsterService` vérifie le coup, pilote le déplacement et appelle `LifeService` une fois à la réception. Le client anime la main et le visage dans `MonsterClient`, le fil et les articulations du joueur dans `FaucheuseEffects`. Aucun changement de caméra imposé en partie. Les scripts de jeu restent dans Studio.

L'objet porté tombe au point de saisie. Le serveur cherche un emplacement libre à 11 studs de l'axe du pont, d'abord au centre puis sur les emplacements voisins. En l'absence de place ou si le personnage est déjà immobilisé, le coup normal s'applique sans lancer. Une fin de partie pendant la prise annule celle-ci et libère le personnage.

### Intention d’origine

Conserver les parades, les délais par palier et les conditions de réanimation existantes. Seul un coup confirmé par le serveur devrait lancer la capture. Appliquer une seule mise à terre, sans dégâts supplémentaires à la réception. Le point de chute le plus proche du milieu devrait être libre et accessible à un coéquipier. Il reste à arbitrer la durée d’immobilisation, le comportement si la partie se termine pendant le lancer, la position de l’objet lâché et le démarrage du compte à rebours. La caméra et la croix sont des repères de présentation. Aucun script de jeu modifié.

Pour reproduire les scènes depuis ce dossier sous Blender 5.3, retirer `-- --optix` pour le rendu CPU.

```sh
blender -b v4/monster-02-weight.blend --python-exit-code 1 -P captures.py
blender -b v4/monster-02-captures-black.blend --python-exit-code 1 -P render-threat.py -- --optix
blender -b v4/monster-02-captures-black.blend --python-exit-code 1 -P check-captures.py -- --movie
```

## V4.7 — Saut et études d’attaque

[Cycle complet](v4/monster-02-leap.mp4) · [Saut ralenti ×2,5](v4/monster-02-leap-slow.mp4) · [Scène du saut](v4/monster-02-leap.blend)

Le départ comprime la caisse B, puis ses suspensions se détendent. Les membres se replient avec un décalage entre les côtés. Les mains agrippent A à 274, les pieds à 282. Les roues restent fixes. Le raccord des rampes suit le seuil et conserve les deux points bas au sol. Le vol de 232 à 274 garde la parabole de la V4.6 et dure 1,4 s. Le mouvement des caisses est une proposition visuelle pour Blender.

[Trois frappes en vidéo](v4/monster-02-attacks.mp4) · [Scène des attaques](v4/monster-02-attacks.blend)

| Temps | Essai | Contact |
|---|---|---|
| 0 à 3 s | Le cou dégage la fenêtre avant le passage des doigts | 55 |
| 3 à 6 s | Frappe au sol près de la rampe, à longueur de bras constante | 145 |
| 6 à 9 s | Frappe vers le wagon opposé avec un avant-bras extensible | 235 |

Chaque plan montre une anticipation de 1,8 s. Les cercles rouges indiquent les cibles de travail. La troisième étude teste un déploiement des segments jusqu’à 5,69 fois la longueur de l’avant-bras. Cette déformation et les commandes du bras gauche sont propres au fichier d’étude. Vérifier la lisibilité à distance, le passage devant les abris et le comportement du squelette importé avant adoption. Ces scènes muettes ne changent ni les délais d’esquive ni les règles du jeu.

Reproduction depuis ce dossier dans Blender 5.3, sans `-- --optix` pour un rendu CPU

```sh
blender -b v4/monster-02-weight.blend --python-exit-code 1 -P leap.py
blender -b v4/monster-02-weight.blend --python-exit-code 1 -P attacks.py
blender -b v4/monster-02-leap.blend --python-exit-code 1 -P render-threat.py -- --optix
blender -b v4/monster-02-attacks.blend --python-exit-code 1 -P render-threat.py -- --optix
blender -b v4/monster-02-leap.blend --python-exit-code 1 -P check-leap.py -- --movie
blender -b v4/monster-02-attacks.blend --python-exit-code 1 -P check-attacks.py -- --movie
```

## V4.6 — Inspection et marche

[Film complet](v4/monster-02-weight.mp4) · [Marche au ralenti ×2](v4/monster-02-weight-slow.mp4) · [Scène Blender](v4/monster-02-weight.blend)

Le premier plan cède 23 images au plan à la vitre. L’inspection V4.5 occupe les images 44 à 92, puis la bouche revient au sourire permanent. La marche de profil occupe les images 107 à 203. Les quatre prises se referment aux images 131, 153, 176 et 198. Le torse s’abaisse trois images après chaque prise et le mouvement se propage le long du cou. La trajectoire du saut reste identique entre les images 232 et 274.

Le contrôle mesure le glissement d’une pointe par membre pendant les appuis, vérifie le passage à la demi-image entre l’inspection et la marche, puis reprend les contrôles du pont simplifié. Le rendu utilise un éclairage supplémentaire sur le flanc côté caméra. La scène est indépendante de Roblox Studio.

```sh
blender -b v4/monster-02-jaw-motion.blend --python-exit-code 1 -P weight-motion.py
blender -b v4/monster-02-weight.blend --python-exit-code 1 -P render-threat.py -- --optix
blender -b v4/monster-02-weight.blend --python-exit-code 1 -P check-weight.py -- --movie
```

## V4.5 — Mouvement de tête à la vitre

[Plan à vitesse normale](v4/monster-02-jaw-motion.mp4) · [Détail au ralenti ×3](v4/monster-02-jaw-motion-slow.mp4) · [Scène Blender](v4/monster-02-jaw-motion.blend)

La tête prolonge le geste amorcé pendant l’inspection. Les quatre dernières articulations du cou se fléchissent avec un léger décalage. Le regard se stabilise après l’ouverture de la bouche. La caméra et la courbe de mâchoire restent celles de la V4.4.

```sh
blender -b v4/monster-02-jaw-curve.blend --python-exit-code 1 -P jaw-motion.py
blender -b v4/monster-02-jaw-motion.blend --python-exit-code 1 -P render-threat.py -- --optix
blender -b v4/monster-02-jaw-motion.blend --python-exit-code 1 -P check-scare.py -- --movie
```

## V4.4 — Rythme de la mâchoire

[Plan à vitesse normale](v4/monster-02-jaw-curve.mp4) · [Détail au ralenti ×3](v4/monster-02-jaw-curve-slow.mp4) · [Scène Blender](v4/monster-02-jaw-curve.blend)

La propriété `ouverture` de `monster-02-rig` se règle dans l’éditeur de courbes, groupe Expression. Les quatre clés de Bézier donnent 0° à l’image 93, 0,65° à 100, 7,9° à 104 et 10° à 108. La caméra et les dents gardent les proportions de la V4.3.

```sh
blender -b v4/monster-02-smile.blend --python-exit-code 1 -P grin-scare.py -- --curve
blender -b v4/monster-02-jaw-curve.blend --python-exit-code 1 -P render-threat.py -- --optix
blender -b v4/monster-02-jaw-curve.blend --python-exit-code 1 -P check-scare.py -- --movie
```

## V4.3 — Ouverture à la vitre

[Plan animé](v4/monster-02-jaw.mp4) · [Scène Blender](v4/monster-02-jaw.blend)

Le sourire permanent est conservé. Après la détection à l’image 92, la rangée inférieure pivote de 10° sur la tête ronde, sans allongement des dents. Le cou et la caméra restent fixes pendant l’ouverture. Cet essai remplace le jumpscare exagéré dans la direction artistique. Le son reste à étudier.

```sh
blender -b v4/monster-02-smile.blend --python-exit-code 1 -P grin-scare.py -- --jaw --preview
blender -b v4/monster-02-jaw.blend --python-exit-code 1 -P render-threat.py -- --optix
blender -b v4/monster-02-jaw.blend --python-exit-code 1 -P check-scare.py -- --movie
```

## V4.2 — Sourire permanent

[Film](v4/monster-02-smile.mp4) · [Inspection au ralenti ×3](v4/monster-02-smile-slow.mp4) · [Scène animée](v4/monster-02-smile.blend)

Les 25 dents restent visibles. Au repos, la largeur angulaire et la hauteur au centre valent 70 % du sourire de la V4. La propriété animée `menace` passe de 0 à 1 et pilote l’ouverture et l’émission des dents (de 0,24 à 2,4). Les yeux restent allumés. Comparer les images [68](v4/smile-0068.png), [82](v4/smile-0082.png) et [92](v4/smile-0092.png).

[Essai de jumpscare à la vitre](v4/monster-02-scare.mp4) · [Scène du jumpscare](v4/monster-02-scare.blend)

Cette seconde scène reprend les images 67 à 92, puis bifurque vers une ouverture exagérée de la mâchoire à 101 et une avancée brusque du cou et de la caméra à 108. Étude visuelle muette, indépendante de la logique de détection et d’attaque de Roblox.

Reproduction depuis ce dossier sous Blender 5.3 (retirer `-- --optix` pour rendre sur CPU)

```sh
blender -b v4/monster-02-grin.blend --python-exit-code 1 -P grin-threat.py -- --permanent
blender -b v4/monster-02-smile.blend --python-exit-code 1 -P grin-scare.py -- --preview
blender -b v4/monster-02-smile.blend --python-exit-code 1 -P render-threat.py -- --optix
blender -b v4/monster-02-scare.blend --python-exit-code 1 -P render-threat.py -- --optix
blender -b v4/monster-02-smile.blend --python-exit-code 1 -P check-threat.py -- --movie
blender -b v4/monster-02-scare.blend --python-exit-code 1 -P check-scare.py -- --movie
```

## V4.1 — Sourire animé

[Inspection au ralenti ×3](v4/monster-02-threat-slow.mp4) · [Film à vitesse normale](v4/monster-02-threat.mp4) · [Scène Blender](v4/monster-02-threat.blend)

Le gros plan à la vitre occupe les images 67 à 106. L’expression passe du [repos](v4/grin-0068.png) au [soupçon](v4/grin-0078.png), puis les [dents apparaissent](v4/grin-0085.png) avant le [sourire complet](v4/grin-0092.png). Le sourire revient à l’impulsion et à la réception. Dans Blender, le rendu des matériaux permet de voir le reflet du sourire naissant.

La propriété personnalisée `menace` de `monster-02-rig` pilote les douze formes intermédiaires de `Rictus` et le reflet. La valeur 0 cache la bouche sous la surface de la tête, 0,25 dessine la ligne lumineuse et 1 restitue le sourire d’origine. Les valeurs sont animées dans la scène pour simuler une détection. La détection en jeu reste indépendante. Les mouvements de la V4 et les repères des yeux sont conservés.

Pour reconstruire la scène et les deux films, puis contrôler le résultat avec Blender 5.3, lancer depuis ce dossier les commandes suivantes. Enlever `-- --optix` pour un rendu CPU.

```sh
blender -b v4/monster-02-grin.blend --python-exit-code 1 -P grin-threat.py
blender -b v4/monster-02-threat.blend --python-exit-code 1 -P render-threat.py -- --optix
blender -b v4/monster-02-threat.blend --python-exit-code 1 -P check-threat.py -- --movie
```

## V4 — Schéma 01

[Film](v4/monster-02-grin.mp4) · [Animation](v4/monster-02-grin.blend) · [Pose de face](v4/monster-02-portrait.blend) · [Rendu](v4/monster-02-portrait.png)

La scène animée reprend les 336 images du pont V2. Dans Blender, appuyer sur Espace dans la vue 3D. La pose de face est une étude statique distincte avec les mains au-dessus de la porte. La marche et le saut utilisent les fenêtres. La créature garde les quatre membres de la V2 et totalise 13 348 triangles. Les dents suivent la tête et les gouttes sont fixées aux bras. Aucun changement dans Studio.

Depuis ce dossier, avec Blender 5.3

```sh
blender -b v2/monster-02-bridge.blend --python-exit-code 1 -P monster-02-grin.py
blender -b v4/monster-02-grin.blend --python-exit-code 1 -P grin-portrait.py
blender -b v4/monster-02-grin.blend --python-exit-code 1 -P check-bridge.py
blender -b v4/monster-02-grin.blend -a
```

## V3 — essai de masque

[Scène animée](v3/monster-02-mask.blend) · [Depuis la voie](v3/monster-02-bridge.png) · [À la vitre](v3/monster-02-window.png)

Le masque suit l’os de tête sans changer les poses du pont. Les centres des phares gardent leur écartement, avec des lentilles à 39,5 % du diamètre initial. La créature compte 11 790 triangles. Le plan à la vitre utilise un éclairage rouge de présentation à l’image 82.

```sh
blender -b v2/monster-02-bridge.blend --python-exit-code 1 -P monster-02-mask.py
blender -b v3/monster-02-mask.blend --python-exit-code 1 -P check-bridge.py
blender -b v3/monster-02-mask.blend --python-exit-code 1 -P bridge-preview.py
blender -b v3/monster-02-mask.blend --python-exit-code 1 -P mask-preview.py
```

## Pont du chantier 6

Ouvrir [la scène recalée](v2/monster-02-bridge.blend) et appuyer sur **Espace** dans la vue 3D. [Vue depuis la voie](v2/monster-02-bridge.png). Les wagons restent fixes comme dans le jeu. L'impulsion commence après la pose basse à 222, le vol va de 232 à 274 et les pieds reprennent appui à 282.

Depuis ce dossier, avec Blender 5.3 dans le PATH, pour reconstruire, contrôler et rendre la vue fixe en trois commandes

```sh
blender -b v2/monster-02-rig.blend --python-exit-code 1 -P monster-02-grip.py -- --bridge
blender -b v2/monster-02-bridge.blend --python-exit-code 1 -P check-bridge.py
blender -b v2/monster-02-bridge.blend --python-exit-code 1 -P bridge-preview.py
```

## Étude précédente avec suspension

Pour voir la dernière variante, ouvrir [le film](v2/monster-02-grip.mp4) ou [le ralenti du saut](v2/monster-02-grip-slow.mp4). Dans [la scène Blender animée](v2/monster-02-grip.blend), placer la souris dans la vue 3D et appuyer sur **Espace**.

La créature agrandie à 118 % prend appui sur les encadrements des fenêtres. Les deux caisses réagissent à l’impulsion et à la réception. Cette étude utilise des wagons simplifiés et reste indépendante de Team Create.

La [V2 statique](v2/monster-02.blend) et le [squelette sans animation](v2/monster-02-rig.blend) servent de sources. Les fichiers `motion` et `heavy` conservent les essais précédents.

Les [mesures, limites et commandes de reproduction](../../../docs/monstre-02-dimensions.md) détaillent le travail sous Blender 5.3. Le nom définitif reste à choisir.
