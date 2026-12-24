# Fiches de jeu : première personne et entités secondaires

Décisions de Valentin, 22 décembre 2026. **Toutes les valeurs sont des points de départ non testés**, à placer dans des modules partagés et à régler en jouant.

| Fiche | Rôle | État |
|---|---|---|
| [Première personne](premiere-personne.md) | Vue du joueur pendant la partie | Allumée le 24 décembre |
| [Le Veilleur](veilleur.md) | Complice de la Faucheuse, dans les wagons | Allumé le 24 décembre |
| [Le Lest](lest.md) | Retient la cheville sur le pont | Allumé le 24 décembre |
| [La Mue](mue.md) | Attirée par la lampe, porte-bagages | Allumée le 24 décembre |

## Règles communes

- **Tout a été allumé par Valentin le 24 décembre 2026** (version 242), avant le bilan de difficulté à deux. À la livraison, le 22 décembre : **tout est livré éteint.** Un interrupteur par nouveauté dans un module partagé, à `false` dans la place enregistrée. Éteint = comportement identique à la version 176. La règle « aucune entité hostile de plus avant le bilan de difficulté » (Valentin, 17 décembre) reste donc respectée. L'activation est décidée par un chef après le bilan solo d'Abderrahim et le duo.
- **Une seule entité secondaire active à la fois**, jamais pendant la première traversée, les 2 dernières minutes, les 18 s du départ ou la fin de partie.
- **Un signal et une parade** pour chaque comportement. Aucune ne met à terre directement.
- **La Faucheuse reste prioritaire.** Aucune entité n'impose une parade contraire à la sienne au même moment.
- **Réseau.** Toujours une seule RemoteEvent, `PlayerAction`. Deux actions ajoutées, validées par Valentin le 22 décembre : `Look` (Veilleur) et `Struggle` (Lest). Le serveur contrôle l'état du joueur, la distance, la fréquence et ignore l'action si l'entité est éteinte.
- **Couleur.** Le blanc pur est réservé aux yeux de la Faucheuse. Ivoire nettement plus chaud et plus faible pour les autres.
- **Accessibilité.** Rien ne clignote au-dessus de 2,5 Hz ; `ReducedMotionEnabled` coupe balancements et secousses.
- **Modèles.** Envoi sur Roblox autorisé par Valentin le 22 décembre, en assets privés de son compte, avec repli en pièces natives si un modèle ne se charge pas. Vérifier le chargement chez Abderrahim.
- **Texte joueur en anglais.**
