# Exports Roblox : partie commune

Utilisé par les dossiers `export/` du [Veilleur](../veilleur/v2.1/export/README.md), du [Lest](../lest/v3/export/README.md) et de la [Mue](../mue/v2/export/README.md).

> **Méthode retenue (Valentin, 22 décembre 2026) : les modèles sont fabriqués au lancement du jeu**, sans rien envoyer sur Roblox. Voir [Fabrication au lancement](#fabrication-au-lancement). L'import des FBX, plus bas, reste une solution de rechange jamais essayée.

| Fichier | Rôle |
|---|---|
| `commun.py` | Squelette, maillages, FBX, modules Luau |
| `verif.py` | Relecture des FBX dans un Blender vide, comparaison à la source, planche d'images |
| `LecteurPoses.luau` | Lecteur : pose à un instant donné, fondu, application aux `Bone` ou aux blocs. Utilisé dans le jeu |
| `geometrie.py` | Écrit la géométrie des trois entités dans `<Entité>Geometry.luau` |
| `EntityMeshes.luau` | Copie du module `ServerScriptService.Services.EntityMeshes`, qui fabrique les modèles |

## Fabrication au lancement

1. `geometrie.py` lit les `.blend` et écrit un module compact par entité (5, 25 et 6 Ko). Dans Studio, ils sont dans `ServerScriptService.EntityGeometry`.
2. Au lancement, **si l'entité est allumée**, le serveur fabrique ses maillages avec `EditableMesh`, les fige, puis les range dans `ReplicatedStorage.Assets.entities`. Les joueurs les reçoivent tout seuls. Éteinte, rien n'est lu ni fabriqué.
3. `EntityModel` attend le modèle, le vérifie et l'anime avec ses os. **Modèle absent ou incomplet : il affiche les blocs.**

**Pourquoi sur le serveur ?** Chaque joueur a un budget `EditableMesh` limité et la Faucheuse le prend en entier : il ne reste pas de quoi créer un seul maillage. Un maillage figé ne compte plus dans ce budget.

**Pourquoi un maillage à os ?** Des pièces rigides suffiraient au Veilleur, mais ouvriraient des trous dans les câbles du Lest (2 750 triangles à cheval sur deux os) et dans les marques de la Mue. Sur le Veilleur, le maillage à os est aussi le moins coûteux en script (0,09 ms contre 0,14 ms par image).

| Mesure en Play solo, sur PC | Veilleur | Lest | Mue |
|---|---:|---:|---:|
| Triangles | 2 004 | 9 670 | 484 |
| Pièces | 2 | 5 | 4 |
| Fabrication, étalée sur plusieurs images | 0,07 s | 0,25 s | 0,13 à 0,17 s |
| Script par image, médiane | 0,03 ms | 0,03 ms | 0,03 ms |

Les trois ensemble, avec la Faucheuse : environ 1 Mo de plus sur le serveur et sur le joueur, 4 appels de dessin de plus, 60 images/s comme sans elles.

![Six poses du Veilleur et du Lest affichées par le jeu](poses-en-jeu.jpg)

Planche d'essai dans Roblox, à comparer aux `comparaison.jpg` : attente, observation, siège lâché, marche et saisie du Veilleur ; attente, bras tendu, contact, tenue, lâcher et retrait du Lest. Le Lest y est éclairci pour voir ses câbles.

**Refaire la géométrie**, depuis la racine du dépôt :

```powershell
blender -b --factory-startup --python-exit-code 1 -P assets/entities/export-commun/geometrie.py
```

Recopier ensuite chaque module dans Studio. Une somme de contrôle refuse un module mal recopié. Studio reste la référence pour `EntityMeshes` : recopier ici toute modification.

**Limites.** Essayé en solo et sur iPhone simulé seulement. Roblox [déconseille de charger du contenu proche d'un asset depuis le code](https://devforum.roblox.com/t/4541898), car il échappe à la modération habituelle. La Faucheuse fait déjà de même ; le choix est à confirmer avant une ouverture au public.

## Repère et noms

- 1 unité = 1 stud. Y vers le haut, **face vers -Z**, donc dans le sens de `LookVector`. Depuis Blender : `(x, y, z)` devient `(-x, z, y)`.
- Tous les os ont une orientation de repos nulle. Les valeurs des modules Luau sont donc celles de `Bone.Transform`.
- Un FBX de modèle sans animation, puis un FBX par animation : Roblox ne lit qu'une piste d'animation par fichier.
- Un maillage séparé par matière. Les marques ivoire prennent la matière `Neon`, couleur proposée **`226, 196, 146`**, loin du blanc pur de la Faucheuse.

## Importer les FBX (solution de rechange, jamais essayée)

1. Studio, **File → Import**, choisir `<Entité>.fbx`.
2. Réglages : Scale Unit **Studs**, Rig Type **Custom**, **Keep Zero Influence Bones activé**, Merge Meshes désactivé, Import Only As Model activé.
3. Comparer la taille et la position des os avec le module `<Entité>Poses.luau`. Si la créature regarde vers +Z, corriger **World Forward** avant d'aller plus loin.
4. Donner couleur et matière à chaque `MeshPart` selon le README de l'entité.
5. Animer, au choix : importer les FBX du dossier `animations/` par **Clip Editor → ⋯ → Import From FBX Animation** ; ou garder les poses Luau et `LecteurPoses.luau`, sans asset d'animation.
6. Si le modèle ne se charge pas : `<Entité>Blocs.luau`, qui suit les mêmes poses.

## Limites Roblox vérifiées le 22 décembre 2026

| Règle | Source | Nos fichiers |
|---|---|---|
| 20 000 triangles par maillage (un guide conseille 10 000) | [Specifications](https://create.roblox.com/docs/art/modeling/specifications), [Custom characters](https://create.roblox.com/docs/resources/beyond-the-dark/custom-characters) | 9 010 au plus |
| 4 os par sommet, aucune influence sur la racine | [Specifications](https://create.roblox.com/docs/art/modeling/specifications) | 3 au plus, racine libre |
| Os sans rotation ni échelle au repos, racine à l'origine | [Specifications](https://create.roblox.com/docs/art/modeling/specifications) | Respecté |
| Surfaces fermées, avec une épaisseur | [Specifications](https://create.roblox.com/docs/art/modeling/specifications) | Respecté |
| Une seule animation par fichier, 30 images/s conseillées | [Specifications](https://create.roblox.com/docs/art/modeling/specifications), [Custom characters](https://create.roblox.com/docs/resources/beyond-the-dark/custom-characters) | Respecté |
| FBX : « FBX Unit Scale », Z Forward, Y Up, sans Leaf Bones | [Export settings](https://create.roblox.com/docs/art/modeling/export-requirements), [Blender](https://create.roblox.com/docs/art/blender) | Respecté |
| Os sans influence supprimés par défaut | [Importer](https://create.roblox.com/docs/studio/importer) | Seule la racine, toujours immobile |
| 20 Mo par envoi Open Cloud | [Assets](https://create.roblox.com/docs/cloud/guides/usage-assets) | Moins de 1 Mo |

## Points risqués communs

- **Couleurs très sombres.** Ce sont celles de Blender, converties. Le Veilleur paraît entièrement noir dans le wagon.
- **Teintes de sommets.** Roblox les multiplie bien par la couleur du `MeshPart` (vérifié en jeu sur le Lest et la Mue).

## Refaire et contrôler

Depuis un dossier `export/`, avec Blender 5.3. Les `.blend` sources sont lus, jamais enregistrés. Chaque commande prend moins d'une minute.

```powershell
blender -b --factory-startup --python-exit-code 1 -P export.py
blender -b --factory-startup --python-exit-code 1 -P verifier.py
```
