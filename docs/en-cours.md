# Qui travaille sur quoi

Règles : `CLAUDE.md` §14 (« Une seule version du monde »). **Avant de modifier Studio, l'assistant vérifie ce tableau et s'y inscrit ; à la fin, il passe la ligne à « terminé ».** Si un système est déjà pris par l'autre chef de projet, il ne commence pas.

## En cours

| Système | Chef de projet | Conversation | Depuis | Statut |
|---|---|---|---|---|
| — | — | — | — | Rien en cours |

> **V0.3 phase 1 (quai et déroulé de la partie) validée par Valentin le 5 déc. 2026**, ajout « seul sur le serveur = train solo » compris (réglage `MatchDefinitions.Settings.SoloWhenAlone`). Reportée dans `docs/conception.md` et `CLAUDE.md` (PR n° 16, 5 déc.), avec la phase 2 (pont) validée et la décision sur les lampes (wagon A, départ du B sans lampe, veilleuses de secours dans le B).

> **Phase 0 validée par Valentin le 5 déc. 2026 « par l'usage »** : la phase 2 (portes) est validée sans `DoorTestConsole` ; les portes sont éprouvées en conditions réelles pendant la recette de la phase 1 (départ, anti-écrasement au départ).

## Problèmes connus à traiter

| # | Problème | Signalé par | Conversation prévue |
|---|---|---|---|
| 2 | Quai : les joueurs peuvent marcher très loin dans la carte (pas de limites). **Décidé le 4 déc. : option A**, quai fermé par le décor : mur ou grille derrière, barrières aux bouts, heurtoirs sur la voie, sol limité dans la brume à la place de la `Baseplate` (2 048 × 2 048 studs, cause du bug ; suppression autorisée après vérification que rien n'en dépend), murs invisibles en dernier recours, retour automatique sur le quai (`docs/conception.md` §2) | Valentin (3 déc.) | **Décor et ambiance** |
| 4 | Panneau « << WAGON 1 » au-dessus du passage condamné : laisse croire qu'on peut passer. **Décidé le 4 déc.** : `Wagon_2.Details.Panneau_Passage` affiche « WAGON 1 » et `Wagon_1.Details.Panneau_Passage` « WAGON 2 », sans flèches | Valentin (3 déc.) | Tests |
| 6 | ~~Allée du wagon trop étroite~~ : **corrigé le 5 déc.** (24 `Interieur.Barre` retirées, mains courantes et sièges inchangés ; sauvegarde `Backups.V0_3_Wagons` ; carte : 857 → 833 parts, 22 lumières). Capture de l'allée du wagon 1 faite ; à regarder en jeu | Valentin (5 déc.) | — |
| 7 | **Textes du jeu à passer en anglais** (décidé le 5 déc., `CLAUDE.md` §5) : ~98 textes dans la carte et l'interface + ceux écrits par les scripts ; langue source anglais + traduction automatique de Roblox | Valentin (5 déc.) | Décor (panneaux) et Systèmes (affichages, annonces) |
| 5 | ~~`DoorTestConsole` absent de la version en ligne~~ : contourné, phase 0 validée par l'usage (5 déc.). La copie locale d'Abderrahim n'est plus nécessaire | Valentin (3 déc.) | — |

## Terminé

| Système | Chef de projet | Conversation | Date | Ctrl+S fait |
|---|---|---|---|---|
| V0.3 phase 4 — Partie : le monstre. **Validée par Valentin le 6 déc.** Plan validé (M1 à M4 par Valentin le 5 déc. ; plan `docs/superpowers/plans/2026-12-05-v03-phase4-monstre.md`) ; construite le 6 déc. Monstre perché sur les toits (regard par les fenêtres, balayage du pont, sauts, frappe avec délai d'esquive, « sonné » 3 s), directeur de menace, course (`Sprint` ajouté à `PlayerAction`, aucune nouvelle RemoteEvent ; **§4 de `CLAUDE.md` à mettre à jour par « Direction du projet »**). 263/263 tests en Play ; relecture finale : 4 défauts importants corrigés (joueur sonné qui réparait, bruit de course sur réseau irrégulier, balayage qui repérait hors du faisceau, frappe de balayage impossible à esquiver de loin), 5 mineurs reportés. Coût serveur 0,047 à 0,111 ms par image (PC), 0,087 ms (mobile simulé). Carte 833 parts / 22 lumières, pont 270 parts, une seule RemoteEvent. Recette en Play solo PC uniquement : **non testé** en multijoueur réel, sur vrai mobile, avec latence ; dynamo et batterie passées par `DebugBridge` (pas par l'invite réelle). Sauvegarde `Backups.V0_3_Phase4_avant` | Valentin | Systèmes de jeu | 6 déc. 2026 | Oui (version 60) |
| V0.3 phase 3 — Partie : boucle de réparation sans monstre : copies des wagons sur le pont (`BridgeService`), objets de la partie (`PropFactory`), objets portés et lampes (`CarryService`, RemoteEvent `PlayerAction` validé D3), casiers à code, fusibles, batterie et dynamo, manivelle et frein, planches sur 20 fenêtres (`RepairService`), frein final, train à 11 min, départ chiffré 18 s, victoire d'équipe ou collision ; affichage joueur `RepairClient` (textes anglais, boutons mobiles) ; `MatchClient` et `DoorClient` en anglais. 163/163 tests ; recette en Play solo PC à `TimeScale` 0,25 (victoire 3 pannes, collision, abandon) ; relecture du code (défaut de streaming du pont corrigé, mineurs reportés). **Validée par Valentin le 5 déc.** Non testé : multijoueur réel, vrai mobile. Carte 833 parts, 22 lumières | Valentin | Systèmes de jeu | 5 déc. 2026 | Oui (version 44) |
| Sauvegarde `ServerStorage.Backups.V0_2_Phase2` (scripts : `ServerScriptService`, `ReplicatedStorage.Shared`, `StarterPlayerScripts` ; sans la carte, identique à `V0_1_1`, et sans `DoorTestConsole`, absent de la version en ligne) | Valentin | Tests et corrections | 4 déc. 2026 | Oui (version 11) |
| Bug 1 corrigé : `Panneau_Horaires` déplacé de x = −8 à x = −16 (il chevauchait `Panneau_LAST_STOP` et le pilastre de x = −8). 857 parts, 22 lumières | Valentin | Tests et corrections | 4 déc. 2026 | Oui (version 11) |
| Bug 3 corrigé : texte « ISSUE CONDAMNÉE » haché (z-fighting : la face texte de `Wagon_1` et `Wagon_2` `.Interieur.Panneau_Fond` était dans le même plan que la paroi du fond). Les deux panneaux avancés de 0,1 stud vers l'intérieur (x = ±66,05 → ±65,95). Écarts de la carte avec `V0_1_1` : ces 2 panneaux et `Panneau_Horaires` (3 groupes, 857 parts, 22 lumières) | Valentin | Tests et corrections | 4 déc. 2026 | Oui (version 12) |
| V0.3 phase 2 — Pont (décor) : `Workspace.Pont` (270 parts, centre (3000 ; 120 ; 0), Atomic), repères `Pont.Reperes.EmplacementWagonA/B`, `ArriveePont`. **Validée par Valentin le 5 déc.** (allée élargie en retirant les barres du train, tablier inchangé à 30 studs). Non testé en jeu à la validation : marche et saut contre les garde-corps | Valentin | Décor et ambiance | 5 déc. 2026 | Oui (version 26) |
| Wagons (décor), problème 6 : 24 barres verticales (`Interieur.Barre`, 12 par wagon) retirées de `Wagon_1` et `Wagon_2` ; sauvegarde `ServerStorage.Backups.V0_3_Wagons` (Interieur des deux wagons avant retrait). Carte : 857 → 833 parts, 22 lumières | Valentin | Décor et ambiance | 5 déc. 2026 | Oui (Team Create : rien à enregistrer) |
| V0.3 phase 1 — Partie (quai, déroulé) : `PassengerService`, `MatchService`, `MatchDefinitions`, `BoardingRules`, `MatchClient`, tests (`ServerStorage.UnitTest`, 47/47), `Workspace.Provisoire` (point d'apparition du quai, pont provisoire), `SpawnLocation` du wagon 1 désactivé ; `AutoStart = true`. **Validée par Valentin.** Carte 857 parts, 22 lumières | Valentin | Systèmes de jeu | 5 déc. 2026 | Oui : enregistrement demandé le 5 déc., Studio indique qu'il n'y avait plus rien à enregistrer (Team Create avait déjà tout enregistré) |
