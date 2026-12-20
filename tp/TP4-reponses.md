# TP4 — Réponses (Sujet 14 : Conventions de stage d'été)

Nom : Yosr Ferjani — équipe LIBIS 2 · G4

Story du TP : **US-01 — Déposer une demande de convention** ([`docs/stories/US-01-deposer-une-demande.md`](../docs/stories/US-01-deposer-une-demande.md)).
Plan du code : [`docs/modeles/sequence-deposer-demande.drawio.png`](../docs/modeles/sequence-deposer-demande.drawio.png).

> Ce fichier ne contient que la **partie 1** (Q1 et Q2). Les parties 2 à 4 (règles, intégration continue, pull request) viennent ensuite.

## Q1. Lire l'exemple fourni

Le dépôt de départ contient déjà RM-01 et un seul exemple testé : l'**exemple 5** (Chahrazed, Mme Ben Salah, stage du 30/06 au 30/07 : refusée, RM-01, code 400). À l'ouverture du Codespace, `pytest` affiche 2 passed : `test_regle[exemple 5]` et `test_contrat[exemple 5]`.

- **a)** Étant donné : la fonction `depot` de `tests/conftest.py` (les personnes et les demandes de la situation de départ de US-01 : Chahrazed en 3e année sans demande, Mme Ben Salah avec 1 stagiaire, Mme Gharbi complète, M. Trabelsi avec 4 stagiaires de 2e année, Sarra bloquée jusqu'au 20 juillet…), que chaque test reçoit à travers `service` ou `client`, avec la date du jour fixée par `horloge` (le 1er juin 2027, ou la date de dépôt de l'exemple). 
  Quand : `service.deposer_demande(...)`, appelé par `decision()`, dans `test_regle` ; `client.post("/demandes", ...)` dans `test_contrat`. 
  Alors : l'`assert` de chaque test : `test_regle` attend que le message cite RM-01 (et seulement RM-01) ; `test_contrat` attend le code 400.
- **b)** `test_regle` vérifie la décision du Service, sans HTTP : la demande est refusée, et pour la bonne règle. `test_contrat` vérifie ce que reçoit l'étudiant : le code de la story. Une règle peut être juste avec un mauvais code : si RM-04 (encadrante complète) est levée avec `RegleNonRespectee`, l'étudiant reçoit 400 au lieu de 409, et seul `test_contrat` échoue.

## Q2. Les autres exemples

- **a)** Chaque exemple de la story (23 lignes : 18 exemples et 5 combinaisons de règles) devient une ligne du tableau `EXEMPLES` de `tests/test_us01_exemples.py`, et donc deux tests : un pour le Service, un pour l'API.
- **b)** Le tableau `EXEMPLES` :

```python
EXEMPLES = [
    # n°  étudiant    encadrant    début    fin      dépôt    décision          code HTTP
    (1,  "Chahrazed", "Ben Salah", "01/07", "28/07", "01/06", "acceptée",        201),
    (2,  "Chahrazed", "Ben Salah", "01/07", "27/07", "01/06", "RM-02",           400),
    (3,  "Chahrazed", "Ben Salah", "01/07", "25/08", "01/06", "acceptée",        201),
    (4,  "Chahrazed", "Ben Salah", "01/07", "26/08", "01/06", "RM-02",           400),
    (5,  "Chahrazed", "Ben Salah", "30/06", "30/07", "01/06", "RM-01",           400),
    (6,  "Chahrazed", "Ben Salah", "19/08", "15/09", "01/06", "acceptée",        201),
    (7,  "Chahrazed", "Ben Salah", "20/08", "16/09", "01/06", "RM-01",           400),
    (8,  "Chahrazed", "Ben Salah", "01/07", "28/07", "16/06", "acceptée",        201),
    (9,  "Chahrazed", "Ben Salah", "01/07", "28/07", "17/06", "RM-06",           400),
    (10, "Mazen",     "Ben Salah", "01/07", "28/07", "01/06", "RM-08",           400),
    (11, "Chahrazed", "Jaziri",    "01/07", "28/07", "01/06", "RM-09",           400),
    (12, "Youssef",   "Ben Salah", "01/07", "28/07", "01/06", "RM-03",           409),
    (13, "Salma",     "Ben Salah", "01/07", "28/07", "01/06", "acceptée",        201),  # RM-11
    (14, "Chahrazed", "Gharbi",    "01/07", "28/07", "01/06", "RM-04",           409),
    (15, "Yassine",   "Trabelsi",  "01/07", "28/07", "01/06", "RM-05",           409),
    (16, "Chahrazed", "Trabelsi",  "01/07", "28/07", "01/06", "acceptée",        201),
    (17, "Sarra",     "Ben Salah", "05/08", "01/09", "20/07", "RM-07",           409),
    (18, "Sarra",     "Ben Salah", "05/08", "01/09", "21/07", "acceptée",        201),
    (19, "Chahrazed", "Ben Salah", "19/08", "15/09", "04/08", "acceptée",        201),
    (20, "Salma",     "Trabelsi",  "01/07", "25/08", "01/06", "acceptée",        201),
    (21, "Sarra",     "Trabelsi",  "05/08", "01/09", "21/07", "RM-05",           409),
    (22, "Yassine",   "Trabelsi",  "01/07", "27/07", "01/06", "RM-02, RM-05",    400),
    (23, "Chahrazed", "Gharbi",    "01/07", "28/07", "17/06", "RM-04, RM-06",    400),
]
```

