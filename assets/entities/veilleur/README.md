# Le Veilleur · V01

Le modèle de référence reste dans `veilleur.blend`. La scène animée et la bibliothèque sont générées séparément avec Blender 5.3.

## Voir la rencontre

Lire [la vidéo](veilleur-animations.mp4) ou ouvrir [la scène](veilleur-animations.blend), placer le curseur sur la vue 3D et appuyer sur **Espace**. Le pavé numérique **0** permet de retrouver la caméra. Le montage dure 12 secondes à 30 images/s, sans son.

| Images | Mouvement |
| --- | --- |
| 1–60 | Main posée sur le dossier, respiration discrète et gouttes d'encre. |
| 61–110 | La tête pivote vers le joueur. L'anneau suit son inclinaison. |
| 111–184 | La main quitte le dossier et le Veilleur avance dans l'allée. |
| 185–225 | Arrêt en plein pas. L'encre continue de tomber et le point de vue se décale. |
| 226–272 | Reprise du même pas, puis fin de l'approche. |
| 273–360 | Vue du joueur. Les bras se tendent l'un après l'autre, les doigts se ferment puis relâchent. |

## Travailler les gestes

Dans [la bibliothèque](veilleur-actions.blend), sélectionner le squelette V01 puis utiliser **Dope Sheet → Action Editor**. Ajuster la fin de lecture à la durée du geste. Les noms commencent par `V01_`.

| Action | Images | Utilisation |
| --- | --- | --- |
| Idle | 1–60 | Boucle avec la main sur le siège. |
| Observe | 1–77 | Inclinaison de la tête et retour à l'attente. |
| ReleaseSeat | 1–36 | Transition vers la station debout, bras libres. |
| Walk | 1–50 | Deux pas sur place, avec transfert du poids. |
| Freeze | 1 | Pose de référence correspondant à l'image 15 de Walk. |
| Grab | 1–95 | Saisie puis retour à la posture debout. |

Les boucles contiennent une clé supplémentaire identique à la première. En jeu, prévoir un déplacement de 5,7 studs par cycle de marche, soit 3,42 studs/s à vitesse normale. Pour figer le Veilleur en cours de marche, suspendre ensemble l'avancement et l'animation à l'image courante. Reprendre au même instant dès que le regard se détourne. La pose Freeze sert uniquement à inspecter la silhouette.

Le montage illustre les réactions au regard et la saisie. Les caméras et les gouttes d'encre sont des effets de présentation. La détection du regard, les contacts et les conséquences de la saisie restent à intégrer dans Roblox Studio.

## Régénération et contrôles

Depuis ce dossier, avec Blender dans le PATH. Les deux premières commandes réécrivent les fichiers dérivés.

```powershell
blender -b veilleur.blend --python-exit-code 1 -P animations.py -- --actions
blender -b veilleur.blend --python-exit-code 1 -P animations.py -- --render
blender -b veilleur-actions.blend --python-exit-code 1 -P check-actions.py
blender -b veilleur-animations.blend --python-exit-code 1 -P check-animations.py -- --movie
```
