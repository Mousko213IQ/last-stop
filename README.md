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
| V0.2 « Le premier voyage du train » | Close : phases 0 à 2 validées, phases 3 à 7 reprises par la V0.3 |
| V0.3 « Première partie jouable » | **En cours** : phases 0 à 5 validées (Valentin, 5 et 6 décembre 2026) |

Avancement de la V0.3 (détail : [`docs/reference-technique.md`](docs/reference-technique.md) §12, état à jour : [`docs/en-cours.md`](docs/en-cours.md)) :

| Phase | Contenu | État |
|---|---|---|
| 0 | Clôture de la V0.2 (portes) | Validée |
| 1 | Quai et déroulé de la partie | Validée |
| 2 | Pont en formes simples | Validée |
| 3 | Boucle de réparation (pannes, casiers, objets portés, lampes, planches, frein, train à 11 min) | Validée |
| 4 | Le monstre (directeur, regard par les fenêtres, balayage du pont, ouïe, frappe, course) | Validée |
| 5 | La mort (à terre, défibrillateur, spectateur, relevé auto en solo, défaite) | Validée |
| ★ | Premier test réel à 2 ou 3 joueurs | À faire |
| 6 | Cinématique d'intro | À faire |
| 7 | Fin de partie | À faire |
| 8 | Son et accessibilité | À faire |
| 9 | Habillage (décor final, modèle du monstre, objets) | À faire |
| 9 bis | Hall et serveurs de partie (obligatoire avant le premier test public) | À faire |
| 10 | Contrôle qualité et bilan | À faire |

Chiffres au 7 décembre 2026 : carte de 833 parts et 22 lumières, pont de 270 parts, 318 tests unitaires réussis en Play (Studio). **Tout a été testé en solo sur PC** : rien n'est encore validé en multijoueur réel, sur un vrai mobile ou avec de la latence.

## Organisation du dépôt

Ce dépôt contient la **documentation et, à terme, les scripts** du jeu.
La **carte** (`.rbxl`, binaire) n'est pas versionnée ici : elle est partagée via **Team Create** dans Roblox Studio.

```
CLAUDE.md                      Instructions permanentes de l'assistant (tenues par Valentin)
docs/conception.md             Le jeu : concept, déroulé, monstre, victoire, mort, équilibrage
docs/reference-technique.md    État du monde, scripts, architecture, pièges des outils, plan V0.3
docs/en-cours.md               Qui travaille sur quoi, problèmes connus, travaux terminés
docs/historique-decisions.md   Qui a décidé quoi et quand
docs/prompts-conversations.md  Prompts de démarrage de chaque conversation
docs/superpowers/plans/        Plans d'implémentation des phases
assets/                        Références visuelles
README.md                      Ce fichier
.gitignore                     Exclut les fichiers Roblox binaires, secrets et fichiers d'éditeur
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
