# La Mue · Maquette Blender 01

[Références](../concepts/mue-variantes.png) · [Vue depuis l’allée](wagon.png) · [Déploiement](deploiement.mp4)

Ouvrir [mue.blend](mue.blend) et appuyer sur **Espace** dans la vue 3D. La séquence de 3,6 secondes sert à comparer les silhouettes. Sa durée ne fixe pas le délai de réaction du joueur.

| Repère | État | Largeur en studs |
| --- | --- | ---: |
| 1 | [M03 · Cocon](M03-cocon.png) avec une fente verticale | 0,98 |
| 52 | [M01 · Éveil](M01-eveil.png) avec deux marques en forme de regard | 3,78 |
| 94 | [M04 · Déploiement](M04-deploiement.png) avec six ailes | 5,76 |

La collection **La Mue** contient la créature. Les clés de forme Blender animent les ailes, les marques et les antennes. Le porte-bagages ajouré est une proposition de décor dans le wagon témoin du Veilleur V2.1. La maquette ne comporte encore ni comportement de jeu ni export Roblox.

## Régénération avec Blender 5.3

Depuis ce dossier, la première commande reconstruit les fichiers de présentation. La seconde contrôle la largeur des trois poses, les limites du wagon et la durée du film.

```powershell
blender -b --factory-startup --python-exit-code 1 -P mue.py -- --render
blender -b mue.blend --python-exit-code 1 -P verifier.py -- --movie
```
## V2 · Déploiement asymétrique

[Vidéo de 4 secondes](v2/deploiement.mp4) · [Scène Blender](v2/mue-v2.blend) · [Vue depuis l’allée](v2/wagon.png)

Le modèle est réduit de 15 % autour des crochets. Le cocon mesure 0,83 stud de large à l’image 1, la forme intermédiaire 3,21 à l’image 49 et les ailes ouvertes 4,90 à l’image 108. Les antennes précèdent le réveil. Les ailes se replient légèrement avant de s’ouvrir par paires décalées. Le corps oscille autour de ses points de suspension.

Depuis ce dossier, utiliser la scène V1 comme source. Le générateur écrit dans v2.

```powershell
blender -b mue.blend --python-exit-code 1 -P v2/mue-v2.py -- --render
blender -b v2/mue-v2.blend --python-exit-code 1 -P v2/verifier.py -- --movie
```
