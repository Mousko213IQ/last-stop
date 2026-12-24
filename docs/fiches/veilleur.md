# Le Veilleur, complice de la Faucheuse

**En une phrase** : il avance quand personne ne le regarde ; s'il t'attrape, il ne te blesse pas, il te livre à la Faucheuse. Rôle et détection par la caméra validés par Valentin le 22 décembre. Modèle : [V2.1](../../assets/entities/veilleur/v2.1/README.md).

| Point | Règle |
|---|---|
| Où | Un seul wagon à la fois, jamais sur le pont |
| Abri | Toute la cabine du wagon A : il n'y vise ni n'y saisit personne, et s'en va après 8 s si le wagon est vide hors de la cabine (abri validé par Valentin le 22 décembre) |
| Quand | Après la première traversée, jamais pendant un répit de la Faucheuse |
| Signal | Gouttes, puis silhouette au bout du wagon, une main sur un siège |
| Parade | Un seul joueur qui le regarde le fige ; ou quitter le wagon |
| Marche | 3,42 studs/s ; avance et animation se figent et reprennent ensemble |
| Cible | Le joueur debout le plus proche. Jamais un joueur à terre, ni celui qui le relève |
| Saisie | 3 s : lampe éteinte, objet lâché, réparation interrompue, progression gardée |
| Libération | Seul après 3 s, ou dès qu'un coéquipier le regarde |
| Conséquence | Bruit qui attire la Faucheuse vers ce wagon pour sa prochaine action |
| Départ | Après une saisie, ou après assez de regard cumulé ; il disparaît hors de vue |

| Joueurs | Visites par partie | Regard cumulé pour le faire partir |
|---|---|---|
| 1 | 2 | 8 s |
| 2-3 | 2 | 8 s |
| 4-6 | 3 | 12 s |

**Avec la Faucheuse** : il se fige quand elle regarde dans son wagon. Elle ne frappe pas un joueur tenu, ni dans les 4 s suivantes. Le déplacement dû à la saisie ne compte pas comme un mouvement du joueur.

**Regard (`Look`)** : le client envoie seulement les changements « je le regarde / je ne le regarde plus », vers le centre de l'écran. Le serveur vérifie wagon, distance, obstacles et fréquence, avec une tolérance de 0,3 s. Pas de saisie si un regard vient d'arriver. Un tricheur ne peut que le figer.

**Allumé pour tous par Valentin le 24 décembre 2026, version 242.** **Version 244, même jour, après son essai** : en solo, 2 visites et 8 s de regard au lieu de 1 et 3 s ; ses 3 premières secondes immobiles ne comptent plus. La suite décrit la livraison du 22 décembre, entité éteinte.

## Dans Studio : construit et éteint (22 décembre 2026, version 190 ; abri complet, version 202)

**Essayer en Play dans Studio** : attribut `VeilleurPreview` = vrai sur Workspace, ou `DebugBridge:Invoke("Veilleur", true)`. Puis `DebugBridge:Invoke("VeilleurGo", "B")` (ou `"A"`) lance une visite tout de suite ; `VeilleurState` et `VeilleurStop` complètent. Sans effet dans une partie publiée.

**Allumer pour tous** : `Enabled = true` dans `ReplicatedStorage.Shared.VeilleurDefinitions`, sur décision d'un chef. Toutes les valeurs sont dans ce module.

**Modèle** : blocs natifs pour l'instant. Studio a refusé l'envoi du maillage, car l'Assistant n'a pas accès au dossier. Pour l'autoriser : Assistant Settings, MCP Permissions, Local file access, ajouter `assets/entities/veilleur/v2.1/export`. Une fois importé et rangé sous `ReplicatedStorage.Assets.entities.Veilleur`, le modèle remplace les blocs tout seul ; s'il ne charge pas, les blocs reviennent. **Attention** : la place appartient au compte d'Abderrahim (`mousko_mdm2`) ; un asset privé de Valentin peut ne pas s'y charger.

### Choix faits pendant la construction, à valider

| Sujet | Choix |
|---|---|
| Sièges | Il n'en reste parfois que 2 par wagon. Sans dossier libre assez loin, il se tient au bout du wagon, bras pendant |
| Rythme | Première visite 25 à 60 s après la première traversée, puis 50 à 90 s entre deux. Une visite dure 60 s au plus |
| Signal | 2,6 s de gouttes, puis 3 s immobile. Il n'apparaît jamais sous un regard ; après 14 s il renonce et la visite ne compte pas |
| Geste de saisie | Commence à 4,6 studs, 1,47 s avant le contact. S'éloigner ou le regarder l'arrête |
| Joueur entre les sièges | Atteint jusqu'à 8,4 studs, puis ramené dans l'allée et soulevé de 1,6 stud |
| Bruit | Gardé en mémoire par la Faucheuse jusqu'à sa prochaine action, 40 s au plus |
| Couleurs | Ivoire assombri (136, 106, 76), car celui de l'export devenait blanc bleuté en jeu. Encre bleu nuit pour rester visible |
| Son | Murmure (9114228524, choix de Valentin, 24 décembre) quand il apparaît, puis plus grave quand il saisit ; sous-titre `[Whispering]`. Toujours aucun son pour les gouttes |

### Contrôles

- **Suite complète, éteint** : 590/590 (517 avant), dont 59 tests du Veilleur, 6 de la règle commune, 8 du lecteur de poses. 1 à 6 joueurs **simulés** : ce n'est pas un vrai duo.
- **Abri, version 202** : 678/678 avec le Lest et la Mue. En Play solo, un joueur qui passe la porte pendant le geste de saisie y échappe.
- **Éteint, en partie** : aucune présence, aucun état publié ; les messages `Look` sont ignorés.
- **Allumé, Play solo** : gouttes, silhouette, marche, gel en 0,1 s environ, reprise 0,3 s après, départ à 3 s de regard, saisie de 3 s, retour debout, protection de 4 s, planche lâchée, lampe éteinte, dynamo interrompue à 11,8 % sans perte, gel de 7 s pendant un regard de la Faucheuse, puis balayage 1,6 s après la saisie. Une visite est aussi partie toute seule dans une partie normale. Mort et fin de partie pendant une tenue : joueur rendu.
- **Vues** : première personne, vue normale, iPhone simulé (750 × 381).
- **`Look`** : messages de mauvais type ou avec argument en trop refusés ; à 60 messages par seconde, 8 comptent.
- **Coût** : 0,05 ms par image sur ce PC pour la pose et les 45 pièces ; 16,67 ms par image avec et sans lui.
- **Pas testé** : vrai duo (libération par un coéquipier), vrai téléphone, option « mouvements réduits », modèle importé.
