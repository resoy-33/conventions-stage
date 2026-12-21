# TP4 — Réponses (Sujet 14 : Conventions de stage d'été)

Partie 1 : Yosr Ferjani — Partie 2 : Ahmed Doghman — Partie 3 : Koussay Moujahed — Partie 4 : Feriel Bouazizi — équipe LIBIS 2 · G4

Story du TP : **US-01 — Déposer une demande de convention** ([`docs/stories/US-01-deposer-une-demande.md`](../docs/stories/US-01-deposer-une-demande.md)).
Plan du code : [`docs/modeles/sequence-deposer-demande.drawio.png`](../docs/modeles/sequence-deposer-demande.drawio.png).

> Ce fichier contient les **parties 1 à 4** (Q1 à Q8).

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

---

# Partie 2 — Faire passer les tests

Le plan du code est le diagramme de séquence [`sequence-deposer-demande`](../docs/modeles/sequence-deposer-demande.drawio.png) : d'abord ce qui ne demande aucune lecture (les dates), puis la lecture de l'étudiant, de l'encadrant et de l'entreprise, puis les règles qui en dépendent. Le Service fait **toutes** ses vérifications avant de répondre, pour que le message cite chaque règle non respectée (exemples 22 et 23).

## Q3. Les règles

Un commit par règle, dans cet ordre. `pytest` après chaque commit (46 tests au départ : 24 failed, 22 passed) :

| Commit | Règle | Refus | `pytest` après le commit |
|--------|-------|-------|--------------------------|
| 1 | RM-02 : de 28 à 56 jours | `RegleNonRespectee`, 400 | 19 failed, 27 passed |
| 2 | RM-06 : 15 jours avant le début | `RegleNonRespectee`, 400 | 16 failed, 30 passed |
| 3 | RM-08 : 2e et 3e année seulement | `RegleNonRespectee`, 400 | 14 failed, 32 passed |
| 4 | RM-09 : encadrant du même département | `RegleNonRespectee`, 400 | 12 failed, 34 passed |
| 5 | RM-03 : une demande par été (avec RM-11) | `Conflit`, 409 | 10 failed, 36 passed |
| 6 | RM-04 : 6 stagiaires par encadrant | `Conflit`, 409 | 7 failed, 39 passed |
| 7 | RM-05 : 4 places au plus pour la 2e année | `Conflit`, 409 | 2 failed, 44 passed |
| 8 | RM-07 : blocage après désistement | `Conflit`, 409 | **46 passed** |

Pourquoi 400 ou 409 (la règle de la story : 400 si la demande elle-même est fausse, 409 si l'état actuel l'empêche) :

| Règle | Refus | Pourquoi |
|-------|-------|----------|
| RM-02 | 400 | Cinquante-sept jours restent cinquante-sept jours, quel que soit l'état des encadrants : envoyée à nouveau, la demande sera toujours refusée. |
| RM-06 | 400 | Le temps ne fait qu'aggraver le retard : une demande déposée le 17 juin pour le 1er juillet ne sera jamais acceptée. |
| RM-08, RM-09 | 400 | L'année de l'étudiant (CT-01) et le département de l'encadrant ne changent pas avec le dépôt : l'étudiant doit changer sa demande (autre encadrant). |
| RM-03 | 409 | La demande est correcte ; elle passera si la demande en cours de l'étudiant est refusée (RM-11, exemples 12 et 13). |
| RM-04, RM-05 | 409 | La demande est correcte ; elle passera quand une place se libère chez l'encadrant (une demande refusée ou une convention annulée ne compte plus, RM-11). |
| RM-07 | 409 | La demande est correcte ; le même jour, un lendemain, elle passe (exemples 17 et 18). |

**RM-11** n'a pas de commit propre : elle est codée avec RM-03, dans `_qui_comptent()`, que RM-03, RM-04 et RM-05 utilisent toutes : seules les demandes « en attente de l'encadrant », « en attente de la chargée des stages » et « validée » comptent. Les exemples 13 et 20 la protègent (la demande refusée de Salma ne compte plus), et le Dépôt ne filtre rien (c'est une règle métier, donc le Service).

**Les tests ne voient pas tout.** Les 23 exemples laissent passer des erreurs de bornes. Nous avons vérifié en changeant le code à la main, une borne à la fois : `date_depot >= dernier_jour` (RM-06), `duree <= 28` ou `duree >= 56` (RM-02), `date_depot < bloque_jusquau` (RM-07) et `annee not in (2,)` (RM-08) font échouer au moins 3 tests chacun, donc les exemples les attrapent (exemples 8, 1, 3 et 17/18). Mais `>= 5` à la place de `>= 6` (RM-04) et `>= 3` à la place de `>= 4` (RM-05) passaient les 46 tests, car aucun exemple ne s'arrête à 5 stagiaires ou à 3 étudiants de 2e année. Nous avons ajouté `tests/test_us01_limites.py` : la sixième place est acceptée et la septième refusée (RM-04), le quatrième étudiant de 2e année est accepté et le cinquième refusé (RM-05).

## Q4. Y a-t-il une erreur à corriger dans le code existant ?

Non. Dans le cas des salles, le dépôt de départ contient une fonction fausse (`chevauche()`) qu'il faut repérer et corriger. Dans notre dépôt, les 12 exemples qui échouaient en partie 1 étaient tous des règles pas encore codées (partie 1, Q2 c) : le code existant (RM-01 et l'enregistrement de la demande) était juste, comme le montrent les exemples 5, 6 et 7. Après les 8 commits, aucun exemple ne demande de corriger du code existant.