Pour les exemples 22 et 23, le test vérifie que le message cite **exactement** les deux règles (décision de conception : on cite toutes les règles non respectées). Les exemples 21 et 17 vérifient au contraire qu'une règle respectée n'est **pas** citée.

- **c)** Les exemples qui échouent : `pytest` affiche **24 failed, 22 passed** (chaque exemple qui échoue fait échouer ses deux tests).

| Exemple | Le test attend | Le code donne | Pourquoi : règle pas encore codée, ou erreur dans le code existant ? |
|---------|----------------|---------------|-----------------------------------------------------------------------|
| 2  | refusée, RM-02, 400 | acceptée, 201 | RM-02 n'est pas encore codée (27 jours) |
| 4  | refusée, RM-02, 400 | acceptée, 201 | RM-02 n'est pas encore codée (57 jours) |
| 9  | refusée, RM-06, 400 | acceptée, 201 | RM-06 n'est pas encore codée (déposée le 17/06) |
| 10 | refusée, RM-08, 400 | acceptée, 201 | RM-08 n'est pas encore codée (1re année) |
| 11 | refusée, RM-09, 400 | acceptée, 201 | RM-09 n'est pas encore codée (encadrant du département Gestion) |
| 12 | refusée, RM-03, 409 | acceptée, 201 | RM-03 n'est pas encore codée (demande déjà en cours) |
| 14 | refusée, RM-04, 409 | acceptée, 201 | RM-04 n'est pas encore codée (6 stagiaires) |
| 15 | refusée, RM-05, 409 | acceptée, 201 | RM-05 n'est pas encore codée (déjà 4 étudiants de 2e année) |
| 17 | refusée, RM-07, 409 | acceptée, 201 | RM-07 n'est pas encore codée (bloquée jusqu'au 20/07) |
| 21 | refusée, RM-05, 409 | acceptée, 201 | RM-05 n'est pas encore codée (RM-07 est respectée) |
| 22 | refusée, RM-02 et RM-05, 400 | acceptée, 201 | RM-02 et RM-05 ne sont pas encore codées |
| 23 | refusée, RM-04 et RM-06, 400 | acceptée, 201 | RM-04 et RM-06 ne sont pas encore codées |

Les 12 échecs sont des règles pas encore codées : le code existant (RM-01 et l'enregistrement de la demande) est juste, les exemples 5, 6 et 7 le montrent. Il n'y a pas d'« erreur dans le code existant » à corriger pour l'instant.

Les 11 exemples qui passent déjà comptent quand même : ils passent parce que le code accepte tout ce que RM-01 ne refuse pas, mais ils protègent les **limites** qu'on codera en partie 2. L'exemple 6 (fin le 15/09, inclus) attrapera un `>=` à la place d'un `>` dans RM-01 ; les exemples 1 et 3 (28 et 56 jours) attraperont une erreur sur les bornes de RM-02 ; les exemples 8 et 18 (dernier jour de dépôt) et 19 (trois limites en même temps) font de même pour RM-06 ; les exemples 13 et 20 (la demande refusée ne compte plus) vérifieront RM-11, et l'exemple 16 (la 3e année prend les places restantes) la règle RM-05.
