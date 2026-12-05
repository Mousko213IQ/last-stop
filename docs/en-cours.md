# Qui travaille sur quoi

Règles : `CLAUDE.md` §14 (« Une seule version du monde »). **Avant de modifier Studio, l'assistant vérifie ce tableau et s'y inscrit ; à la fin, il passe la ligne à « terminé ».** Si un système est déjà pris par l'autre chef de projet, il ne commence pas.

## En cours

| Système | Chef de projet | Conversation | Depuis | Statut |
|---|---|---|---|---|
| Partie (quai, déroulé) : V0.3 phase 1 — scripts (`ServerScriptService`, `ReplicatedStorage.Shared`, `StarterPlayerScripts`), `ServerStorage.UnitTest`, `Workspace.Provisoire`, `SpawnLocation` du wagon 1 (`Enabled`) | Valentin | Systèmes de jeu | 5 déc. 2026 | Implémentée et testée (solo) ; ajout « seul sur le serveur = train solo » (5 déc.) ; **validation manuelle en attente** ; Ctrl+S pas encore fait |
| Pont (décor) : V0.3 phase 2 — `Workspace.Pont` (270 parts, centre (3000 ; 120 ; 0), Atomic), repères `Pont.Reperes.EmplacementWagonA/B`, `ArriveePont` | Valentin | Décor et ambiance | 5 déc. 2026 | Construit ; Ctrl+S fait le 5 déc. ; **phase 2 NON validée** : on attend la décision sur la **largeur du train**, qui peut élargir le tablier (30 studs actuellement) ; ne pas passer à la suite avant |

> **Phase 0 validée par Valentin le 5 déc. 2026 « par l'usage »** : la phase 2 (portes) est validée sans `DoorTestConsole` ; les portes sont éprouvées en conditions réelles pendant la recette de la phase 1 (départ, anti-écrasement au départ).

## Problèmes connus à traiter

| # | Problème | Signalé par | Conversation prévue |
|---|---|---|---|
| 2 | Quai : les joueurs peuvent marcher très loin dans la carte (pas de limites) | Valentin (3 déc.) | Tests |
| 4 | Panneau « << WAGON 1 » au-dessus du passage condamné : laisse croire qu'on peut passer (à revoir avec les wagons séparés) | Valentin (3 déc.) | Tests |
| 5 | ~~`DoorTestConsole` absent de la version en ligne~~ : contourné, phase 0 validée par l'usage (5 déc.). La copie locale d'Abderrahim n'est plus nécessaire | Valentin (3 déc.) | — |

## Terminé

| Système | Chef de projet | Conversation | Date | Ctrl+S fait |
|---|---|---|---|---|
| Sauvegarde `ServerStorage.Backups.V0_2_Phase2` (scripts : `ServerScriptService`, `ReplicatedStorage.Shared`, `StarterPlayerScripts` ; sans la carte, identique à `V0_1_1`, et sans `DoorTestConsole`, absent de la version en ligne) | Valentin | Tests et corrections | 4 déc. 2026 | Oui (version 11) |
| Bug 1 corrigé : `Panneau_Horaires` déplacé de x = −8 à x = −16 (il chevauchait `Panneau_LAST_STOP` et le pilastre de x = −8). 857 parts, 22 lumières | Valentin | Tests et corrections | 4 déc. 2026 | Oui (version 11) |
| Bug 3 corrigé : texte « ISSUE CONDAMNÉE » haché (z-fighting : la face texte de `Wagon_1` et `Wagon_2` `.Interieur.Panneau_Fond` était dans le même plan que la paroi du fond). Les deux panneaux avancés de 0,1 stud vers l'intérieur (x = ±66,05 → ±65,95). Écarts de la carte avec `V0_1_1` : ces 2 panneaux et `Panneau_Horaires` (3 groupes, 857 parts, 22 lumières) | Valentin | Tests et corrections | 4 déc. 2026 | Oui (version 12) |
