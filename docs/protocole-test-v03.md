# Protocole de test LAST STOP, version 2 (8 déc. 2026, après relecture de GitHub et de Studio)

> **Périmé, conservé comme trace (22 décembre 2026).** Écrit avant les wagons élargis et les chantiers 1-2b à 7. Pour les essais actuels, suivre les contrôles restants de [`en-cours.md`](en-cours.md).

Remplace la version 1. Textes joueur relevés dans les modules de Studio (ils doivent tous être en anglais).

## Ce qui a changé depuis la version 1 (GitHub, PR n° 27 du 8 déc.)
- **Cinématique d'intro (phase 6) : plan seulement, rien de construit** (`docs/superpowers/plans/2026-12-08-v03-phase6-intro.md`, « après le test réel ★ »). Le jeu contient toujours l'intro **provisoire** : phase `Intro` de 4 s (fondu au noir 1 s, téléportation à 1,5 s, fondu retour 1 s). **Ne cherche donc ni plans de caméra, ni assise animée, ni annonce, ni coups sur le toit dans l'intro** : ce n'est pas un bug s'ils manquent.
- Décisions notées pour plus tard (hors test) : coups du wagon A vers le B, version courte, secousses désactivables en phase 8.
- Studio inchangé : carte 878 parts / 22 lumières, pont 294, 344/344 tests, console propre.

## Commandes
PC : ZQSD/WASD, Espace, **Maj gauche** courir, **F** lampe, **G** lâcher, **E** (touche affichée) pour une invite ; **maintenir** = garder la touche enfoncée. Mobile : boutons Interact, Drop, Lamp, Run.
Lancements : **[SOLO]** Play (F5). **[2J]** Test > Clients and Servers, 2 joueurs. **[MOB]** Device Simulator (téléphone) puis Play.
Console : Affichage > Sortie. Note toute ligne rouge.
**Aide de ma part pendant que tu joues** : je peux déclencher via `DebugBridge` (Play Studio seulement, rien de durable) : train qui arrive dans N s (`RepairTrainIn`), pannes imposées (`ForceBreakdowns`), saut ou balayage du monstre à la demande (`MonsterForce`), mise à terre (`LifeHit`), accélération du voyage (`SetTimeScale`). Dis-moi « étape N, déclenche-le ».

## A. Quai et départ [SOLO]
1. Play. Tu apparais sur le quai (pas dans le train). Attendu : gare, brume, pas de vide infini ; console sans rouge.
2. Longe les deux bouts du quai, le fond, la voie ; saute les barrières. Attendu : impossible de sortir (grilles, heurtoirs, murs invisibles). Retour automatique sur le quai en moins d'une seconde si tu t'éloignes (rare).
3. Essaie de passer sous les wagons et dans le trou entre les deux wagons du quai. Attendu : bloqué.
4. Lis les panneaux. Attendu : `Panneau_Passage` du wagon 2 « WAGON 1 », du wagon 1 « WAGON 2 », sans flèches ; tout en anglais.
5. Porte du wagon A (x<0, côté quai). Attendu : fermée, on n'entre pas.
6. Monte dans le wagon B (x>0). Attendu : décompte en haut de l'écran avec joueurs à bord et secondes (anglais) ; solo : départ ~5 s après être monté.
7. Ressors avant la fin. Attendu : le décompte s'annule ; remonte.
8. Reste dans l'encadrement d'une porte pendant la fermeture. Attendu : voyants clignotants, avertissement, la porte rouvre ; après 3 essais, replacement doux dans le wagon (jamais de mort, jamais sur la voie).
9. Départ puis passage au noir (intro provisoire de 4 s). Attendu : fondu au noir, arrivée dans le wagon B sur le pont, fondu retour. Console sans erreur.

