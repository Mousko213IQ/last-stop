# Le Lest V3 · fichiers pour Roblox

**Dans le jeu**, le modèle est fabriqué au lancement, sans envoi d'asset : [fabrication, mesures et limites](../../../export-commun/README.md#fabrication-au-lancement). L'import des FBX n'a pas été essayé.

![Le Lest au garde-corps, main fermée sur la cheville](en-jeu.jpg)

Vu en Play solo le 22 décembre 2026 : tenue de la cheville, en première personne, vue de l'extérieur et sur iPhone simulé. Le bras s'étire jusqu'à la vraie cheville sans trou. Corps et bras gardent les couleurs éclaircies du jeu.

En jeu, le bras forme une pièce à part (`Lest_Main`), pour garder sa propre couleur : 5 pièces au lieu de 4. Les autres poses sont sur la [planche commune](../../../export-commun/poses-en-jeu.jpg).

## Fichiers et comparaison Blender

![Source, FBX relu et blocs](comparaison.jpg)

| Fichier | Contenu |
|---|---|
| `Lest.fbx` | Modèle et squelette, sans animation |
| `animations/Lest_*.fbx` | Une animation par fichier |
| `LestPoses.luau` | Les mêmes animations en poses par os (39 000 caractères) |
| `LestGeometry.luau` | Géométrie compacte utilisée dans le jeu |
| `LestBlocs.luau` | Repli : 41 blocs natifs qui suivent les poses |

**9 670 triangles**, contre 20 252 dans la source. **36 os**, contre 169 objets animés. Au repos : 4,55 × 6,66 × 4,25 studs, dont environ 4 sous le tablier.

**Origine** : au niveau du tablier, à l'aplomb de la lisse, là où x = 0 dans la scène source. La lisse suit l'axe X, à **1,15 stud** de haut. Le crochet est à x = 2,01 ; la passerelle est du côté -Z, le vide du côté +Z.

| Maillage | Triangles | Couleur | Matière |
|---|---:|---|---|
| `Lest_Corps` | 9 010 | 22, 24, 34 | SmoothPlastic |
| `Lest_Crochet` | 548 | 74, 68, 67 | Metal |
| `Lest_Frette` | 92 | 111, 105, 97 | Metal |
| `Lest_Fente` | 20 | 226, 196, 146 | Neon |

| Animation | Durée | Boucle | Repères |
|---|---:|---|---|
| `Idle` | 4,00 s | oui | Attente au garde-corps |
| `Grab` | 2,10 s | non | `reach` 0,60 s, `contact` 1,60 s |
| `Hold` | 3,00 s | oui | Tenue de la cheville, avec tractions |
| `Release` | 1,97 s | non | `open` 0,30 s |

`Idle → Grab → Hold → Release → Idle` s'enchaîne sans saut. `Hold` peut s'arrêter à tout moment avec un fondu d'environ 0,15 s.

**Cheville du joueur** : pendant `Hold`, son centre est à (-0,885 ; 0 ; 0,385) de l'os `main`, sans tenir compte de la rotation de l'os. Au début de la boucle, cela donne (-2,29 ; 1,09 ; -1,27) depuis l'origine.

## Écarts avec la source

- Câbles : même tracé et même section, avec 4 ou 5 côtés au lieu de 7 et moins d'anneaux. Écart moyen de 0,01 stud, 95 % sous 0,05. De près, leurs facettes sont plus larges.
- Les 29 brins pendants suivent 10 os au lieu de bouger chacun seul : jusqu'à 0,21 stud d'écart.
- Le frémissement propre à chaque mèche (0,02 stud) est abandonné.
- `Idle` et `Hold` reprennent les formules du film, avec des fréquences arrondies pour fermer la boucle. `Hold` n'existe pas telle quelle dans la source : 0,44 stud d'écart au plus, au bout des brins, à sa première image.

## À valider ou à surveiller

- Le compte est proche de l'objectif de 10 000 triangles. S'il pèse trop sur téléphone, réduire d'abord `Gaine dos` et `Brin libre` dans `REGLAGES`.
- La hauteur de la lisse et l'écart des montants du vrai pont ne sont pas vérifiés.
- L'os `tendonBout` et les os `ecart`, `mecheG` et `mecheD` se déplacent sans tourner : vérifier que l'import garde ces translations.
