# conventions-stage — Sujet 14 : Conventions de stage d'été

Projet d'équipe de Génie Logiciel — LIBIS 2 · G4.

Membres : Feriel Bouazizi - Yosr Ferjani - Ahmed Doghman - Koussay Moujehd 

Plateforme où les étudiants de 2e et 3e année déposent leurs demandes de convention de stage d'été. Chaque demande est validée par l'enseignant encadrant, puis par une chargée des stages ; elle devient alors une convention. Les chargées gèrent les conventions et les entreprises d'accueil, et le directeur des stages suit l'avancement.

## Structure du dépôt

```
├── README.md
├── app/                     ← TP4 : le code, en couches (ADR-001)
│   ├── main.py              ← API : la route POST /demandes
│   ├── service.py           ← Service : les règles métier
│   ├── depot.py             ← Dépôt : lit et enregistre dans la base
│   └── modeles.py           ← les classes du modèle du domaine
├── tests/                   ← TP4 : les tests automatisés (pytest)
├── .github/
│   ├── workflows/tests.yml  ← TP4 : GitHub lance les tests à chaque envoi
│   └── pull_request_template.md ← TP4 : le modèle de pull request (Definition of Done)
├── docs/                    ← documentation du projet
│   ├── responses.md         ← réponses du client (R1 à R14)
│   ├── exigences.md         ← exigences v2, règles métier, hors périmètre, questions ouvertes
│   ├── backlog.md           ← Product Backlog : priorités et stories prêtes
│   ├── stories/             ← une User Story par fichier (US-01 à US-15)
│   ├── modeles/             ← TP3 : cas d'utilisation, modèle du domaine, 3 diagrammes de séquence
│   ├── adr/                 ← TP4 : décisions d'architecture (ADR-001)
│   └── api/
│       └── openapi.yaml     ← TP3 : contrat d'API (US-01, US-04, US-05)
└── tp/                      ← réponses aux questions des TP
    ├── TP1-reponses.md
    ├── TP1-questions-client.md
    ├── TP3-reponses.md
    └── TP4-reponses.md
```

## Où trouver chaque travail

| TP | Travail | Fichiers |
|----|---------|----------|
| TP1 | Problème, parties prenantes, objectifs, premières exigences | [`tp/TP1-reponses.md`](tp/TP1-reponses.md) |
| TP1 | Questions au client | [`tp/TP1-questions-client.md`](tp/TP1-questions-client.md) |
| TP2 | Exigences v2 à partir des réponses du client | [`docs/exigences.md`](docs/exigences.md) |
| TP2 | User Stories — 15 stories, tous les rôles | [`docs/stories/`](docs/stories/) |
| TP2 | Story principale : 23 exemples (dont 5 combinaisons de règles) et 9 critères d'acceptation | [`docs/stories/US-01-deposer-une-demande.md`](docs/stories/US-01-deposer-une-demande.md) |
| TP2 | Priorités (MoSCoW) et stories prêtes | [`docs/backlog.md`](docs/backlog.md) |
| TP3 | Diagramme de cas d'utilisation (4 acteurs, 14 cas) | [`docs/modeles/cas-utilisation.drawio.png`](docs/modeles/cas-utilisation.drawio.png) |
| TP3 | Modèle du domaine (Étudiant, Demande, Enseignant, Entreprise) | [`docs/modeles/domaine.drawio.png`](docs/modeles/domaine.drawio.png) |
| TP3 | Contrat d'API : `POST /demandes`, `GET /demandes`, `POST /demandes/{id}/validation-encadrant` | [`docs/api/openapi.yaml`](docs/api/openapi.yaml) |
| TP3 | Codes HTTP des 23 exemples de la story principale | [`docs/stories/US-01-deposer-une-demande.md`](docs/stories/US-01-deposer-une-demande.md) |
| TP3 | Diagrammes de séquence : US-01, US-04, US-05 | [`docs/modeles/`](docs/modeles/) (`sequence-*.drawio.png`) |
| TP3 | Réponses écrites | [`tp/TP3-reponses.md`](tp/TP3-reponses.md) |
| TP4 | Partie 1 : un test par exemple de US-01 (23 exemples, 46 tests) | [`tests/test_us01_exemples.py`](tests/test_us01_exemples.py), [`tests/conftest.py`](tests/conftest.py) |
| TP4 | Partie 2 : les 9 règles dans le Service, les tests des critères et des limites | [`app/service.py`](app/service.py), [`tests/test_us01_criteres.py`](tests/test_us01_criteres.py), [`tests/test_us01_limites.py`](tests/test_us01_limites.py) |
| TP4 | Réponses écrites (Q1 à Q6) | [`tp/TP4-reponses.md`](tp/TP4-reponses.md) |

## Story principale

**US-01 — Déposer une demande de convention.** Elle porte la règle centrale du sujet : une demande n'est acceptée que si elle respecte à la fois le règlement des stages (période, durée, délai de dépôt, année, département) et les places des encadrants, et si l'étudiant n'est pas bloqué pour désistement.

## Lancer l'application et les tests (TP4)

Depuis la racine du dépôt (le dossier qui contient `app/` et `tests/`) :

```
pip install -r requirements.txt
pytest
uvicorn app.main:app --reload     # puis ouvrir http://localhost:8000/docs
```

## Avancement du TP4

| Étape | État |
|-------|------|
| Partie 1 — un test par exemple de US-01 | Faite : `pytest` affiche 24 failed, 22 passed (12 exemples attendent leur règle) |
| Partie 2 — coder RM-02, RM-06, RM-08, RM-09, RM-03, RM-04, RM-05, RM-07 et RM-11 | Faite : un commit par règle, `pytest` affiche 61 passed (46 exemples + 9 critères + 6 limites) |
| Partie 3 — intégration continue | Faite : workflow [`.github/workflows/tests.yml`](.github/workflows/tests.yml) vérifié sur GitHub Actions (`ubuntu-latest`, Python 3.12), vert depuis la fin de la partie 2 ; Q6 rédigée |
| Partie 4 — pull request et revue | À faire |