## B. Pont, lampes, objets [SOLO]
10. Dans le B : veilleuses faibles, formes visibles, pas de noir total ; la caméra n'est pas bloquée par une affiche.
11. Par les fenêtres : wagon A éclairé à ~100 studs, garde-corps, brume. Aucune chute possible dans le ravin.
12. Traverse du B au A en marchant puis en courant (Maj). Attendu : ~6 s puis ~5 s ; première traversée calme (pas d'attaque avant ton entrée dans le A + 8 s).
13. Wagon A : indices (tableau « DASHBOARD », « DRIVER'S LOG » à lire avec « Read », horloge à aiguille), casier du conducteur : invite « Take lamp ». F allume/éteint ; lumière à l'épaule.
14. Objet (fusible, planche) : invite « Pick up », un seul objet à la fois (le 2e est refusé). **G** : il tombe devant toi, jamais dans le sol. Texte « Holding: … » visible.
15. Batterie (B) : lente (~10 studs/s), lampe inutilisable, Maj sans effet. **G** : « BANG! », sous-titre directionnel, le monstre se tourne.

## C. Réparations [SOLO]
16. Casier à code (B) : clavier 10 touches cliquable ; 3 chiffres justes : « *Click* Locker open. » ; faux : « *Buzz* Wrong code. » et effacement sans blocage. Code dans le « DRIVER'S LOG » du A (« Spare brake crank: locker N, code XXX »). La manivelle apparaît **debout dans le casier, sans traverser la porte, sans cacher de touches**.
17. Fusibles (panneau « FUSE PANEL », invite « Insert fuse ») : boîte du B = 2 bons + 3 leurres (couleur + symbole ●▲■◆). Mauvais : « *Spark* Wrong fuse. », reste en main. Bons : « ALL SYSTEMS OK », lumière du A revient.
18. Batterie : « Plug in battery » (maintien court) puis « Crank dynamo » (maintien long, bruyant). Lâche en cours puis reviens : progression conservée.
19. Frein : « Fit brake crank » puis « Turn brake crank » (maintien long, très bruyant). Progression conservée. Message « The brake won't release. Check the dashboard. » tant qu'une panne reste.
20. Planches : « Board up » sur une fenêtre latérale, 4 planches max ; sans planche : « You need a plank. » La planche couvre toute la vitre ; une planche posée ne s'enlève pas. Objets jamais à moitié sous le sol.
21. À chaque réparation : « Repaired: … » et du bruit qui attire le monstre.

## D. Monstre et sons [SOLO]
22. Saut : BOUM + pas qui se déplacent, sous-titres « BOOM » et « Footsteps on the roof » avec flèche de direction, secousse légère. Sons audibles et pas agressifs (Boom 0,45 ; pas, grondement, grognement 0,5). Console : aucun « failed to load » (sinon note l'ID).
23. Regard par une fenêtre : le faisceau balaie puis se fixe. **Immobile dans le faisceau : rien. Tu bouges : grognement (« Growl »), faisceau rouge, ~2 s d'esquive, puis coup si tu es encore dans le faisceau.** Sors du cône ou colle-toi au mur entre deux fenêtres : pas de coup. Fenêtre planchée : pas de regard par là.
24. Lampe allumée derrière une fenêtre : le regard y va en priorité.
25. Balayage du pont (grondement « Low rumble », faisceau tournant de 130 studs) : sur la voie, même immobile, tu es repéré. **Derrière un des 6 abris** (zigzag x 2976 à 3024), non. Le faisceau affiché = la portée de repérage.
26. Course : en courant, bruit (rayon 25 studs) qui attire ; marcher est silencieux.
27. Répit de 25 s entre pics : seulement pas et faux signaux. Pic pendant les 18 s du départ.
28. Console : aucune erreur pendant tout ce passage.

## E. Fin de partie et mort [SOLO]
29. Frein final : maintenir « Release brake » 3 s (relâcher = remise à zéro). Attendu : « Brake released! Everyone into wagon A! » et **« DEPARTING IN 18 » compté en haut**, pas d'annulation. Finis à bord du A : « You escaped », retour au quai, tout le monde debout.
30. Collision : demande-moi `RepairTrainIn 30` (ou attends ~11 min). Reste hors du A : « Collision ». Pendant la survie, pas de chiffres : horloge à aiguille, radio (« [Radio] Oncoming train on your line. Five minutes. », 2 min, 1 min, 30 s), klaxon « Distant train horn », phare qui grandit.
31. À terre (laisse-toi frapper ou dis-moi `LifeHit`) : « You've been hit! », corps couché immobile, écran assombri, barre de 30 s, chutes en haut à gauche, objet lâché, lampe gardée, **aucune invite visible pour toi**. Solo : « Getting back up… » à 10 s, une seule fois. 2e chute : « Everyone is down. » défaite immédiate, **sans flèches ni cases de chutes**.
32. Bouton « Réinitialiser » de Roblox désactivé en survie.

## F. 2 joueurs [2J] (ce qui compte pour ★)
33. Les deux arrivent sur le quai. Un seul à bord : pas de départ (seuil 2). Les deux à bord : départ 5 s après « tous à bord ».
34. Un reste sur le quai : départ après 20 s ; il attend le train suivant.
35. Sur le pont : chacun voit les objets, portes et lampes de l'autre à la même place, au même état.
36. Dynamo et manivelle à deux : ~×1,7 plus vite. Fusibles : un emplacement par joueur.
37. L'un à terre : l'autre voit « Help up » (maintien 4 s, un seul sauveteur à la fois, lâcher ou s'éloigner = zéro, silencieux). Coéquipier à terre signalé à travers les murs, « %s is down! ».
38. Mort + défibrillateur (A, avant la mi-partie) : invite « Revive » 3 s, il se relève sur place. Après la mi-partie : « Too late to revive », il devient spectateur (« Spectating … », ◀ ▶ pour changer).
39. Victoire d'équipe : un joueur dans le A, l'autre sur le pont : les deux gagnent.
40. Un joueur quitte en cours : pas de crash, le monstre se recale.

## G. Mobile [MOB]
41. Portrait puis paysage : boutons Interact, Drop, Lamp, Run visibles, assez gros, sans recouvrir sous-titres ni pad.
42. Casier au doigt ; Run marche (refusé avec la batterie) ; ◀ ▶ de spectateur tactiles.
43. Pas de chute de fluidité pendant balayages et sauts.

## H. Transversal
44. Aucun texte en français visible. Rien sous le sol, aucun joueur sous un wagon, pas d'invite sur un mort, pas de son qui boucle après la partie.
45. Trois parties d'affilée en solo : pas de ralentissement, pas d'objet en double.

Réponse attendue : « étape N : OK » ou « étape N : KO, parce que… » (capture ou ligne de console si possible).
