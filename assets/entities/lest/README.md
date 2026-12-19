# Le Lest · Maquette L01

[Référence retenue](../concepts/lest-asymetrique.png) · [Vidéo de la prise](lest.mp4) · [Scène Blender](lest.blend)

Ouvrir la scène et appuyer sur **Espace** dans la vue 3D. Le crochet droit, à gauche de l’image, reste sur la main courante. Le bras gauche passe au-dessus de la barre. La fente ivoire reste visible à travers la masse de câbles.

| Image | Mouvement |
| --- | --- |
| [1](affut.png) | Le corps oscille et les câbles pendent dans le vide. |
| [40](armement.png) | La main se relève avant la descente. |
| [74](saisie.png) | Les doigts se referment à hauteur de cheville. |
| [88](traction.png) | Le poignet se soulève et revient vers la rambarde. |
| 150 | La main a relâché sa prise et revient à l’affût. |

Le décor est un gabarit de présentation. La main courante est centrée à 3 studs du sol. Le poignet descend à 0,87 stud. La prise est jouée à vide pour observer les phalanges. Il faudra encore ajuster le contact sur un avatar, le placement sur la passerelle du jeu et les conséquences de la saisie.

La collection L01 contient les pièces articulées et les contrôleurs Blender. La scène ne contient aucun script Roblox.

## Régénération avec Blender 5.3

Depuis ce dossier, la première commande reconstruit les fichiers de présentation. La seconde contrôle la position du crochet, le passage du bras, la hauteur des doigts et la durée du film.

```powershell
blender -b --factory-startup --python-exit-code 1 -P lest.py -- --render
blender -b lest.blend --python-exit-code 1 -P verifier.py -- --movie
```
