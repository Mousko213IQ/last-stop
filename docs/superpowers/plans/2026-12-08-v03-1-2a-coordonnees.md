# V0.3 — 1-2a → 1-2b : nouvelles coordonnées du train et du pont (remis à « Systèmes de jeu »)

> Relevé dans Studio (version en ligne, mode Édition) le 8 décembre 2026, après le chantier 1-2a (« Décor et ambiance », Abderrahim). Plan : `2026-12-08-v03-1-2a-elargissement.md`.
> **Aucun script n'a été modifié.** Le jeu est cassé tant que le recalage 1-2b n'est pas fait (voir §6).

## 1. Signatures

| | Avant | Après |
|---|---|---|
| `Workspace.Map` | 878 parts, 22 lumières | **840 parts, 22 lumières** |
| `Map.Train` | 518 parts | **480 parts** |
| `Workspace.Pont` | 294 parts | **294 parts** (dont 24 d'abris, non touchés) |
| Sauvegarde | — | `ServerStorage.Backups.V0_3_Elargissement_avant` (Train, Station.Rails, Station.Limites, Pont, 47 scripts désactivés ; 908 parts) |

Détail des 840 : −52 objets retirés (16 banquettes de 5 parts, 4 mains courantes, 16 sangles, 16 manchons) = −116 parts ; +24 paires (72 parts − 4 tablettes contre une paroi de bout = 68) ; +10 porte-bagages.

## 2. Wagons (monde)

- Extérieur : z = **−15,6 à +8,4** (24 studs) ; murs de 1 stud centrés à z = −15,1 et +7,9 ; **intérieur z = −14,6 à +7,4 (22 studs)** ; **axe z = −3,6**. Plancher dessus y = 5,7, plafond dessous y = 16,2. Longueur et x inchangés.
- `Wagon_1` (A) : x −68 à −4, centre structurel x = −36 (cadre englobant −36,06 ; −3,6). `Wagon_2` (B) : x 2 à 66, centre x = 34 (cadre 34,06 ; −3,6).
- **Pivots des modèles inchangés** : `Wagon_1` (−36 ; 5,7 ; 0,4), `Wagon_2` (34 ; 5,7 ; 0,4), `TrainRoot` (−1 ; 5,7 ; 0,4) : ils ne sont **plus au centre** en z (décalés de +4 par rapport à l'axe).
- **Repère local de `RepairDefinitions`** (centre du cadre englobant, Y = 0 au plancher) : murs intérieurs à **z local = ±11**, allée **z local −5 à +5**, vitres et portes à z local ±11,5, paroi du fond x local −31, paroi du passage +31 (inchangées).

### Portes (pivot des modèles)

| Porte | Avant (z) | Après |
|---|---|---|
| `Porte_W1_X-51_NegZ`, `Porte_W1_X-19_NegZ` | −6,89 | (−52 / −20 ; 10,51 ; **−14,89**) |
| `Porte_W2_X51_NegZ`, `Porte_W2_X19_NegZ` | −6,89 | (50 / 18 ; 10,51 ; **−14,89**) |
| 4 portes PosZ | 8,11 | **inchangées** |

`OpenCFrameRel` / `ClosedCFrameRel` des 8 vantaux NegZ décalés de −8 en z (repère `TrainRoot`, inchangé) ; vérifié : 0 écart entre la position fermée enregistrée et la position réelle des 16 vantaux. Ouverture des portes : 5 studs (x local ±16 ± 2,5), comme avant.

### Fenêtres (vitres, centre y = 11,7, bas de la vitre à 9,2 soit 3,5 au-dessus du plancher)

- Côté nature : **z = −15,1** (avant −7,1). Côté quai : z = 7,9 (inchangé).
- x monde : A = −61,5 / −44,5 / −36 / −27,5 / −10,5 ; B = 8,5 / 25,5 / 34 / 42,5 / 59,5 (inchangés). Tailles 7 × 5 aux bouts, 6 × 5 au milieu.

### Passage entre les wagons et soufflet

- Passage recentré sur z = −3,6 : ouverture z −6,6 à −0,6 (cadres à −6,8 et −0,4), parois du passage de 8 studs à z −10,6 et +3,4.
- `Map.Train.Soufflet` entier décalé de −4 en z, **`Obturateur_Passage` compris** : (2,5 ; 9,95 ; −3,6), 0,6 × 8,5 × 7.
- `Map.Station.Limites.Mur_Invisible` devant le trou entre les wagons, côté quai (x −1, z 8,8) : **inchangé**.

### Gare

- Rails z = **−7,6 et −0,4** (avant ±3,6), rail d'alimentation −9,4, traverses centrées sur −4, ballast 18 de large centré sur −2 (bord quai inchangé à z = 7).
- Heurtoirs (`Map.Station.Limites.Heurtoir_*`, 8 parts) décalés de −4 avec les rails.
- Décor : une branche d'`Arbre_Proche` (x ≈ −6, z ≈ −17) raccourcie de 1,4 stud (elle entrait dans le wagon A). Plus aucun contact entre le train et le décor côté nature.

## 3. Intérieur « grandes lignes »

- `Wagon_X.Sieges` : modèles **`Paire_R{rangée}_{PosZ|NegZ}`**, 3 parts : `Assise` (1,7 × 1,9 × 5,85, dessus à 1,9 du plancher, collision), `Dossier` (0,4 × **4,2** × 5,85, collision), `Tablette` (repliée au dos du dossier, sans collision ; absente sur les 4 paires dont le dossier touche une paroi de bout, attribut `SansTablette = true`).
- Attributs : `Wagon` (« A »/« B »), `Rangee` (1 à 7, **numérotation commune aux deux wagons**, 1 = bout fermé), `Cote` (« PosZ »/« NegZ »), `LocalX` (centre de la rangée, depuis le centre structurel du wagon, +X = bout passage). `PrimaryPart` = `Assise`.
- Places : `Attachment` `Place_Fenetre` et `Place_Couloir` dans l'assise (attribut `Place` = 1 / 2), sur le dessus de l'assise (y = 7,6), **tournés vers −X monde**. Aucun objet `Seat`.
- Tous les sièges regardent **−X monde** (sens de la marche au départ ; vers la cabine du A).

### Rangées (x local → x monde de l'assise)

| Rangée | x local (centre de la rangée) | Wagon A (x monde assise) | Wagon B (x monde assise) |
|---|---|---|---|
| 1 | −28,75 | — (cabine) | 63,75 (sans tablette) |
| 2 | −24,25 | — (cabine) | 59,25 |
| 3 | −7,75 | −42,75 | 42,75 |
| 4 | −3,25 | −38,25 | 38,25 |
| 5 | +7,75 | −27,25 | 27,25 |
| 6 | +24,25 | −10,75 | 10,75 |
| 7 | +28,75 | −6,25 (sans tablette) | 6,25 |

- Chaque rangée occupe 4,5 studs en x : dossier côté +X monde, assise devant, 2,4 studs pour les jambes côté −X monde.
- z des paires : **PosZ 1,4 à 7,25** (assise z = 4,32 ; places : fenêtre 5,79, couloir 2,86) ; **NegZ −14,45 à −8,6** (assise z = −11,52 ; fenêtre −12,99, couloir −10,06). **Allée z −8,6 à +1,4 (10,0 studs)**, libre sur toute la longueur.
- **A : 10 paires (20 places), B : 14 paires (28 places).**

### Emplacements libres (x local)

- **Vestibules** (aucun siège) : x local −22 à −10 et +10 à +22, sur toute la largeur (3 studs libres de chaque côté des cadres de porte).
- **Baie du milieu** : x local −1 à +5,5, des deux côtés (devant la fenêtre du milieu, x local 0) : casier central du B, planches, boîte de fusibles.
- **Cabine du A** : x local −31 à −22, toute la largeur (tableau de bord, frein, manivelle, horloge entre 28 et 31 du centre).
- Murs utilisables pour les casiers : z local ±11 (au lieu de ±7).

### Porte-bagages

`Wagon_X.Interieur.PorteBagages_{PosZ|NegZ}_{travée}` (attribut `Travee` 1 = bout fermé, 2 = milieu, 3 = bout passage) : dessus des fenêtres, y = 14,3 (8,6 au-dessus du plancher), 1,6 de profondeur contre la paroi (PosZ z = 6,6 ; NegZ z = −13,8), sans collision. 6 dans le B, 4 dans le A (pas dans la cabine). Longueurs 8,6 (bouts) et 19,6 (milieu).

## 4. Siège arraché

`ReplicatedStorage.Assets.environment.seat-torn` (dossier `environment` créé) : 5 parts (`backrest`, `seat`, `foam-1`, `foam-2`, `frame`), **toutes sans collision, `CanTouch` et `CanQuery` à false** (ne gênent ni les joueurs ni le regard du monstre). Hauteur 1,1 stud au-dessus du sol (s'enfonce de 0,34 sous le plancher : effet « écrasé »). Pivot (`WorldPivot`) au sol, au centre ; emprise ~6 × 6,5 (attribut `Footprint`). À poser par `PivotTo(CFrame au sol)` à la place d'une paire retirée.

## 5. Pont (monde)

| Élément | Avant | Après |
|---|---|---|
| Tablier (7 dalles, dessus y = 120) | z ±15 | **z ±20** |
| Garde-corps (poteaux, lisses) | z ±14,5 | **±19,5** |
| Lisses tombées | ±13 | ±18 |
| Murs invisibles de côté / de bout | ±15,5 / 32 de large | **±20,5** / 42 |
| Longerons | ±14 | ±19 |
| Piles / traverses de piles | ±10 / 28 | ±14 / 38 |
| Débris latéraux (24 parts) | \|z\| 10,6 à 12,5 | \|z\| 15,6 à 17,5 |
| Débris bas du milieu (6), voie (rails ±3,6, ballast 14), brume, ravin | — | inchangés |
| **Abris** (24 parts, z ±5,7, x 2976 à 3024) | — | **inchangés** |
| Repères `EmplacementWagonA/B` (z 0,4, y 132,05), `ArriveePont` | — | **inchangés** : à recaler par « Systèmes » |

Une copie de wagon centrée sur z = 0 occupe ±12 : **8 studs** de passage de chaque côté jusqu'au garde-corps (débris latéraux seulement entre et au-delà des wagons, aucun dans leur longueur).

## 6. À recaler dans 1-2b (« Systèmes de jeu »), relevé en lecture seule

1. **`MatchDefinitions.QuayZone.Min.Z = −9`** : un joueur au-delà de z = −9 dans le wagon (jusqu'à −14,6) est **renvoyé sur le quai**. Proposé : −17.
2. **`MatchDefinitions.AboardBox`** (repère `TrainRoot`, Center z 0, Size z 14) : ne couvre que z monde −6,6 à 7,4 ; nouveau besoin : z monde −14,6 à 7,4 (centre z local `TrainRoot` −4, taille 22).
3. **`RepairDefinitions.Slots`** : origine = centre du cadre englobant, qui s'est déplacé de −4 en z. Murs à ±11 ; banquettes disparues (FuseBox « devant une banquette », Planks « contre une banquette ») ; casiers à z ±6,1 → ±10,1 ; `FusePanel` (−19,7 ; 4,6 ; −6,85) → paroi à z local −11 ; `BatterySocket` (+Z) et `DriverLocker` à recaler sur les nouvelles parois.
4. **`BridgeService`** : copies recentrées sur le pont (axe du wagon z = −3,6 au quai, pivots à +0,4), obturation du passage (recentré), `Bloc_Dessous`, sièges arrachés (`seat-torn`), devant au moins une fenêtre sur deux, autour des postes.
5. Mur invisible sous les wagons au quai (`Map.Station.Limites`, ajouté le 8 déc.) et `Bloc_Dessous` du pont : largeur 24.
6. Perches du monstre (toit de 24 : z −15,6 à 8,4, dessus du toit ~17,3), zone « à bord », places assises de l'intro (`Place_Fenetre` / `Place_Couloir`), `JourneyDefinitions.ZoneSize` (zones de porte, si calculées depuis le pivot des portes : à vérifier).
7. Tests unitaires qui supposent un wagon de 64 × 16 (`WagonDecor_Test`, `PropFactory_Test`, etc.).
