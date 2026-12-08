# V0.3 — Chantier 1-2a : wagons à 24 studs, intérieur « grandes lignes », pont à 40 studs

> Conversation « Décor et ambiance » (Abderrahim), 8 décembre 2026. **Plan à valider par un chef avant toute construction.**
> Références : `docs/conception.md` §4 (pont élargi) et §12 (« Dimensions à respecter », « Train grandes lignes »), `assets/references/coach-interior-reference.webp`.
> Aucun script modifié. Le jeu sera **cassé** entre la fin de ce chantier et la fin du recalage 1-2b (« Systèmes de jeu »).

## 0. État relevé le 8 décembre (Studio, version en ligne, lecture seule)

- Studio : `placeId 137362623389121`, `persistedToCloud = true`, mode Édition.
- Signature : carte **878 parts / 22 lumières**, pont **294 parts** (dont 24 d'abris). Train : **518 parts** comptées dans `Map.Train` (la conception note 541 : écart à éclaircir, sans doute un autre périmètre de comptage).
- Wagon actuel (repère monde) : extérieur z = −7,6 à +8,4 (axe z = 0,4), murs de 1 stud à z = −7,1 et +7,9, **intérieur réel 14 studs** (−6,6 à +7,4), plancher dessus à y = 5,7, plafond dessous à y = 16,2. `TrainRoot` en (−1 ; 5,7 ; 0,4).
- Portes : 4 par wagon à x local ±16 (ouverture 5 studs, cadres à ±13,25 / ±18,75). Les vantaux portent `OpenCFrameRel` / `ClosedCFrameRel` (repère `TrainRoot`).
- Fenêtres : 5 par côté à x local −25,5 / −8,5 / 0 / +8,5 / +25,5 (vitres 6 ou 7 × 5).
- Gare : rails à z = ±3,6, ballast 14 studs centré sur 0, rail d'alimentation à −5,4, 49 traverses de 9 studs ; heurtoirs (`Map.Station.Limites`) à x = ±75 sur les rails.
- Côté nature près du train : branches d'`Arbre_Proche` vers z = −17 (x ≈ −6), `Emetteur_Brume` (z −13 à +9, sans collision), mât du signal à x = 78 (hors du train). À recontrôler par requête de volume après élargissement.
- Pont : tablier 30 (z ±15), longerons ±14, garde-corps ±14,5, murs invisibles ±15,5, piles ±10 et traverses de piles de 28, débris latéraux à |z| = 10,6 à 12,5 (aucun dans la longueur des wagons), abris à ±5,7.

## 1. Sauvegarde

`ServerStorage.Backups.V0_3_Elargissement_avant` : copies de `Map.Train`, `Map.Station.Rails`, `Map.Station.Limites` (heurtoirs), `Workspace.Pont`, et des scripts (`ServerScriptService`, `ReplicatedStorage.Shared`, `StarterPlayerScripts`). Aucune sauvegarde supprimée. Captures avant (extérieur côté nature, intérieur des deux wagons, pont).

## 2. Wagons élargis à 24 studs, côté nature seulement

- Face côté quai **inchangée** (murs +Z, portes PosZ et leurs attributs, quai, `Map.Station.Limites` côté quai). `TrainRoot` **ne bouge pas** (les attributs des portes PosZ restent valables).
- Nouvel extérieur : z = −15,6 à +8,4 ; **nouvel axe du wagon z = −3,6** ; intérieur réel **22 studs** (−14,6 à +7,4).
- **Décalés de −8 en z** : tout le flanc nature (murs bas et haut, montants, bandeaux, cadres et seuils de portes, fenêtres et rebords, logo, plaque, boutons, rive, affiches, plan de ligne, linteaux et seuils intérieurs, jupe), les **4 portes NegZ** (vantaux, voyants) **et leurs attributs** `OpenCFrameRel` / `ClosedCFrameRel` (z − 8).
- **Élargis de 8, recentrés sur −3,6** : plancher, plafond, toit central, nervures du toit, soubassement, parois des deux bouts.
- **Décalés de −4** (recentrés) : luminaires (6 lumières par wagon, nombre inchangé), clim, aérations, ventilateurs, gaine, antenne, bogies, roues, réservoirs, boîtiers, feux et porte de cabine aux bouts, passage d'intercirculation (cadres, panneau « WAGON 1/2 »).
- **Soufflet décalé de −4** avec le passage, **`Obturateur_Passage` compris** (sinon le passage recentré ne serait plus fermé ; voir décision D2).
- **Gare** : rails, traverses et rail d'alimentation décalés de −4 ; ballast élargi de 14 à 18 (bord côté quai inchangé).

## 3. Intérieur « grandes lignes »

**Retirés** (par wagon) : 8 banquettes (40 parts), 2 mains courantes, 8 sangles (pendues aux mains courantes), 8 manchons (restes des barres retirées le 5 décembre, qui flottent à 1,2 stud du sol). Total 58 parts par wagon.

**Disposition** (repère local `RepairDefinitions` : x le long du wagon, −X = bout fermé / cabine du A) :
- Allée de **10,0 studs** (z −8,6 à +1,4). Paires de **5,85 studs** contre chaque paroi (laisse 0,15 sous les rebords de fenêtre).
- **3 studs libres de chaque côté des portes** : aucun siège entre x = ±10 et ±22 (vestibules).
- Rangées au pas de **4,5 studs** : 2 rangées dans chaque bout (x −31 à −22 et +22 à +31), **3 rangées au centre** avec une **baie libre de 6,5 studs** (x −1 à +5,5) devant la fenêtre du milieu (casier central du B, planches, fusibles).
- **Wagon B** : 7 rangées × 2 côtés = **14 paires (28 places)**. **Wagon A** : bout −X (x −31 à −22) **laissé vide pour la cabine** (tableau de bord, frein, manivelle sont entre 28 et 31 du centre) : 5 rangées, **10 paires (20 places)**.
- Sièges tournés vers −X monde (sens de la marche au départ de LAST STOP).

**Une paire = 3 parts** (modèle `Paire_R{rangée}_{PosZ|NegZ}` dans `Wagon_X.Sieges`) :
- `Assise` : 5,85 × 1,9 (dessus à 1,9 du plancher) × 1,7 de profondeur, tissu bleu nuit, collision.
- `Dossier` (appui-tête compris) : 5,85 × **4,2** × 0,4, tissu gris bleu, collision. Jambes : **2,4 studs** entre deux rangées.
- `Tablette` repliée au dos du dossier : 4,6 × 1,3 × 0,12, sans collision.
- Attributs du modèle : `Wagon` (« A »/« B »), `Rangee` (1 = bout fermé), `Cote` (« PosZ »/« NegZ »), `LocalX`. Deux `Attachment` dans l'assise : `Place_Fenetre` et `Place_Couloir` (attribut `Place` = 1 / 2), pour les places assises de l'intro. **Pas d'objet `Seat`** (il ferait asseoir les joueurs en marchant dessus) : « Systèmes » décidera comment asseoir.
- **Porte-bagages** : une tablette par côté et par travée, au-dessus des fenêtres (y local 9, profondeur 1,6), sans collision, `Wagon_X.Interieur.PorteBagages_*` : 6 dans le B, 4 dans le A.

**Bilan des parts** (prévu) : −116 + 72 + 10 = −34 → 844. **Construit : 840 parts** (4 tablettes collées à une paroi de bout retirées). Les parts déplacées ou agrandies ne changent pas le compte.

## 4. Siège arraché

Modèle `seat-torn` (5 parts : dossier couché, assise renversée, 2 morceaux de mousse, cadre tordu), **hauteur ≤ 1,2 stud, sans collision** (`CanCollide`, `CanTouch` à false), pivot au centre de la base, attribut `Footprint` (taille au sol). Rangé dans `ReplicatedStorage.Assets.environment` (règle de rangement §12 ; dossier à créer) — voir D4. « Systèmes » le pose sur le pont.

## 5. Pont élargi à 40 studs (294 parts inchangées, abris non touchés)

| Élément | Avant | Après |
|---|---|---|
| 7 dalles du tablier | 30 de large | **40** |
| Longerons | z ±14 | ±19 |
| Garde-corps (poteaux, lisses, lisses pendantes, poteaux penchés) | z ±14,5 | ±19,5 |
| Lisses tombées | ±13 | ±18 |
| Murs invisibles de côté / de bout | ±15,5 / 32 de large | ±20,5 / 42 |
| Piles / traverses de piles | ±10 / 28 | ±14 / 38 |
| Débris latéraux (blocs, caisses, poutres) | \|z\| 10,6 à 12,5 | décalés de 5 vers l'extérieur |
| Débris bas du milieu, voie, brume, ravin, repères, **abris** | — | inchangés |

Avec des copies de wagons recentrées sur z = 0 (±12), il reste **8 studs** de chaque côté jusqu'au garde-corps. Les **repères** `EmplacementWagonA/B` et `ArriveePont` (z = 0,4) ne sont pas déplacés : le recentrage des copies est fait par « Systèmes » (1-2b).

## 6. Ce que le chantier casse (remis à « Systèmes de jeu », 1-2b)

Relevé dans les scripts (lecture seule) ; liste complète des nouvelles coordonnées dans `docs/superpowers/plans/2026-12-08-v03-1-2a-coordonnees.md` à la fin du chantier.
- **`MatchDefinitions.QuayZone.Min.Z = −9`** : un joueur au fond du wagon élargi (z jusqu'à −14,6) serait **renvoyé sur le quai**. À passer à environ −17.
- **`MatchDefinitions.AboardBox`** (z ±7 autour de l'axe) : ne couvre plus que la moitié du wagon B.
- **`RepairDefinitions.Slots`** : repère « centre du cadre englobant » → il glisse de 4 studs ; murs à |z| = 11 au lieu de 7, banquettes disparues (fusibles et planches « devant une banquette »).
- Copies du pont (`BridgeService`) : recentrage, obturation du passage, `Bloc_Dessous`, perches du monstre (toit de 24), mur `Map.Station.Limites` du dessous des wagons, places de l'intro, tests unitaires qui supposent 64 × 16.

## 7. Décisions demandées

- **D1 — Disposition** : 3 rangées au centre avec une baie libre de 6,5 studs (**recommandé** : 14 / 10 paires, place pour le casier central et des planches) ou 4 rangées sans baie (16 / 12 paires, plus de sièges à arracher sur le pont).
- **D2 — `Obturateur_Passage`** : la consigne dit « inchangé », mais le passage entre les wagons se recentre sur le nouvel axe (−4 en z) ; je propose de **déplacer l'obturateur avec le soufflet** (il n'est pas sur la face quai). Sinon, garder le passage à z = 0,4 : il donnerait sur les sièges côté quai.
- **D3 — Heurtoirs** (`Map.Station.Limites`, 8 parts) : les **décaler de −4 avec les rails** (recommandé ; ils ne touchent pas au quai) ou les laisser hors des rails.
- **D4 — Rangement du siège arraché** : `ReplicatedStorage.Assets.environment.seat-torn` (**recommandé**, §12) ou `ServerStorage`.
- **D5 — Sangles et manchons** : les retirer avec les mains courantes (recommandé).
- **D6 — Calendrier** : `docs/en-cours.md` place ce chantier **après la fin du protocole de test** d'Abderrahim, qui est encore en cours (le train élargi le rendrait injouable jusqu'au 1-2b). Confirmer que le protocole est terminé ou mis en pause.
