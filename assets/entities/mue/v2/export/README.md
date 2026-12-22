# La Mue V2 · fichiers pour Roblox

**Dans le jeu**, le modèle est fabriqué au lancement, sans envoi d'asset : [fabrication, mesures et limites](../../../export-commun/README.md#fabrication-au-lancement). L'import des FBX n'a pas été essayé.

![La Mue ouverte sur son pilier dans le wagon B](en-jeu.jpg)

Vue en Play solo le 22 décembre 2026 : cocon, réveil, ailes ouvertes et voile devant la caméra, en première personne, en vue normale et sur iPhone simulé. Formes et couleurs conformes.

Deux différences avec Blender : la fente ivoire s'élargit au réveil, comme sur les blocs, et `Mue_Regard` ne s'affiche jamais, car la version courte de `MuePoses` placée dans le jeu garde cette marque éteinte. Les antennes ont leur épaisseur d'origine, plus fine que celle des blocs.

## Fichiers et comparaison Blender

![Source, FBX relu et blocs](comparaison.jpg)

| Fichier | Contenu |
|---|---|
| `Mue.fbx` | Modèle et squelette, sans animation |
| `animations/Mue_*.fbx` | Une animation par fichier |
| `MuePoses.luau` | Les mêmes animations en poses par os, et la visibilité des marques (91 000 caractères) |
| `MueGeometry.luau` | Géométrie compacte utilisée dans le jeu |
| `MueBlocs.luau` | Repli : 30 blocs natifs, un groupe `Cocon` et un groupe `Ouvert` |

**484 triangles**, contre 376 dans la source : les marques plates ont reçu une épaisseur. **36 os**. Cocon : 0,83 × 3,31 studs. Ouverte : **4,85 studs** de large. **Origine au point d'accroche**, sous le porte-bagages.

| Maillage | Triangles | Couleur | Matière | Visible |
|---|---:|---|---|---|
| `Mue_Corps` | 288 | 31, 34, 45 | SmoothPlastic | toujours |
| `Mue_Faille` | 20 | 226, 196, 146 | Neon | cocon |
| `Mue_Regard` | 80 | 226, 196, 146 | Neon | éveil |
| `Mue_Fentes` | 96 | 226, 196, 146 | Neon | ailes ouvertes |

| Animation | Durée | Boucle | Repères |
|---|---:|---|---|
| `Cocoon` | 3,47 s | oui | Repos |
| `Tremble` | 1,50 s | non | Antennes qui tremblent, le signal |
| `Open` | 2,93 s | non | `awake` 0,97 s, `spread` 1,47 s, `open` 2,33 s |
| `Flap` | 2,00 s | oui | Un battement par seconde |
| `Close` | 1,50 s | non | Retour au cocon |

`Cocoon → Tremble → Open → Flap → Close → Cocoon` s'enchaîne sans saut.

## Clés de forme converties en os

- Chaque aile est tenue par quatre os (racine, bas, pointe, haut). L'arête et les marques en découlent exactement.
- Les antennes s'affinent au réveil. Roblox n'anime pas l'échelle d'un os : deux os (`a` et `b`) tournent en sens inverse et resserrent l'anneau.
- **Les marques ivoire s'affichent en fondu** au lieu de grandir. Régler la transparence de chaque `MeshPart` avec la piste `visible` du module Luau. **Les FBX ne contiennent pas cette information** : sans elle, les trois marques restent visibles ensemble. Au chargement, ne montrer que `Mue_Faille`.

## Écarts avec la source

- Moins de 0,03 stud au cocon, à l'éveil et ailes ouvertes. Pendant les transitions, seules les marques s'écartent davantage (0,14 stud), à cause du fondu.
- `Open` reprend le film, images 20 à 108. Les formules sont identiques, sauf 8 images de raccord à chaque bout.
- `Cocoon`, `Tremble`, `Flap` et `Close` sont composées à partir des mêmes formules. Le film source ne contenait ni boucle ni fermeture.

## À valider ou à surveiller

- Rythme et ampleur du battement (environ 17° entre les deux positions extrêmes) et de la fermeture.
- **`Tremble` garde l'amplitude du film, qui est discrète** : le bout des antennes parcourt 0,17 stud, contre 0,10 au repos. C'est le seul signal visuel du joueur : l'appuyer si elle ne se voit pas dans le wagon.
- L'ouverture complète dure 2,3 s à cause de l'arrêt sur le regard. Partir de `spread` pour une ouverture plus rapide.
- Si Roblox mélange les os autrement que Blender, les antennes resteront épaisses. Le reste ne change pas.
- Le repli passe du cocon aux ailes ouvertes sans étape intermédiaire.
