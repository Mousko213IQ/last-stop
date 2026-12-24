# Première personne

**Décision (Valentin, 22 décembre)** : première personne verrouillée pendant la partie, bras et mains visibles, animations plus immersives. Caméra libre sur le quai et pour les spectateurs.

**Mise à jour (Valentin, 24 décembre)** : le jeu est **entièrement en première personne**, quai et écran de fin compris. **Allumée** en version 239. Restent libres la cinématique d'intro (la caméra appartient alors à `IntroClient`, qui remontre le corps du joueur) et la vue d'un joueur mort. Là où la suite de cette fiche dit « éteinte » ou « caméra libre au quai », c'est l'état du 22 décembre.

**État (22 décembre)** : construite et enregistrée dans la place en ligne, **éteinte**. Version 176 avant, 183 après. Rien n'est publié. Plan : [`2026-12-22-premiere-personne.md`](../superpowers/plans/2026-12-22-premiere-personne.md).

## Allumer, éteindre

- **Essayer en Play dans Studio**, sans toucher à la source : barre de commande côté serveur, `workspace:SetAttribute("FirstPersonPreview", true)`, avant de monter dans le train. L'attribut disparaît à l'arrêt du Play et n'a aucun effet dans une partie publiée.
- **Allumer pour de bon** : `Enabled = true` dans `ReplicatedStorage.Shared.FirstPersonDefinitions`. Décision d'un chef. Le test « FP livrée éteinte » échouera alors : le modifier en même temps.
- **Éteindre** : remettre `false`. Le jeu retrouve le comportement de la version 176.

## Ce qui est fait

| Sujet | Résultat |
|---|---|
| Verrouillage | Bascule dans le noir de l'intro, tient pendant la survie, à terre compris. Vue libre au quai, dès l'écran de fin, et pour un mort (spectateur) |
| Bras (R15) | Mains posées sur la planche, la batterie, le défibrillateur, le fusible et les pièces du levier. Les autres joueurs voient la même prise |
| R6 | Vue verrouillée, objet visible, pas de pose de mains |
| Lampe | Suit le regard, sur l'écran du joueur seulement. Pour les autres, elle reste fixée au buste |
| Mouvement | Seule la position de la caméra bouge, jamais l'angle : l'horizon reste stable. Tout s'arrête avec `ReducedMotionEnabled` |
| Gestes | Ramasser, poser, condamner, taper un code, tourner la dynamo, réarmer, relever. Le tirage du levier garde son animation à deux mains |
| Prises | Horizon stable, un seul fondu au noir d'environ 1 s au moment du lancer |

Aucune règle de repérage, de vitesse ou de difficulté ne change. Aucune action réseau ajoutée : `PlayerAction` reste la seule RemoteEvent.

## Où sont les choses

- Réglages : `Shared.FirstPersonDefinitions` (amplitudes, prises, lampe, gestes, fondu). Calculs testés : `Shared.FirstPersonRules`.
- Client : `FirstPerson` (accès pour les autres scripts), `FirstPersonArms` (bras), `FirstPersonClient` (caméra, objet, lampe, gestes, fondu), dans `StarterPlayerScripts`.
- Branchements : `MonsterClient`, `LockerUI`, `InteractionVisuals`, `CarryService`, `DebugBridge`.
- **Direction du regard, pour le Veilleur** : `require(StarterPlayerScripts.FirstPerson).gaze()`, côté client. Rend un `CFrame` : position de l'œil et `LookVector` = regard, sans le balancement. Vérifier `isActive()` avant.
- Sauvegarde : `ServerStorage.Backups.PremierePersonne_avant` (9 scripts).

Deux pièges pour la suite : le moteur oriente le corps selon l'axe caméra vers `Camera.Focus`, donc avancer `Focus` autant que la caméra ; et la tête, même invisible, fait de l'ombre à la lampe du joueur.

## Vérifications du 22 décembre

Toutes en Play solo piloté sur PC, sauf mention contraire.

| Contrôle | Résultat |
|---|---|
| Suite complète, éteint | 517/517 (493 existants, 24 nouveaux) |
| Partie témoin éteinte : quai, intro, survie, objet, lampe, prise, à terre, fin forcée en victoire, retour au quai | Caméra classique à la troisième personne du début à la fin, rien de la première personne n'apparaît |
| Allumé, par captures : quai, wagon B, objets, casier, dynamo, réarmement, levier, victoire, retour au quai | Bon |
| Allumé : prise par la fenêtre, balayage et prise sur le pont, à terre, défaite | Bon, roulis de 0° pendant les deux lancers |
| Balancement de l'œil | Repos 0,02 stud, marche 0,05, course à 20 studs/s 0,07 |
| Accroupissement derrière un abri | L'œil descend de 1,8 stud |
| Coût par image | 0,06 ms en moyenne, 0,11 ms au pire sur 360 images, mains vides, sur ce PC |
| iPhone 17 Pro **simulé**, portrait et paysage | Planche, barre d'objets et clavier du casier lisibles ; un appui tactile simulé arrive au serveur |
| Avatar R6 | Vue verrouillée, aucune erreur ; objet en main non essayé |
| Carte | 890 pièces et 22 lumières, train 530, pont 286 : inchangée |

## Pas encore testé

- **Deux joueurs** : prise vue par les autres, geste de relever un coéquipier, caméra du spectateur.
- **Vrai téléphone** : confort, images par seconde, visée au doigt.
- Mouvements réduits en jeu (couverts par les tests unitaires seulement).
- Goupille du levier en main (mêmes réglages que la poignée).
- Vraie souris sur le clavier du casier (clic simulé : bon).

## À valider par un chef

1. À terre, on reste en première personne, bras cachés pour garder l'écran lisible.
2. La vue redevient libre dès l'écran de fin, avant le retour au quai.
3. Spectateur : caméra classique autour du coéquipier.
4. Secousse du BOOM divisée par deux en première personne (`ShakeScale`).
5. Objet porté un peu plus près du corps pour tout le monde, quand c'est allumé, pour que les mains l'atteignent.
6. Buste et jambes non affichés ; le joueur ne voit plus son ombre quand sa lampe est allumée.
