# Le Veilleur · V2.1

[Rencontre en vue joueur](veilleur-animations.mp4) · [Marche de profil](marche-profil.mp4) · [Observation](observation.png) · [Saisie](saisie.png)

Dans Blender, ouvrir **veilleur-animations.blend** et lancer la lecture avec **Espace**. Le montage reprend les repères de la [première version](../../veilleur/README.md). Le fichier veilleur.blend contient les poses de construction des mains. Pour éditer les six actions, ouvrir **veilleur-actions.blend**. Le squelette V2 comporte 34 os, dont dix nouvelles articulations pour les pouces et les phalanges. Utiliser les actions V2 avec ce squelette.

- **Observation, images 61 à 110.** Le cou s'élargit vers le crâne. Le visage à facettes de la V1 s'incline avec la nuque et conserve l'anneau ivoire.
- **Marche, images 111 à 272.** Transfert du poids vers le pied porteur, bras opposé à la jambe avancée et cheville mobile. La vue de profil masque la rangée de sièges la plus proche. L'arrêt de 185 à 225 est volontaire.
- **Saisie, images 273 à 360.** Les poignets se tournent vers le joueur. Les doigts se replient successivement et la caméra se soulève au contact. La scène simule le point de vue du joueur sans avatar ni collisions Roblox.

## Reproduire dans Blender 5.3

Exécuter depuis ce dossier. Les commandes de génération remplacent les fichiers dérivés de cette version.

```powershell
blender -b --factory-startup --python-exit-code 1 -P veilleur.py
blender -b veilleur.blend --python-exit-code 1 -P animations.py -- --actions
blender -b veilleur.blend --python-exit-code 1 -P animations.py -- --render
blender -b veilleur-animations.blend --python-exit-code 1 -P profil.py
blender -b veilleur-animations.blend --python-exit-code 1 -P profil.py -- --render
blender -b veilleur-animations.blend --python-exit-code 1 -P details.py
blender -b veilleur-actions.blend --python-exit-code 1 -P check-actions.py
blender -b veilleur-animations.blend --python-exit-code 1 -P check-animations.py -- --movie
```

