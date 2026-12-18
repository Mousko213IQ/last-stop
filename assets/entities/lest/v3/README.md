# Le Lest V3 · Prise basse

[Animation](lest-v3.mp4) · [Vue à l’échelle du joueur](ensemble.png) · [Épaule côté crochet](epaule.png) · [Scène Blender](lest.blend) · [QTE local](qte.html)

Le crochet repose sur la lisse basse de la passerelle témoin, centrée à 1,15 stud. Le centre du corps au repos se situe à 0,68 stud du sol. Le corps et ses mèches ont été réduits de 22 %. La main reste à l’échelle de la cheville et passe sous la barre. La trajectoire du bras est calculée en tenant compte des deux segments de 1,79 stud.

La liaison côté crochet suit le corps depuis un coude fixe. Les mèches sont ancrées dans le noyau et les brins libres oscillent à partir de leur racine. Le mouvement est préparé pour cette scène. Le placement des montants et la taille de la rambarde restent à vérifier dans Roblox.

Le [principe du QTE](../v2/README.md) reste identique. Pour le tester, conserver qte.html et lest-v3.mp4 ensemble.

## Génération et contrôle

Depuis ce dossier, avec Blender 5.3. Les commandes de génération remplacent les rendus et la scène locale.

```powershell
blender -b --factory-startup --python-exit-code 1 -P lest.py -- --render
blender -b lest.blend --python-exit-code 1 -P vues.py
blender -b lest.blend --python-exit-code 1 -P verifier.py -- --movie
```
