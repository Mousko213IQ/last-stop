# Vrais modèles des entités au lancement

**But** : remplacer les blocs du Veilleur, du Lest et de la Mue par leurs modèles Blender, sans envoi d'asset. Aucune règle, aucun délai et aucune action réseau ne changent. Tout reste éteint.

**État le 22 décembre 2026** : fait et enregistré dans Studio, version 202 avant, **205** après. Pas de publication.

## Étapes

- [x] Sauvegarde des cinq scripts concernés dans `ServerStorage.Backups.ModelesEntites_avant`
- [x] Essai sur le Veilleur : maillage à os contre pièces rigides
- [x] Export Blender compact, relisible et contrôlé (`geometrie.py`)
- [x] Fabrication sur le serveur, vérification chez le joueur, repli en blocs
- [x] Voile de la Mue avec le vrai modèle
- [x] Essais en Play solo, iPhone simulé, échec forcé
- [x] Validation par Valentin de la fabrication sur le serveur et de l'apparence en jeu
- [ ] Essai à plusieurs et sur un vrai téléphone

## Scripts Studio

| Script | Changement |
|---|---|
| `ServerScriptService.EntityGeometry` (3 modules) | Créés : géométrie |
| `ServerScriptService.Services.EntityMeshes` | Créé : décodage et fabrication |
| `ServerStorage.UnitTest.Cases.EntityMeshes_Test` | Créé : 8 tests |
| `StarterPlayerScripts.EntityModel` | Attend, vérifie et anime le vrai modèle |
| `StarterPlayerScripts.MueClient` | Voile et fente ivoire avec le vrai modèle |
| `ServerScriptService.ServerMain` | Lance la fabrication |

`VeilleurClient` et `LestClient` n'ont pas changé.

## Contrôles

- Éteint : 686 tests sur 686 en Play solo, rien de fabriqué, aucune erreur ni alerte.
- Allumé : les trois modèles affichés avec la Faucheuse à 60 images/s sur PC. Mesures dans la [partie commune](../../../assets/entities/export-commun/README.md#fabrication-au-lancement).
- Échec forcé : géométrie du Lest retirée pendant un essai, message clair et blocs affichés ; le Veilleur et la Mue restent fabriqués.
- Carte inchangée : 890 pièces et 22 lumières, train 530, pont 286.

## Revenir en arrière

Remettre les scripts `EntityModel`, `MueClient` et `ServerMain` de la sauvegarde. Les blocs reviennent aussitôt.

## Suite possible

La Faucheuse garde huit maillages modifiables chez le joueur, alors que deux seulement se déforment. Figer les six autres libérerait du budget. Non fait ici.
