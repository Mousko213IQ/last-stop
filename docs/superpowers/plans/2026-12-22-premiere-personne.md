# Première personne : plan de construction

Étape 1 des nouveautés du 22 décembre 2026. Spécification : [`docs/fiches/premiere-personne.md`](../../fiches/premiere-personne.md). Accord de Valentin donné le 22 décembre pour construire sans attendre une nouvelle validation, **livré éteint**.

## Départ

Version 176, mode Édition, signature conforme (`Map` 890 pièces et 22 lumières, `Map.Train` 530, `Pont` 286). Suite existante en Play solo : **493/493**.

## Principe

Une seule chose décide de tout : `FirstPersonDefinitions.isEnabled()`. Éteint, le nouveau client s'arrête à sa première ligne et les scripts existants suivent leur ancien chemin. Dans Studio seulement, l'attribut `Workspace.FirstPersonPreview` permet d'essayer en Play sans toucher à la source.

Aucune décision n'est prise côté client. Le serveur garde la vitesse, les objets, les prises et la mort. Aucune action réseau ajoutée.

## Architecture

| Élément | Rôle |
|---|---|
| `Shared.FirstPersonDefinitions` | Interrupteur et toutes les valeurs réglables |
| `Shared.FirstPersonRules` | Calculs purs : quand verrouiller, balancement, inertie, prises des mains, gestes, fondu du lancer. Testés |
| `StarterPlayerScripts.FirstPerson` | Point d'accès des autres scripts : vue active, direction du regard, force des secousses |
| `StarterPlayerScripts.FirstPersonArms` | Bras R15 par `IKControl` ; rien en R6 |
| `StarterPlayerScripts.FirstPersonClient` | Caméra, objet tenu, lampe, gestes, fondu |
| `UnitTest.Cases.FirstPerson_Test` | Tests de la logique |

Branchements dans l'existant, courts et conditionnés : `MonsterClient` (secousse), `LockerUI` (geste du doigt), `InteractionVisuals` (reflet des pièces selon le regard), `CarryService` (objet plus près du corps pour que les mains l'atteignent), `DebugBridge` (allumer pour un essai).

## Étapes

1. Sauvegarde `ServerStorage.Backups.PremierePersonne_avant`, comparée aux originaux.
2. Nouveaux modules et tests, inertes tant que rien ne les appelle.
3. Branchements en une seule passe, après vérification que les sources n'ont pas bougé.
4. Éteint : suite complète, puis partie solo de contrôle.
5. Allumé : partie solo complète par captures, iPhone simulé en portrait et paysage.
6. Signature, console, RemoteEvent unique, Ctrl+S, documentation, pull request.

## Bilan (22 décembre)

Les six étapes sont faites. Éteint : 517/517 et partie témoin conforme. Allumé : partie solo et iPhone simulé contrôlés. Version enregistrée : 183, non publiée. Détail, limites et choix à valider : [fiche](../../fiches/premiere-personne.md).

Corrigé en cours de route : caméra ramenée sur l'œil et coudes gardés bas (les bras masquaient la vue), ombre du corps retirée du faisceau de la lampe, corps aligné sur le regard, bras cachés à terre.

## Retour arrière

Laisser `Enabled = false`. Pour tout retirer : remettre les scripts de `PremierePersonne_avant` et supprimer les six nouveaux modules, avec l'accord d'un chef.
