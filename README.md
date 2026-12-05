# LAST STOP

Jeu Roblox d'horreur, de survie et de coopération pour **2 à 6 joueurs** (solo possible).

L'équipe monte dans un train de nuit. Au milieu d'un pont, deux wagons se détachent et s'immobilisent ; une créature géante, trop grande pour entrer, se pose dessus. Un autre train arrive sur la même voie : les joueurs ont une dizaine de minutes pour réparer leur wagon et quitter le pont.

Conception complète : [`docs/conception.md`](docs/conception.md).

- **Ambiance** : sombre, immersive, inquiétante, mais toujours lisible.
- **Plateformes** : PC et mobile (les performances comptent à chaque décision).
- **Langue du jeu** : anglais (traduction automatique de Roblox pour les autres langues) ; documents du projet en français.
- **Langage** : Luau, développé dans Roblox Studio.

## État du projet

| Version | État |
|---|---|
| V0.1.1 | Validée (carte, wagons, station, portes physiques, éclairage) |
| V0.2 « Le premier voyage du train » | En cours |

Avancement de la V0.2 :

| Phase | Contenu | État |
|---|---|---|
| 0 | Sauvegarde et tests de déplacement | Validée |
| 1 | Fondations : machine à états, état répliqué, services | Validée |
| 2 | Système de portes | Implémentée, validation manuelle en attente |
| 3 | Embarquement, compte à rebours, rapatriement, HUD | À faire |
| 4 | Décor qui défile, caméra, éclairage de transition | À faire |
| 5 | Audio et sous-titres | À faire |
| 6 | À redéfinir : première version jouable (pont, monstre) | À valider |
| 7 | QA, test multijoueur réel, bilan | À faire |

## Organisation du dépôt

Ce dépôt contient la **documentation et, à terme, les scripts** du jeu.
La **carte** (`.rbxl`, binaire) n'est pas versionnée ici : elle est partagée via **Team Create** dans Roblox Studio.

```
CLAUDE.md          Instructions de travail pour l'assistant (maintenues par Pilmix)
docs/conception.md Le jeu : concept, déroulé, monstre, victoire, équilibrage
README.md          Ce fichier
.gitignore         Exclut les fichiers Roblox binaires, secrets et fichiers d'éditeur
```

## Méthode de travail

Développement **progressif, version par version, phase par phase**.

1. Examiner l'état actuel (lecture seule).
2. Proposer un plan technique court et attendre la validation.
3. Réaliser les modifications.
4. Tester, corriger, puis faire un bilan honnête (ce qui est fait, ce qui reste, ce qui a réellement été testé).

Règles clés :

- **Une phase à la fois** : jamais d'enchaînement sans validation explicite.
- **Sauvegarde avant toute opération majeure** ; les sauvegardes existantes ne sont jamais supprimées.
- **Le serveur est l'autorité** (voyage, portes, collisions) ; les clients n'affichent que le visuel.
- **Aucune publication, aucun achat, aucune monétisation** sans autorisation explicite.
- Un test solo n'est **jamais** une validation multijoueur.

## Collaboration

Deux collaborateurs travaillent sur le projet.

- Une branche par fonctionnalité (ex. `phase-3-embarquement`), fusion dans `main` après validation par pull request.
- Un seul collaborateur (et son assistant) modifie un même système à la fois.
- Le rôle de validateur des phases est défini dans `CLAUDE.md`.

## Licence

Projet privé, tous droits réservés.
