# Le Lest V2

[Tester la lutte](qte.html) · [Voir la prise](lest.mp4) · [Scène Blender](lest.blend)

La main saisit la cheville d’un mannequin de démonstration. Les mèches autour des épaules se déplacent avec le geste grâce à des clés de forme. Ce mouvement est préparé pour cette animation. Il ne simule pas de collisions dynamiques en jeu.

## Proposition de QTE

Une fois attrapé, le joueur doit se dégager avant le passage du regard de la Faucheuse. Dans cet essai, la barre rouge simule son arrivée. Ouvrir qte.html dans un navigateur en laissant lest.mp4 dans le même dossier.

- Deux pressions dans la zone jaune sur trois passages du curseur. Une tentative par passage, sans marteler la touche. Espace ou bouton tactile.
- La lutte dure au maximum 2,76 secondes. Le premier succès est conservé en cas de raté.
- Une réussite déclenche le lâcher. Le joueur doit encore se mettre à couvert.
- Le prototype fige la vidéo en cas d’échec et affiche le repérage. Dans Roblox, vérifier la ligne de vue réelle au moment du scan, avec les planches et les cachettes. Ne pas déclencher automatiquement une élimination.
- Pour les essais en groupe, synchroniser la prise avec le prochain scan et préserver un délai pour rejoindre un abri après deux réussites. Tester une option accessible de maintien.

Les durées sont à évaluer en partie. Le QTE HTML est indépendant de Roblox Studio.

## Contrôle Blender

Depuis ce dossier, avec Blender 5.3 dans le PATH, la première commande reconstruit les rendus.

```powershell
blender -b --factory-startup --python-exit-code 1 -P lest.py -- --render
blender -b lest.blend --python-exit-code 1 -P verifier.py -- --movie
```
