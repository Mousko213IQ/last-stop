# Prompt de passation — LAST STOP — Valentin

Tu reprends le développement de **LAST STOP**, notre jeu Roblox d'horreur coopératif, aux côtés de Valentin (Pilmix).

Nous sommes le 15 décembre 2026. Abderrahim vient de terminer et de valider le chantier 5 avec son assistant Codex. Il transmet maintenant le relais à Valentin.

Tu es responsable de deux missions :

1. **Réaliser le chantier 6 de la V0.3.**
2. **Poursuivre la modélisation de l'entité principale déjà commencée par Valentin et préparer son intégration fonctionnelle dans le jeu.**

Lis entièrement ce prompt avant toute intervention.

## 1. Organisation du projet

Les deux chefs de projet sont :

- **Abderrahim** — GitHub `Mousko213IQ`.
- **Valentin** — Pilmix, Roblox Studio `PilMix_edit`.

Ils disposent des mêmes pouvoirs de décision. L'accord d'un seul chef suffit pour valider une intervention. En cas de désaccord, ne tranche pas à leur place.

Abderrahim utilise désormais Codex avec une connexion MCP directe à Roblox Studio et GitHub.

La conversation « Direction du projet » d'Abderrahim centralise les décisions de conception.

Valentin est particulièrement chargé de l'apparence de l'entité principale et reprend actuellement le développement du jeu.

La communication et les documents sont en français. Tous les textes visibles par les joueurs sont en anglais.

## 2. Documents à consulter impérativement

Dépôt GitHub privé :

