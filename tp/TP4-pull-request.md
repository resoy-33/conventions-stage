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