## Q5. Les critères d'acceptation

Tous les critères de US-01 sont testés et cochés dans la story : le **critère 1** dans `tests/test_us01_criteres.py` (un `POST /demandes`, le code 201, le statut « en attente de l'encadrant », puis Mme Ben Salah qui compte 2 stagiaires) ; les **critères 2 à 9** par les exemples 2, 7, 9, 14, 15 et 16, 17, 12 et 22, auxquels `test_le_message_dit_ce_que_la_story_promet` ajoute le message que la story annonce (« un stage dure de 28 à 56 jours », « le dernier jour de dépôt était le 16 juin », etc.). `pytest` affiche 61 passed : 46 exemples, 9 critères, 6 limites.

---

# Partie 3 — Intégration continue

Le workflow GitHub Actions est défini dans [`.github/workflows/tests.yml`](../.github/workflows/tests.yml) (inchangé depuis la partie 1) et ne nécessite aucun second fichier.

## Q6. L'intégration continue

- **a) Déclenchement et environnement.** Le workflow se lance à chaque envoi (`on: push`), sur n'importe quelle branche. Chaque exécution tourne sur une machine neuve de GitHub (`runs-on: ubuntu-latest`), pas dans le Codespace : les bibliothèques du projet n'y sont pas installées, et la version de Python n'est pas forcément la même. Le workflow récupère donc le commit envoyé (`actions/checkout@v7`), installe Python 3.12 (`actions/setup-python@v7`), installe les versions exactes de `requirements.txt` (`pip install -r requirements.txt`), puis lance `pytest` (qui applique `pythonpath = .` et `testpaths = tests` depuis `pytest.ini`).

- **b) Exécutions observées dans l'onglet Actions (avant l'envoi de cette partie).**

  | # | Branche | Commit | Auteur | Résultat |
  |---|---------|--------|--------|----------|
  | 1 | `tp4-us01` | `db08fe6` — « US-01 : un test par exemple » | `resoy-33` | **Rouge** (21 s) |
  | 2 | `tp4-partie1-yosr` | `84bcc47` — « US-01 : un test par exemple » | `resoy-33` | **Rouge** (18 s) |
  | 3 | `tp4-partie2` | `84bcc47` — « US-01 : un test par exemple » | `dogh05` | **Rouge** (18 s) — étape `Lancer les tests` en échec (`exit code 1`) |
  | 4 | `tp4-partie2-ahmed` | `6d1978d` — « TP4 partie 2 : réponses Q3 à Q5 et avancement » | `dogh05` | **Vert** (23 s) — toutes les étapes passent |

  - Les 3 premiers envois sont rouges : sur `84bcc47`, seule RM-01 est codée et les 12 exemples sans règle échouent (24 failed, 22 passed, voir Q2 c).
  - Les 11 commits de la partie 2 (`71fb8e4` → `6d1978d`) ayant été envoyés en un seul `git push`, GitHub Actions ne s'est déclenché qu'une fois sur `6d1978d` (vert). Localement, Q3 montre la progression commit par commit (19 → 16 → 14 → 12 → 10 → 7 → 2 → 0 tests en échec) : avant `RM-07` (`a525372`), seuls `test_regle[exemple 17]` et `test_contrat[exemple 17]` échouaient encore (Sarra bloquée jusqu'au 20 juillet).
  - L'envoi `TP4 : intégration continue` sur la branche `tp4-partie3-koussay` relancera ensuite le workflow (attendu : vert).

- **c) Intérêt du workflow.** Avec ce workflow, un envoi qui casse un test devient rouge sur le commit et sur la pull request : le relecteur le voit avant même de lire le code. GitHub n'empêche pas la fusion par défaut, mais la règle de l'équipe est de ne jamais fusionner une pull request rouge : l'erreur est corrigée avant d'entrer dans `main`. Sans lui, rien ne signale l'erreur : un changement cassé peut être fusionné et casser `main` pour toute l'équipe, et on ne le découvre que plus tard, chez quelqu'un d'autre, sans savoir quel commit l'a causé.

---

# Partie 4 — Pull request et revue

La pull request part de la branche `tp4-partie4-feriel` (qui contient tout le travail des parties 1 à 3, puis cette partie) et va vers `main`. Sa description reprend le modèle `.github/pull_request_template.md` ; le texte complet est dans [`tp/TP4-pull-request.md`](TP4-pull-request.md).

## Q7. La pull request

