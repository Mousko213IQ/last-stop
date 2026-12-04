# Qui travaille sur quoi

Règles : `CLAUDE.md` §14 (« Une seule version du monde »). **Avant de modifier Studio, l'assistant vérifie ce tableau et s'y inscrit ; à la fin, il passe la ligne à « terminé ».** Si un système est déjà pris par l'autre chef de projet, il ne commence pas.

## En cours

| Système | Chef de projet | Conversation | Depuis | Statut |
|---|---|---|---|---|
| — | — | — | — | — |

## Problèmes connus à traiter

| # | Problème | Signalé par | Conversation prévue |
|---|---|---|---|
| 2 | Quai : les joueurs peuvent marcher très loin dans la carte (pas de limites) | Valentin (3 déc.) | Tests |
| 3 | Texte rouge « WAGON 2 / ISSUE CONDAMNÉE » mal affiché de loin | Valentin (3 déc.) | Tests |
| 4 | Panneau « << WAGON 1 » au-dessus du passage condamné : laisse croire qu'on peut passer (à revoir avec les wagons séparés) | Valentin (3 déc.) | Tests |
| 5 | `DoorTestConsole` absent de la version en ligne : la phase 0 (validation des portes) est bloquée. À rapatrier depuis la copie locale d'Abderrahim, ou à recréer | Valentin (3 déc.) | Abderrahim, puis Tests |

## Terminé

| Système | Chef de projet | Conversation | Date | Ctrl+S fait |
|---|---|---|---|---|
| Sauvegarde `ServerStorage.Backups.V0_2_Phase2` (scripts : `ServerScriptService`, `ReplicatedStorage.Shared`, `StarterPlayerScripts` ; sans la carte, identique à `V0_1_1`, et sans `DoorTestConsole`, absent de la version en ligne) | Valentin | Tests et corrections | 4 déc. 2026 | Oui (version 11) |
| Bug 1 corrigé : `Panneau_Horaires` déplacé de x = −8 à x = −16 (il chevauchait `Panneau_LAST_STOP` et le pilastre de x = −8). Seul écart de la carte avec `V0_1_1` ; 857 parts, 22 lumières | Valentin | Tests et corrections | 4 déc. 2026 | Oui (version 11) |
