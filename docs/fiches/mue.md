# La Mue, attirée par la lumière

**En une phrase** : un cocon accroché au porte-bagages ; ta lampe la réveille. Rôle validé par Valentin le 22 décembre. Modèle : [V2](../../assets/entities/mue/README.md#v2--déploiement-asymétrique).

| Point | Règle |
|---|---|
| Où | Porte-bagages d'un wagon, jamais juste au-dessus d'un poste de réparation ou d'une pièce indispensable |
| Réveil | Un joueur à moins de 16 studs garde sa lampe allumée sur elle pendant 1 s |
| Signal | Les antennes tremblent, froissement, pendant 1,5 s |
| Parade | Éteindre la lampe ou la détourner avant l'ouverture |
| Effet | Six ailes ouvertes devant le joueur, **immobile** pendant 2,5 s, et 20 s de lampe en moins |
| Ensuite | Elle se referme et change de place ; 60 s de repos |

| Joueurs | Cocons dans la partie |
|---|---|
| 1 | 1 |
| 2-3 | 2 |
| 4-6 | 3 |

**Équité** : les ailes cachent le centre de la vue, jamais tout l'écran ni les signaux de la Faucheuse. Pas de réveil si la Faucheuse regarde dans le wagon ou si le joueur est tenu par le Veilleur. Aucune action réseau : le serveur connaît la lampe et la direction du corps.

**Intérêt** : la lampe attire déjà la Faucheuse aux fenêtres. La Mue ajoute une deuxième raison de l'éteindre.

**Allumée pour tous par Valentin le 24 décembre 2026, version 242.** **Version 244, même jour, après son essai** : portée de 12 à 16 studs, réveil de près, victime immobile. La suite décrit la livraison du 22 décembre, entité éteinte.

## Dans Studio : construit et éteint (22 décembre 2026, version 201)

**Essayer en Play dans Studio** : attribut `MuePreview` = vrai sur Workspace, ou `DebugBridge:Invoke("Mue", true)`. Prendre une lampe, monter dans un wagon du pont et éclairer un cocon, de face, pendant 1 s.

| Commande `DebugBridge` | Effet |
|---|---|
| `Mue`, vrai ou faux | Allume ou éteint l'essai |
| `MuePut`, `"B3"` | Place un cocon à cet endroit |
| `MueFree`, vrai | Ignore la première traversée et la fin de partie, pour essayer tout de suite |
| `MueState`, `MueStop` | État des cocons ; arrêt |

Sans effet dans une partie publiée.

**Allumer pour tous** : `Enabled = true` dans `ReplicatedStorage.Shared.MueDefinitions`, sur décision d'un chef. Presque toutes les valeurs sont dans ce module.

**Modèle** : 30 blocs natifs. Studio a refusé l'envoi du maillage, et ce refus n'a pas été contourné. Un modèle importé sous `ReplicatedStorage.Assets.entities.Mue` remplacera les blocs du cocon tout seul ; ce remplacement n'a pas été essayé.

### Choix faits pendant la construction, à valider

Réglages provisoires, tous modifiables.

| Sujet | Choix |
|---|---|
| Repos | Le cocon disparaît pendant les 60 s, puis revient ailleurs, à 16 studs au moins des joueurs |
| Après une parade | Il garde sa place et reste calme 5 s |
| Latence | L'ouverture arrive 1,7 s après le début du signal, soit 0,2 s de marge |
| Juste dessous | Depuis le 24 décembre (version 244), la lampe le réveille même de tout près, sauf pile dessous ; avant, rien à moins de 4,8 studs |
| Faucheuse | Si elle interrompt une ouverture, les 20 s de lampe restent perdues |
| Places de secours | Faute de mieux, un cocon peut pendre devant une vitre au bout du wagon |
| Voile | Chez la victime seulement, une petite Mue s'ouvre devant la caméra : moitié de la largeur de l'écran au plus. Toujours en blocs |
| Troisième personne | Le cocon s'efface quand la caméra entre dedans ; sans cela, il bouchait l'écran |
| Animation | Antennes bien plus mobiles que dans l'export, et ailes visibles dès le début de l'ouverture |
| Fente | Elle s'élargit et s'éclaire au réveil : second signe, sans mouvement ni son |
| Couleurs | Éclaircies pour rester lisibles la nuit |
| Modèle importé | Version courte des poses : repliée et ouverte, avec un passage direct |
| Textes | `[Dry rustling]` au signal, `Its wings drained your lamp.` à l'ouverture |
| Sons | Signal : ailes d'insectes (9113977489, choix de Valentin, 24 décembre) ; ouverture inchangée. Se jouent en jeu ; équilibre pas encore jugé à l'oreille |

**Limite connue** : le serveur connaît la direction du corps, pas la hauteur du regard. Un joueur tourné vers le cocon mais qui regarde ses pieds est compté comme l'éclairant.

### Contrôles

- **Suite complète, éteinte** : 677/677 (622 avant), dont 55 tests de la Mue. De 1 à 6 joueurs **simulés** : ce n'est pas un vrai duo.
- **Éteinte** : aucun état publié. `PlayerAction` reste la seule RemoteEvent. Carte inchangée : 890 pièces, 22 lumières, train 530, pont 286.
- **Allumée, en solo** : rien avant la première traversée ; réveil en 0,95 s environ ; ouverture 1,7 s après ; lampe de 98 à 82 %, soit 20 s ; fermeture, puis retour ailleurs après 60 s.
- **Parades** : demi-tour et vraie touche F, sans coût.
- **Faucheuse** : quand elle regarde le wagon, le signal s'annule et les ailes ouvertes se replient.
- **Trois entités allumées** : le Veilleur arrive pendant que la Mue dort ; elle ne se réveille pas tant qu'il est là. Le Lest attend pendant qu'elle est éveillée.
- **Fins brutales** : joueur mis à terre pendant le signal, le cocon se rendort sans coût ; partie arrêtée ailes ouvertes, rien ne reste au retour au quai.
- **Vues** : première et troisième personne sur PC et iPhone 13 simulé couché, troisième personne en portrait. Le voile laisse les bords et l'interface visibles. Sur téléphone, les antennes sont petites : le son et le sous-titre comptent davantage.
- **Coût** : environ 0,04 ms par image pour une Mue ouverte sur ce PC, le double chez la victime. Durée d'image identique avec ou sans elle (16,7 ms). Serveur : moins de 0,01 ms par appel en moyenne avec 6 joueurs simulés.
- **Pas testé** : vrai duo, vrai téléphone, vraie latence, modèle importé, frappe de la Faucheuse pendant une ouverture. « Mouvements réduits » n'est vérifié que par les tests, pas à l'écran.
