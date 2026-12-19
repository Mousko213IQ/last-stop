# LAST STOP — Essais solo du 17 décembre 2026

Place cloud 137362623389121, version 154 affichée en Édition. Une session Play pour la suite serveur, puis deux parties sur le même serveur Play neuf. Un avatar. Positionnement assisté pour monter à bord, rejoindre plusieurs postes et provoquer une exposition sur le pont. Interactions normales au clavier et par clics automatisés. Code lu sur le carnet via l’arborescence. Ces essais ne mesurent ni la difficulté d’une première découverte ni le temps de partie naturel.

## Résultats

- Suite serveur existante, 486 réussites sur 486 en 34,479 s. Aucune erreur de script relevée dans la console consultée pendant les deux parties.
- Partie 1, victoire. Code faux suivi de ERR puis bonne saisie sur PC. Pose de la poignée interrompue après 1,1 s sur 1,5 s, pièce conservée. Pose complète réussie. Traversée de B à A avec bielle par les rampes et l’axe du pont en marche pilotée sans saut. Réarmement interrompu puis terminé. Tirage de 0,95 s annulé sans départ, maintien complet suivi du départ de 18 s, résultat Aboard et retour au quai.
- Partie 2, défaite volontaire. Nouveau casier, nouveau code, deux pièces à trouver et deux billets. Fermeture du clavier en s’éloignant. Planche consommée pour la fenêtre B7, attribut Boarded confirmé. Poignée en main, avatar immobile à découvert au centre du pont. Premier balayage, frappe après 2,2 s, objet lâché, relevé automatique après 10,01 s et reprise de la poignée. Deuxième frappe au même endroit, défaite immédiate et retour au quai. État Life effacé.

## Corrigé en version 157 — Invite de ramassage indisponible

1. En solo, tenir la poignée et subir une frappe au milieu du pont. Rester à portée de la pièce lâchée.
2. Pendant « Getting back up… », l’interface client contient « E / Pick up / Lever handle ». E laisse les mains vides. Une fois debout, la même touche reprend la pièce.
3. Rester exposé avec la pièce. Après la deuxième frappe, la même invite figure encore à côté de « Everyone is down. ».

Le refus de ramasser à terre est cohérent. L’invite suggère à tort que l’action est disponible. Priorité modérée. Masquer localement les invitations de ramassage en dehors de l’état debout et de la survie. Conserver les interactions des coéquipiers. Vérifier la réapparition de l’invite après relevé sans devoir quitter la zone.

**Contrôle après correction.** Dans InteractionVisuals, chaque client conserve la distance propre à chaque PickUpPrompt et la ramène à zéro quand son joueur ne peut plus ramasser. Le serveur conserve la maîtrise de Enabled. Essai solo avec une planche et deux frappes déclenchées par DebugBridge.LifeHit. Portée de 7 studs debout, 0 à terre, 7 au relevé, 0 en fin de partie. L’invite revient sur place, la planche est récupérable et aucune invite ne reste à la défaite. Suite serveur réussie, 486/486. Reste à observer un second joueur et une bielle placée en hauteur.

## Langues — Version 157

26 panneaux modifiés pour 16 textes distincts. Source anglaise, table LocalizationService.LastStop de 207 entrées pour français, espagnol et portugais brésilien. Le choix dépend de la langue Roblox du joueur. Les traductions cloud supplémentaires dépendent du Creator Dashboard. Aucune modification du tableau de bord. Contrôle du traducteur local sur les quatre langues, 828 comparaisons conformes. Essais complémentaires en fr-ca et es-mx, et vérification du repli anglais en de-de. Code 042 conservé. Interface française vue sur iPhone 13 simulé. Contrôler la longueur des traductions sur téléphone physique et les combinaisons de sous-titres encore inédites.

## À reproduire sur téléphone — Saisie du casier K2

Sur iPhone 13 simulé, une série de clics automatisés 1, 2, 3 a affiché 1 2 -. Lors d’un autre essai visant 3, 7, 4, la trace des événements Activated n’a enregistré que Key2. Le ciblage de l’automatisation est donc lui-même suspect. Aucune preuve d’une perte du troisième chiffre par le serveur. Sur PC, les trois touches attendues ont été activées et le casier s’est ouvert. Sur iPhone simulé, la saisie au clavier physique simulé a aussi ouvert le casier.

Sur un vrai téléphone, essayer une saisie espacée puis rapide sur plusieurs casiers, dont un code avec un chiffre répété. Filmer les touches et l’affichage. Comparer les activations locales aux chiffres acceptés par le serveur. Refaire le test pendant une annonce radio.

## Retour de jeu et limites

Le contraste entre une pièce vitale à récupérer et la seconde frappe est intéressant. Sur cet essai, le second balayage a démarré 4,29 s après le relevé, la seconde frappe a touché 11,84 s après le relevé. L’avatar est resté volontairement immobile. Mesurer le temps pour reprendre la pièce et regagner un vrai abri avant de modifier le délai. La signalétique française du wagon côtoie les commandes anglaises, à harmoniser si ce mélange gêne les nouveaux joueurs.

À deux, prioriser la réanimation pendant la récupération d’une pièce, les tirages simultanés du levier, la traversée avec batterie, et la victoire avec un joueur resté sur le pont. Vérifier aussi les six abris et le mixage du cœur sur appareil réel. Les animations Blender V4.9 ne sont pas validées par ces essais.

Simulateur remis sur le profil d’origine, Play arrêté et mode Édition confirmé. Aucun changement de script sauvegardé, aucune publication.