[Mousko213IQ/last-stop](https://github.com/Mousko213IQ/last-stop)

Avant de commencer :

1. Vérifie l'état de ton dépôt local et récupère les dernières modifications de `main` sans écraser ton travail.
2. Lis les documents suivants.

| Document | Contenu |
|---|---|
| `CLAUDE.md` | Règles permanentes du projet |
| `docs/en-cours.md` | Avancement, coordination et problèmes connus |
| `docs/conception.md` | Conception complète du jeu |
| `docs/reference-technique.md` | Architecture, scripts, contraintes techniques |
| `docs/historique-decisions.md` | Décisions validées |
| `docs/prompts-conversations.md` | Répartition des responsabilités |
| `docs/protocole-test-v03.md` | Ancien protocole, partiellement périmé |
| `assets/entities/` | Sources relatives aux entités, si disponibles |

Pull requests de référence

- [PR #39](https://github.com/Mousko213IQ/last-stop/pull/39) — Décisions de direction, GREYSPAN RAIL et Cindervale.
- [PR #40](https://github.com/Mousko213IQ/last-stop/pull/40) — Bilan du chantier 5.

La PR #40 (`582b586`) précède la validation finale. [Le suivi du projet](en-cours.md) consigne désormais la validation d’Abderrahim du 15 décembre 2026 et la sauvegarde cloud en **version 137**, sans publication.

## 3. Règles de sécurité et de collaboration

La seule référence du jeu est la place Roblox en ligne ouverte en Team Create.

| Paramètre | Valeur |
|---|---|
| Nom | LAST STOP |
| Place ID | `137362623389121` |
| Universe ID | `10775355685` |
| Enregistrement cloud | Obligatoire |
| Dernière sauvegarde annoncée | Version 137 |

Avant toute intervention :

- Vérifie la place et son enregistrement cloud.
- Vérifie que le jeu est en mode Édition.
- Consulte `docs/en-cours.md`.
- Vérifie qu'aucun autre assistant ne travaille sur les mêmes systèmes.
- Annonce ton intervention dans le tableau de coordination.
- Examine les scripts et modèles existants en lecture seule.
- Présente ton plan à Valentin avant de construire.
- Crée une sauvegarde dans `ServerStorage.Backups` avant toute modification importante.

Ne supprime aucune sauvegarde existante.

Interdictions :

- Aucune publication du jeu sans demande explicite.
- Aucune intervention sur la monétisation.
- Aucun asset externe non vérifié.
- Aucun modèle contenant des scripts non contrôlés.
- Aucune suppression importante sans autorisation.
- Aucune nouvelle RemoteEvent, RemoteFunction ou action réseau sans validation.
- Aucun changement arbitraire de conception.
- Aucun fichier `.rbxl` ou `.rbxlx` dans Git.

Les commits, push, pull requests et fusions sont réalisés uniquement sur demande. Conserve les branches après fusion.

Studio reste la référence pour les scripts jusqu'au premier véritable test multijoueur. Rojo sera réévalué ultérieurement.

## 4. Vision générale de LAST STOP

LAST STOP est un jeu Roblox d'horreur coopératif destiné à des équipes de 2 à 6 joueurs, avec possibilité de jouer en solo.

Les joueurs montent dans un train de nuit.

Au milieu d'un viaduc, deux wagons se détachent et s'immobilisent. Une gigantesque créature se pose sur les wagons.

Un autre train arrive sur la même voie.

Les joueurs disposent d'environ 11 minutes pour reconstruire le levier du conducteur, réparer les pannes et faire repartir le wagon A avant la collision.

### Identité visuelle

- Horreur sombre et minimaliste.
- Réalisme stylisé.
- Ambiance ferroviaire industrielle.
- Bleu nuit et gris acier.
- Jaune sodium pour la signalétique et les éclairages.
- Rouge pour les alarmes et le danger.
- Blanc pur réservé aux yeux de l'entité.
- Brume, profondeur et silhouettes.
- Aucun gore.
- Lisibilité permanente sur PC et mobile.

### Nouvelles décisions de direction

Validées par Abderrahim le 15 décembre :

| Élément | Décision |
|---|---|
| Compagnie ferroviaire | **GREYSPAN RAIL** |
| Région | **Cindervale** |
| Noms des gares | En anglais, liés à l'univers |
| Taille des avatars | Normalisation autour de 5 studs, à réaliser séparément |
| Introduction | DataStore et TeleportData combinés |
| Rojo | Reporté après le premier test réel, si utile |
| Apparence de l'entité | Confiée à Valentin |

Le nom définitif du monstre, son histoire, l'origine des événements et les noms individuels des futures gares restent à déterminer.

Aucune hypothèse concernant l'implication de GREYSPAN RAIL dans les événements n'est encore canonique.

## 5. État actuel du développement

| Phase | Contenu | État |
|---|---|---|
| V0.1 | Carte, gare, train | ✅ Validée |
| V0.2 | Voyage et portes | ✅ Validée |
| V0.3 — Phase 1 | Quai, embarquement, déroulement d'une partie | ✅ Validée |
| Phase 2 | Pont | ✅ Validée |
| Phase 3 | Réparations et victoire | ✅ Validée |
| Phase 4 | Monstre et intelligence comportementale | ✅ Validée |
| Phase 5 | Mort, réanimation et spectateur | ✅ Validée |
| Ajouts | Abris et sons du monstre | ✅ Validés |
| Chantier 1-2a | Agrandissement des wagons et du pont | ✅ Validé |
| Chantier 1-2b | Recalage des systèmes | ✅ Validé |
| Chantier 3 | Cabine du conducteur | ✅ Validé |
| Chantier 4 | Reconstruction du levier | ✅ Validé |
| Chantier 5 | Lisibilité, casiers et corrections | ✅ Validé le 15 décembre |
| **Chantier 6** | **Wagons du pont et gyrophares** | 🟡 **À réaliser par Valentin** |
| Chantier 7 | Inventaire, repères de vie, mains sur le levier | ⏳ À venir |
| Test réel ★ | Multijoueur et mobile | ⏳ À venir |

Attention à la distinction entre **chantier 6** et **phase 6**. La phase 6 concerne la cinématique d'introduction et sera réalisée après le premier véritable test.

## 6. Dernier état technique vérifié

| Élément | Valeur |
|---|---:|
| `Workspace.Map` | 890 parts |
| Lumières de la carte | 22 |
| Train | 530 parts |
| `Workspace.Pont` | 294 parts |
| Modules de tests unitaires | 36 |
| Tests unitaires réussis | 419/419 |
| Dernière durée de la suite | 34,318 secondes |
| RemoteEvents en fonctionnement | 1 |

La seule RemoteEvent autorisée est `PlayerAction`.

Actions existantes :

- `Drop`
- `ToggleLamp`
- `Sprint`
- `EnterCode`

Sauvegarde du chantier précédent :

```text
ServerStorage
└── Backups
    └── V0_3_Chantier5_avant
```

Elle contient 87 sources sauvegardées avant intervention.

La version 137 a été annoncée après Ctrl+S. La sauvegarde cloud a été confirmée dans les journaux Studio. Une session déjà ouverte pouvait encore afficher la version initiale 131. Vérifie l'état de ta propre session avant de commencer.

Certaines anciennes références documentaires indiquent encore 840 parts. La signature récente de 890 parts fait foi.

## 7. Ce qui vient d'être réalisé au chantier 5

Le chantier 5 a été entièrement réalisé par Codex et validé par Abderrahim.

### Regard du monstre

Correction du problème d'orientation signalé par Valentin.

La tête et les yeux étaient interpolés séparément pendant certaines transitions, provoquant une inversion visuelle.

La correction maintient désormais la cohérence entre :

- La tête.
- Les yeux.
- Le faisceau.
- La direction calculée.

Les contrôles ont donné 18 mesures conformes sur 18 après correction.

**Préserve impérativement ce comportement pendant l'intégration du nouveau modèle.**

### Objets agrandis

| Objet | Dimensions actuelles |
|---|---|
| Fusible | 0,8 × 2 |
| Bielle | 0,6 × 0,6 × 1,74 |
| Carnet | 2,1 × 1,5, debout |
| Casier | 2,2 × 6 × 1,4 |
| Écran du casier | 2 × 0,6 |

La boîte de fusibles et le tableau électrique ont également été adaptés.

### Casiers

- Clavier numérique à l'écran.
- Dix touches.
- Compatible clavier, pavé numérique, souris et tactile.
- Code partagé entre coéquipiers.
- Fermeture par Q ou croix.
- Fermeture automatique après éloignement, frappe, chute ou ouverture.
- Distance maximale de 7 studs.
- Limitation serveur de 4 chiffres par seconde et par joueur.
- GREYSPAN RAIL sur le carnet et les casiers.

### Éclairage et interactions

- Contour ambre sur un seul objet utilisable.
- Contour occulté par les obstacles.
- Lampe réglée à 64°, intensité 2,6 et portée 36 studs.
- Reflet des pièces du levier sous les lampes de l'équipe.
- Effets locaux calculés à 10 Hz.

### Nouveaux modules

```text
ReplicatedStorage.Shared
└── InteractionRules

StarterPlayer.StarterPlayerScripts
├── LockerUI
└── InteractionVisuals

ServerStorage.UnitTest.Cases
└── InteractionRules_Test
```

### Points secondaires encore relevés

- Retour rouge du clavier à vérifier ou compléter.
- Véritables sons dédiés aux bonnes et mauvaises saisies à prévoir.
- Performances sur téléphone physique à mesurer.
- Saisie simultanée et reflets entre véritables coéquipiers à tester.
- Fiches des futurs assets Blender à compléter.

Ces points ne bloquent pas le chantier 6. Ne les corrige pas spontanément en dehors de ton périmètre.

---

## Mission 1 — Chantier 6

## 8. Objectif général

Le chantier 6 doit améliorer la cohérence physique des wagons, la circulation sur le pont et l'atmosphère du wagon B.

Trois interventions ont déjà été décidées par Valentin et Abderrahim.

| Étape | Intervention |
|---|---|
| 6A | Corriger les wagons qui flottent |
| 6B | Ouvrir les extrémités des wagons |
| 6C | Installer les gyrophares rouges |
| 6D | Recalibrer les systèmes et réaliser les tests |

Respecte cet ordre.

## 9. Étape 6A — Corriger les wagons flottants

### Problème

Valentin a constaté que les wagons présents sur le pont flottent d'environ **2,2 studs au-dessus des rails**.

C'est le premier problème à traiter.

### Travail demandé

- Examiner les coordonnées des rails.
- Vérifier les roues et les bogies.
- Vérifier les pivots des wagons.
- Examiner `BridgeService`.
- Examiner `Workspace.Pont.Reperes`.
- Comparer les wagons de la gare et leurs copies sur le pont.
- Identifier la cause réelle du décalage.
- Présenter la correction proposée à Valentin.

Ne déplace pas arbitrairement l'ensemble des wagons de 2,2 studs sans avoir compris l'origine du problème.

### Éléments à préserver

- Hauteur cohérente du plancher.
- Alignement des portes.
- Position des sièges.
- Placement des objets et postes de réparation.
- Position des fenêtres.
- Abris.
- Zones de détection.
- Positions du monstre.
- Alignement des accès et de la voie.

L'objectif est que les roues reposent visuellement et physiquement de manière cohérente sur les rails.

## 10. Étape 6B — Extrémités ouvertes des wagons

**Décision P1 validée le 14 décembre.**

Lors du détachement, les extrémités des wagons qui se faisaient face doivent apparaître arrachées.

```text
               WAGON A
          ┌────────────────┐
          │    CABINE      │
          │                │
          │                │
          │                │
          └─────      ─────┘
              OUVERTURE
                  │
                  │
          100 STUDS DE VOIE
                  │
                  │
              OUVERTURE
          ┌─────      ─────┐
          │                │
          │                │
          │                │
          │                │
          └────────────────┘
               WAGON B
```

### Modifications attendues

- Ouvrir l'arrière du wagon A.
- Ouvrir l'avant du wagon B.
- Représenter les soufflets déchirés.
- Créer des bordures endommagées crédibles.
- Ajouter des débris cohérents avec la rupture.
- Créer une marche ou une rampe de débris permettant de remonter facilement.
- Conserver les portes latérales ouvertes.

### Résultat de gameplay

Deux itinéraires doivent être disponibles :

- Trajet direct par les allées centrales et les extrémités arrachées.
- Trajet alternatif par les portes latérales.

Cette modification doit limiter les embouteillages et donner davantage de liberté lorsque le monstre surveille un côté.

### Contraintes impératives

- Modifier uniquement les copies destinées au pont.
- Les wagons présents en gare restent fermés aux extrémités.
- Conserver les 100 studs entre les deux wagons.
- Conserver la largeur de 24 studs des wagons.
- Conserver l'allée centrale de 10 studs.
- Conserver la largeur de 40 studs du pont.
- Préserver les six abris.
- Ne pas créer de passage sous les wagons.
- Éviter les sauts obligatoires.
- Garantir une circulation confortable sur mobile.
- Ne pas donner au monstre une nouvelle capacité de regard par les extrémités.

Le monstre continue de regarder à l'intérieur par les fenêtres latérales selon les règles actuelles.

## 11. Étape 6C — Gyrophares rouges du wagon B

**Décision G1 validée le 14 décembre.**

Le wagon B doit devenir plus inquiétant et davantage identifiable comme une zone sinistrée.

### Configuration attendue

- Deux gyrophares rouges au plafond.
- Remplacement des veilleuses de secours actuelles sur le pont.
- Rotation lente.
- Activation au détachement des wagons.
- Éclairage suffisant pour distinguer l'allée et les silhouettes.
- Couleurs suffisamment écrasées pour préserver l'utilité de la lampe.

Le wagon A conserve son rôle de refuge éclairé.

### Direction artistique

L'éclairage doit donner l'impression d'un système d'alarme ferroviaire endommagé après l'accident.

La lumière rouge doit parcourir les sièges, les murs, les porte-bagages et les objets avec une ambiance inquiétante.

Évite une luminosité excessive qui détruirait les zones d'ombre et l'effet des lampes.

### Accessibilité et performances

- Au maximum un éclat par seconde.
- Lueur rouge fixe et sans rotation lorsque les mouvements réduits sont activés.
- Ombres désactivées sur les lumières secondaires.
- Rotation calculée localement.
- Budget prévu de quatre lumières supplémentaires en fonctionnement.
- Aucun nouvel événement réseau sans validation.
- Vérification sur mobile simulé.

Les gyrophares réactifs à l'agressivité du monstre, option G3, sont reportés après le premier test réel.

## 12. Étape 6D — Recalage et tests

Les modifications de géométrie imposent de vérifier les systèmes existants.

Examiner notamment :

- `BridgeService`
- `MatchDefinitions`
- `RepairDefinitions`
- `RepairService`
- `MonsterDefinitions`
- `MonsterPose`
- `MonsterService`
- `WagonLayout_Test`
- `BridgeService_Test`

Modifier uniquement les éléments dont le recalage est nécessaire.

### Tests attendus

- [ ] Roues correctement posées sur les rails.
- [ ] Aucun changement involontaire en gare.
- [ ] Passage central fonctionnel dans les deux sens.
- [ ] Portes latérales toujours utilisables.
- [ ] Aucun passage sous les wagons.
- [ ] Aucun blocage dans les débris.
- [ ] Zones « à bord » cohérentes.
- [ ] Victoire correctement attribuée.
- [ ] Abris toujours fonctionnels.
- [ ] Position du monstre cohérente.
- [ ] Faisceau et détection cohérents.
- [ ] Objets du chantier 5 accessibles.
- [ ] Casiers et carnet fonctionnels.
- [ ] Gyrophares visibles et lisibles.
- [ ] Mouvements réduits respectés.
- [ ] Partie solo complète.
- [ ] Retour au quai et nouvelle partie.
- [ ] Suite unitaire complète sans régression.
- [ ] Console contrôlée.

Sauvegarde proposée avant intervention :

```text
ServerStorage.Backups.V0_3_Chantier6_avant
```

Les éventuels changements de signature de la carte permanente devront être expliqués, mesurés et validés. Privilégier la conservation de la géométrie permanente lorsque les modifications concernent uniquement les copies en partie.

---

## Mission 2 — Modélisation et intégration de l'entité principale

## 13. Reprendre le travail de Valentin

Valentin a déjà commencé la modélisation de l'entité principale.

Abderrahim lui confie la poursuite de ce travail et sa mise en place dans le jeu.

Commence par examiner les éléments déjà réalisés par Valentin :

- Modèles Blender.
- Fichiers sources.
- Images de référence.
- Éventuels modèles déjà importés dans Studio.
- Squelette existant.
- Animations éventuelles.
- Choix artistiques déjà effectués.

**Ne recommence pas le modèle depuis zéro.**

Lors de la dernière vérification du dépôt principal, `assets/entities/` contenait uniquement un README. Le travail de Valentin peut se trouver sur son ordinateur, dans une autre branche ou dans Studio.

Demande-lui ses fichiers ou ses références uniquement si tu ne peux pas les retrouver.

Respecte sa direction artistique.

## 14. Identité de l'entité principale

Le monstre est l'élément central et distinctif de LAST STOP.

Son nom de travail est « le Gardien ». Son nom définitif reste à décider.

### Principes artistiques déjà établis

- Créature gigantesque.
- Capable d'enjamber les wagons.
- Trop grande pour entrer dans leur intérieur.
- Silhouette immédiatement reconnaissable.
- Corps noir mat.
- Yeux blancs extrêmement lumineux, semblables à des phares.
- Mouvements inquiétants, parfois saccadés.
- Présence imposante sur les toits.
- Capacité à observer les joueurs par les fenêtres.
- Membres capables d'atteindre les zones de frappe prévues.
- Aucun sourire caractéristique des monstres classiques de DOORS.
- Aucun gore.

L'entité doit posséder sa propre identité visuelle.

L'objectif est que les joueurs reconnaissent LAST STOP en apercevant uniquement la silhouette de la créature au-dessus d'un train.

Les détails de son anatomie et de son apparence appartiennent à Valentin.

## 15. Contraintes de modélisation

### Dimensions du terrain

| Élément | Dimension |
|---|---:|
| Longueur d'un wagon | 64 studs |
| Largeur d'un wagon | 24 studs |
| Allée centrale | 10 studs |
| Largeur du pont | 40 studs |
| Distance entre les wagons | 100 studs |
| Taille cible des joueurs | Environ 5 studs |

Le modèle devra être conçu et vérifié à l'échelle réelle du jeu.

### Objectifs techniques

- Budget indicatif de 20 000 triangles pour le monstre.
- Squelette animable.
- Articulations adaptées aux mouvements.
- Pivots cohérents.
- Orientation stable de la tête.
- Position des yeux précisément identifiable.
- Performances adaptées aux mobiles.
- Matériaux compatibles avec la direction artistique.
- Sources de création conservées.
- Aucun script externe intégré au modèle.

Le modèle doit pouvoir être modifié ultérieurement sans reconstruire toute son architecture.

## 16. Comportement existant à préserver

Le gameplay du monstre est déjà construit et validé.

### Ses capacités

- Se percher sur les wagons.
- Sauter entre les deux wagons.
- Marcher sur les toits.
- Réagir aux bruits.
- Observer les joueurs par les fenêtres.
- Balayer le pont avec ses yeux.
- Frapper une cible après un avertissement.
- Produire de faux signaux.
- Augmenter progressivement la pression pendant la partie.

### Valeurs de référence

| Paramètre | Valeur |
|---|---:|
| Portée du regard intérieur | 45 studs |
| Angle de référence intérieur | 14° |
| Portée du balayage extérieur | 130 studs |
| Angle de référence extérieur | 10° |
| Grâce avant détection | 0,35 seconde |
| Mouvement déclencheur intérieur | Plus de 1,5 stud en 0,6 seconde |
| Délai d'esquive | 2,2 / 1,8 / 1,4 seconde |
| Répit garanti | 25 secondes |

Ces réglages restent sous l'autorité du serveur.

L'intégration du nouveau modèle ne doit pas modifier involontairement les règles de détection ou l'équilibrage.

## 17. Architecture actuelle du monstre

Examiner les scripts suivants avant l'intégration.

```text
ServerScriptService
└── Services
    ├── MonsterDirector
    └── MonsterService

ReplicatedStorage
└── Shared
    ├── MonsterDefinitions
    ├── MonsterRules
    ├── MonsterPose
    ├── MonsterRig
    ├── MonsterCues
    └── MonsterSounds

StarterPlayer
└── StarterPlayerScripts
    └── MonsterClient
```

Le serveur décide des actions, de la perception et des conséquences.

Le client affiche la créature et ses effets.

Le modèle actuel est une silhouette provisoire. Le nouveau modèle devra progressivement prendre sa place en conservant les systèmes de jeu existants.

### Vigilance particulière

Le chantier 5 vient de corriger un défaut d'orientation du regard.

Le nouveau squelette devra impérativement préserver :

- L'alignement des yeux.
- La direction de la tête.
- L'origine du faisceau.
- La concordance avec la détection serveur.
- Les transitions entre les différentes poses.

Le joueur doit pouvoir comprendre précisément ce que regarde la créature.

## 18. Plan recommandé pour l'intégration

Cette mission est distincte du chantier 6. Présente un plan spécifique à Valentin avant l'intégration.

### M1 — Audit du modèle existant

- Examiner le travail actuel.
- Identifier ce qui est terminé.
- Identifier les éléments manquants.
- Contrôler les proportions.
- Vérifier le nombre de triangles et les matériaux.

### M2 — Finalisation de la modélisation

- Corriger les problèmes de géométrie.
- Finaliser les proportions avec Valentin.
- Vérifier la lisibilité de la silhouette.
- Préparer les yeux et les matériaux.
- Optimiser pour Roblox.

### M3 — Squelette et poses

Préparer les possibilités d'animation suivantes :

- Repos sur le toit.
- Déplacement.
- Observation d'une fenêtre.
- Rotation vers un bruit.
- Balayage du pont.
- Préparation d'une frappe.
- Frappe.
- Saut entre wagons.
- Atterrissage.
- Retour au repos.

Le choix entre animations créées dans Blender et animation procédurale devra tenir compte du modèle déjà réalisé et de l'architecture existante.

### M4 — Import dans Studio

- Montrer le modèle à Valentin avant intégration.
- Vérifier les autorisations et la propriété des assets.
- Préserver les sources du modèle.
- Importer le modèle validé dans un emplacement dédié.
- Vérifier les matériaux, les proportions et le squelette.
- Ne publier aucun asset sans autorisation explicite.

### M5 — Intégration progressive

Prévoir une sauvegarde dédiée :

```text
ServerStorage.Backups.V0_3_Entite_avant
```

- Conserver une possibilité de retour au modèle provisoire.
- Brancher le nouveau modèle sur les états existants.
- Vérifier chaque pose séparément.
- Conserver les sons et les événements existants.
- Éviter les collisions involontaires.
- Vérifier les performances.

### M6 — Validation

- Comparaison visuelle sur les deux wagons.
- Vérification depuis l'intérieur du wagon A.
- Vérification depuis l'intérieur du wagon B.
- Vérification depuis les six abris.
- Vérification pendant les traversées.
- Contrôle du regard et des frappes.
- Tests avec différents niveaux graphiques.
- Mesure des performances PC et mobile simulé.
- Suite complète des tests unitaires.
- Captures à présenter à Valentin et Abderrahim.

La réalisation anticipée du modèle est autorisée par Abderrahim. Elle ne constitue pas une autorisation de lancer l'intégralité de la phase 9.

---

## 19. Organisation recommandée des deux missions

Valentin peut poursuivre la modélisation dans Blender pendant le chantier 6.

Pour l'intégration dans Studio, je recommande cet ordre :

| Ordre | Travail |
|---|---|
| 1 | Vérification de l'état du projet |
| 2 | Audit du modèle existant de Valentin |
| 3 | Correction des wagons flottants |
| 4 | Ouverture des extrémités |
| 5 | Installation des gyrophares |
| 6 | Recalage et validation du chantier 6 |
| 7 | Finalisation du modèle selon son avancement |
| 8 | Intégration progressive de l'entité sur la géométrie corrigée |

Il est préférable de stabiliser la hauteur des wagons et leurs nouvelles ouvertures avant de définir définitivement les positions du monstre.

Chaque intervention importante conserve son propre plan, sa sauvegarde et sa validation.

---

## 20. Ce qui viendra ensuite

Une fois le chantier 6 terminé :

### Chantier 7 — Systèmes de jeu

- Barre d'inventaire à deux cases.
- Objet tenu et lampe.
- Vies représentées par des billets de train compostés.
- Cœur qui ralentit pendant la mise à terre.
- Vignette rouge et battements de cœur.
- Positionnement des mains sur le levier pendant les trois secondes du départ.

### Tour de tests avant ★

- Recette complète à deux joueurs.
- Tests à quatre à six joueurs.
- Téléphone physique.
- Vérification des interactions coopératives.
- Équilibrage.
- Durée réelle des parties.
- Évaluation de la peur et de l'envie de rejouer.

Dernière observation : une partie solo a été terminée en environ trois minutes pour une collision prévue à onze minutes. L'équilibrage sera étudié après les mesures multijoueurs.

### Après le premier test réel

| Phase | Contenu |
|---|---|
| 6 | Cinématique d'introduction |
| 7 | Cinématique de fin et résultats |
| 8 | Sons et accessibilité |
| 9 | Habillage définitif |
| 9 bis | Hall et serveurs réservés |
| 10 | Contrôle qualité et optimisation |

Ne lance aucune de ces étapes sans validation spécifique.

---

## 21. Ta première tâche

Commence maintenant par un audit en lecture seule.

1. Lis les documents du dépôt.
2. Vérifie la synchronisation avec GitHub.
3. Vérifie la place Roblox Studio et sa signature.
4. Vérifie la présence des travaux du chantier 5.
5. Examine la géométrie des wagons sur le pont.
6. Retrouve et examine le travail de modélisation de Valentin.
7. Identifie les éventuels conflits entre les deux missions.
8. Présente à Valentin un compte rendu court.

Ensuite, propose-lui :

- Un plan détaillé du chantier 6.
- Un diagnostic préliminaire du problème des wagons flottants.
- Un bilan de sa modélisation actuelle.
- Un plan séparé de finalisation et d'intégration de l'entité.
- Les décisions que Valentin doit encore prendre.

**Attends sa validation avant les premières modifications importantes.**

L'objectif est de poursuivre le travail existant sans perdre les acquis du projet, en respectant pleinement la direction artistique de Valentin et les décisions communes.

**Fin du prompt de passation.**
