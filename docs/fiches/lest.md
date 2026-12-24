# Le Lest, poids au bout du pont

**En une phrase** : trop près du garde-corps, il attrape ta cheville et te retient avant le passage de la Faucheuse. Lutte validée par Valentin le 22 décembre. Modèle : [V3](../../assets/entities/lest/v3/README.md), [essai jouable](../../assets/entities/lest/v3/qte.html).

| Point | Règle |
|---|---|
| Où | Garde-corps du pont, sur la lisse basse, jamais près d'une rampe ou d'un abri |
| Signal | Grincement de câble et crochet qui racle, puis masse sombre visible sur la lisse |
| Parade | Marcher à plus de 4 studs du garde-corps |
| Saisie | Le joueur ne peut plus avancer, garde sa vue, son objet et sa lampe |
| Lutte | Curseur sur une barre : réussir 2 fois dans la zone (32 % de la barre), environ 4 s au total |
| Commande | Espace sur PC, grand bouton sur téléphone |
| Coéquipier | Il peut le libérer tout de suite en maintenant une touche près de lui |
| Échec | Le Lest lâche après le balayage : le joueur a été exposé, la Faucheuse applique ses règles habituelles |

**Équité** : la saisie ne commence que si le prochain balayage laisse la durée complète de la lutte plus 2 s pour s'abriter. Jamais deux joueurs tenus à la fois. En solo, une seule saisie par partie ; 2 à 2-3 joueurs ; 3 à 4-6.

**Réseau (`Struggle`)** : le serveur fixe l'heure de départ et la vitesse du curseur, et juge chaque appui avec une petite tolérance de latence ; un seul appui compté par passage. Le client n'envoie jamais « réussi ».

**Allumé pour tous par Valentin le 24 décembre 2026, version 242.** La suite décrit la livraison du 22 décembre, entité éteinte.

## Dans Studio : construit et éteint (22 décembre 2026, version 197)

**Essayer en Play dans Studio** : attribut `LestPreview` = vrai sur Workspace, ou `DebugBridge:Invoke("Lest", true)`. Traverser jusqu'au wagon A, puis rester à moins de 4 studs du garde-corps entre les wagons. `DebugBridge:Invoke("LestGo")` lance une attaque tout de suite, à l'emplacement le plus proche ; `LestState` et `LestStop` complètent. Sans effet dans une partie publiée.

**Allumer pour tous** : `Enabled = true` dans `ReplicatedStorage.Shared.LestDefinitions`, sur décision d'un chef. Presque toutes les valeurs sont dans ce module.

**Modèle** : 41 blocs natifs. L'envoi du maillage a été refusé par Studio et n'a pas été contourné. Un modèle importé sous `ReplicatedStorage.Assets.entities.Lest` remplacera les blocs tout seul ; s'il ne charge pas, les blocs reviennent. La place appartient à `mousko_mdm2` : un asset privé de Valentin peut ne pas s'y charger.

### Choix faits pendant la construction, à valider

| Sujet | Choix |
|---|---|
| Faucheuse | Elle retarde son balayage pendant la prise, puis en lance un après un échec. Lest éteint, elle se comporte exactement comme avant |
| Où | Seulement entre les deux wagons, à 6 studs des abris et des rampes |
| Rythme | 0,6 s près du bord avant l'attaque. Ensuite 45 s d'attente après une prise, 12 s après une esquive |
| Aide | Un coéquipier peut encore libérer le joueur après l'échec, avant le balayage |
| Première traversée | Finie dès qu'un joueur a atteint le wagon A |
| Bras | Ses câbles s'allongent jusqu'à 1,7 fois pour atteindre la vraie cheville. Le joueur n'est pas tiré vers le bord |
| Sécurité | Sans balayage, il lâche au bout de 16 s |
| Couleurs | Corps et bras éclaircis, faible lueur ambrée fixe dans la fente : avec les couleurs d'origine, la main était invisible sur le tablier |
| Début de lutte | Un appui dans les 0,3 premières secondes n'est pas envoyé : un saut commencé juste avant ne gâche plus un passage |
| Téléphone | Bouton « PULL » de 108 pixels à la place du saut ; l'appui compte dès le toucher |
| Manette | Bouton A pour lutter, X pour aider |
| Première personne | La vue reste libre. Les jambes du joueur tenu apparaissent ; il faut baisser les yeux pour voir la main |
| Sons | Signal : échelle qui grince sous l'eau (9120335254, choix de Valentin, 24 décembre), puis le crochet. Se jouent en jeu ; équilibre pas encore jugé à l'oreille |

### Contrôles

- **Suite complète, éteint** : 622/622 (590 avant), dont 32 tests du Lest. De 1 à 6 joueurs **simulés** : ce n'est pas un vrai duo.
- **Faucheuse, Lest éteint** : ancienne et nouvelle version comparées sur 12 parties simulées. 2 342 événements identiques, dont 189 balayages.
- **Éteint, en partie** : aucune présence, aucun état publié près de la lisse. `PlayerAction` reste la seule RemoteEvent.
- **Allumé, déclenchement naturel en solo** : rien avant la première traversée ni à 5 studs ; signal à 2,5 studs ; esquive en s'écartant ; seconde attaque, prise, échec, balayage, lâcher ; puis plus rien, limite solo atteinte.
- **Lutte** : deux appuis réussis sur la vraie touche Espace libèrent, sans saut. Même résultat avec le bouton sur iPhone 13 simulé (749 × 388).
- **`Struggle`** : 11 messages mal formés sans effet ; 950 messages en rafale ne libèrent pas.
- **Fins brutales** : joueur mis à terre ou partie arrêtée pendant une prise, il est lâché et rien ne reste. Le départ d'un joueur n'est testé qu'en simulation.
- **Vues** : première personne et vue normale, des deux côtés du pont.
- **Coût** : 0,04 ms de calcul de pose par image sur ce PC, sans le déplacement des 41 pièces.
- **Pas testé** : vrai duo (aide d'un coéquipier, prise vue par un autre joueur), vrai téléphone, vraie latence, option « mouvements réduits », modèle importé, avatar R6.
