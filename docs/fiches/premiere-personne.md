# Première personne

**Décision (Valentin, 22 décembre)** : première personne verrouillée pendant la partie, bras et mains visibles, animations plus immersives. Caméra libre sur le quai et pour les spectateurs.

## Essai du 22 décembre (Play solo piloté, version 176, rien d'enregistré)

Constaté : la vue tient du quai à la défaite ; prise par la fenêtre lisible, sans rotation de caméra pendant le lancer, jusqu'à environ 260 studs/s. Restent :

1. **Lampe** : elle suit le corps, pas le regard en hauteur (caméra à −58°, lampe à 0°).
2. **Objets** : la planche flotte sans mains et cache une bonne partie du bas de l'écran.
3. **Casiers** : clavier ouvert, `MouseBehavior` indiquait encore `LockCenter`. `closeButton.Modal` est déjà à `true` ; vérifier avec une vraie souris.
4. **Spectateur** : `LifeClient` change seulement `CameraSubject` ; prévoir la caméra libre.

## À construire

- Interrupteur `FirstPerson.Enabled` (éteint). Verrouillage à l'entrée en partie, retour à la caméra libre au quai, à la mort et en fin de partie.
- **Bras visibles** (R15, et repli propre en R6), mains posées sur l'objet tenu : planche, batterie à deux mains, pièces du levier, défibrillateur. Les autres joueurs voient la même prise.
- **Lampe orientée par le regard**, en local d'abord. Pour les autres joueurs, ne pas ajouter d'action réseau.
- **Mouvement** : léger balancement de marche et de course, inertie discrète des mains, respiration à l'arrêt, atterrissage, accroupissement. Coupés avec `ReducedMotionEnabled`.
- **Gestes** : ramasser, poser, condamner une fenêtre, taper un code, réarmer et tirer le levier, relever un coéquipier.
- **Prises de la Faucheuse** : garder l'horizon stable ; fondu très court si le lancer est désagréable.
- Aucune règle de repérage, de vitesse ou de difficulté ne change.

## Terminé quand

Suite de tests complète réussie, interrupteur éteint = version 176 ; allumé = une partie solo entière vérifiée par captures, casier compris ; iPhone simulé en portrait et paysage contrôlé.
