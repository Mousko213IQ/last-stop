# Exports Roblox : partie commune

Utilisé par les dossiers `export/` du [Veilleur](../veilleur/v2.1/export/README.md), du [Lest](../lest/v3/export/README.md) et de la [Mue](../mue/v2/export/README.md).

> **Aucun import dans Roblox n'a été essayé.** Les fichiers sont contrôlés dans Blender seulement. `LecteurPoses.luau` n'a jamais été exécuté.

| Fichier | Rôle |
|---|---|
| `commun.py` | Squelette, maillages, FBX, modules Luau |
| `verif.py` | Relecture des FBX dans un Blender vide, comparaison à la source, planche d'images |
| `LecteurPoses.luau` | Exemple de lecteur : pose à un instant donné, fondu, application aux `Bone` ou aux blocs |

## Repère et noms

- 1 unité = 1 stud. Y vers le haut, **face vers -Z**, donc dans le sens de `LookVector`. Depuis Blender : `(x, y, z)` devient `(-x, z, y)`.
- Tous les os ont une orientation de repos nulle. Les valeurs des modules Luau sont donc celles de `Bone.Transform`.
- Un FBX de modèle sans animation, puis un FBX par animation : Roblox ne lit qu'une piste d'animation par fichier.
- Un maillage séparé par matière. Les marques ivoire prennent la matière `Neon`, couleur proposée **`226, 196, 146`**, loin du blanc pur de la Faucheuse.

## Importer (à essayer)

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

- **Plusieurs `MeshPart` pour un seul squelette.** Vérifier que l'anneau ou les marques suivent bien les os du corps.
- **Couleurs très sombres.** Ce sont celles de Blender, converties. Dans un décor de nuit elles peuvent paraître entièrement noires : régler sur place.
- **Teintes de sommets.** Le Lest et la Mue ont de légères nuances multipliées par la couleur du `MeshPart`. Si Roblox les ignore, la créature reste d'une couleur unie correcte.

## Refaire et contrôler

Depuis un dossier `export/`, avec Blender 5.3. Les `.blend` sources sont lus, jamais enregistrés. Chaque commande prend moins d'une minute.

```powershell
blender -b --factory-startup --python-exit-code 1 -P export.py
blender -b --factory-startup --python-exit-code 1 -P verifier.py
```