- **a) Les critères d'acceptation.** Les 9 critères de US-01 sont cochés dans [`docs/stories/US-01-deposer-une-demande.md`](../docs/stories/US-01-deposer-une-demande.md), et chacun a son test :

  | Critère | Ce qu'il dit | Son test |
  |---------|--------------|----------|
  | 1 | Chahrazed dépose chez Vermeg avec Mme Ben Salah : « en attente de l'encadrant », 2 stagiaires | `test_critere_1_la_demande_est_enregistree` (`tests/test_us01_criteres.py`) : un `POST /demandes`, 201, puis le décompte |
  | 2 | 01/07 → 27/07 : refusée, 28 à 56 jours | exemple 2 (RM-02, 400) |
  | 3 | 20/08 → 16/09 : refusée, entre le 1er juillet et le 15 septembre | exemple 7 (RM-01, 400) |
  | 4 | déposée le 17 juin : refusée, dernier jour le 16 juin | exemple 9 (RM-06, 400) |
  | 5 | Mme Gharbi complète : refusée | exemple 14 (RM-04, 409) |
  | 6 | M. Trabelsi : Yassine refusé, Chahrazed acceptée | exemples 15 (RM-05, 409) et 16 (201) |
  | 7 | Sarra le 20 juillet : refusée, reprise le 21 juillet | exemple 17 (RM-07, 409) |
  | 8 | Youssef, deuxième demande : refusée | exemple 12 (RM-03, 409) |
  | 9 | Yassine, 27 jours chez M. Trabelsi : les deux règles citées | exemple 22 (RM-02 et RM-05, 400) |

  Pour les critères 2 à 9, `test_le_message_dit_ce_que_la_story_promet` vérifie en plus que le message contient la phrase annoncée par la story.

- **b) La description de la pull request :**

```markdown
## Story

Fichier de la story : docs/stories/US-01-deposer-une-demande.md

## Ce qui change

- Un test par exemple de US-01 : 23 exemples (18 exemples et 5 combinaisons), deux tests chacun
- RM-02, RM-06, RM-08, RM-09, RM-03 (avec RM-11), RM-04, RM-05 et RM-07 dans le Service, un commit par règle
- Le test du critère 1 et le message de chaque critère (tests/test_us01_criteres.py)
- Les tests aux limites de RM-04 et RM-05 que les exemples ne voyaient pas (tests/test_us01_limites.py)
- Le workflow GitHub Actions (.github/workflows/tests.yml) et les réponses du TP4 (tp/TP4-reponses.md)

## Definition of Done

- [x] Chaque exemple et chaque critère d'acceptation de la story a son test.
- [x] Tous les tests passent : `pytest` dans le Codespace, et la coche verte sur GitHub.
- [x] Chaque exemple refusé renvoie le code HTTP de la story et un message qui cite la règle.
- [x] Les vérifications suivent l'ordre du diagramme de séquence.
- [x] Les critères d'acceptation testés sont cochés dans le fichier de la story.

La pull request est fusionnée après l'approbation d'une autre personne.
```

`pytest` : **61 passed** (46 exemples, 9 critères, 6 limites).

## Q8. La revue

Un autre membre de l'équipe relit la pull request dans l'onglet *Files changed*, laisse ses commentaires sur des lignes de code, puis donne une revue **Approved**. Après la fusion (*Merge pull request*), l'envoi sur `main` doit être vert dans l'onglet Actions.

Commentaires de revue sur des lignes précises :

1. **Racine du dépôt — `tatus`, `ersDellDocumentsconventions-stage` et le dossier `conventions-stage/`** : « Ces fichiers ont été ajoutés par erreur dans le commit `84bcc47`. `tatus` est l'aide de `less` (un `git status` mal tapé), `ersDellDocumentsconventions-stage` est la sortie d'un `git diff` redirigée vers un fichier, et `conventions-stage/` est une copie de `docs/` et `tp/`. Ils n'ont rien à faire dans `main`. » → corrigé par le commit « Revue : suppression des fichiers ajoutés par erreur ». Les 61 tests passent toujours.
2. **`app/service.py`, lignes 79 à 88** : « L'entreprise est vérifiée avec un `raise` immédiat avant RM-08 et RM-09. Si Mazen (1re année) choisit une entreprise absente, le message ne cite que l'entreprise, pas RM-08 : c'est contraire à la décision de citer toutes les règles. Pas d'exemple dans la story pour ce cas : à ajouter en question ouverte ? »
3. **`app/service.py`, ligne 100** : « Pour RM-05, on relit chaque étudiant dans la boucle : une lecture du Dépôt par stagiaire, alors que le diagramme de séquence n'en montre qu'une. Ça marche avec 6 stagiaires au plus, mais `lire_demandes_encadrant` pourrait renvoyer l'année avec la demande. »
4. **`app/service.py`, lignes 111 à 115** : « Pourquoi 400 quand une règle 400 et une règle 409 sont enfreintes ensemble (exemples 22 et 23) ? C'est une décision de conception (la demande doit de toute façon être corrigée), à confirmer avec le client comme l'indique la story. »

Seul le commentaire 1 demande une modification avant la fusion ; les commentaires 2 à 4 sont des questions ou des pistes, notées pour la suite.

