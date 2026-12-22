# Le Veilleur V2.1 · fichiers pour Roblox

**Dans le jeu**, le modèle est fabriqué au lancement, sans envoi d'asset : [fabrication, mesures et limites](../../../export-commun/README.md#fabrication-au-lancement). L'import des FBX n'a pas été essayé.

![Le Veilleur dans le wagon B, pose de saisie](en-jeu.jpg)

Vu en Play solo le 22 décembre 2026 : marche, observation et saisie, en première personne, en vue normale et sur iPhone simulé. Silhouette et anneau conformes ; le corps paraît noir uni, ses facettes ne se voient pas dans la lumière rouge.

## Fichiers et comparaison Blender

![Source, FBX relu et blocs](comparaison.jpg)

| Fichier | Contenu |
|---|---|
| `Veilleur.fbx` | Modèle et squelette, sans animation |
| `animations/Veilleur_*.fbx` | Une animation par fichier |
| `VeilleurPoses.luau` | Les mêmes animations en poses par os (46 000 caractères) |
| `VeilleurGeometry.luau` | Géométrie compacte utilisée dans le jeu |
| `VeilleurBlocs.luau` | Repli : 45 blocs natifs qui suivent les poses |

**2 004 triangles**, comme la source. **34 os**. Au repos : 5,38 × 10,38 studs (largeur, hauteur). Origine au sol, entre les pieds.

| Maillage | Triangles | Couleur | Matière |
|---|---:|---|---|
| `Veilleur_Corps` | 1 236 | 7, 10, 18 | SmoothPlastic |
| `Veilleur_Anneau` | 768 | 226, 196, 146 | Neon |

| Animation | Durée | Boucle | Repères |
|---|---:|---|---|
| `Idle` | 2,00 s | oui | Main sur le siège |
| `Observe` | 2,53 s | non | Part de `Idle` et y revient |
| `ReleaseSeat` | 1,17 s | non | Part de `Idle` |
| `Walk` | 1,67 s | oui | Sur place. Avancer de 5,7 studs par cycle, soit 3,42 studs/s |
| `Grab` | 5,40 s | non | `contact` 1,47 s, `holdStart` 1,77 s, `holdEnd` 4,27 s, `release` 4,47 s |

**Saisie.** Il y a maintenant 3 s entre la fermeture des mains et leur ouverture. La pose est immobile de `holdStart` à `holdEnd` : pour libérer le joueur plus tôt, sauter à `holdEnd` ne se voit pas.

## Écarts avec la source

- Forme et poses : aucun écart mesurable. Module Luau contre FBX : 0,03 stud au plus.
- La racine reste fixe ; le buste et les cuisses reprennent son mouvement, au cas où Roblox supprimerait cet os.
- `Freeze` n'est pas exportée : c'est `Walk` arrêtée à 0,47 s.
- **Gouttes d'encre absentes**, comme dans la bibliothèque d'actions source, où ce sont des effets de scène. Points d'attache, en studs depuis l'os : `head` (-0,07 ; -0,29 ; -0,15), `tipR1` et `tipL1` (0,01 ; -0,31 ; 0,07), `forearmR` (1,64 ; -0,50 ; -0,45).

## À valider ou à surveiller

- Ivoire de l'anneau, plus soutenu que dans les rendus Blender.
- Entre `ReleaseSeat`, `Walk` et `Grab`, les pieds ne coïncident pas (1,4 stud) : prévoir un fondu d'environ 0,2 s.
- La pose tenue est totalement immobile. Ajouter une vibration en jeu si elle paraît figée.
