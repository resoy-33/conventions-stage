# conventions-stage — Sujet 14 : Conventions de stage d'été

Projet d'équipe de Génie Logiciel — LIBIS 2 · G4.

Membres : Feriel Bouazizi - Yosr Ferjani - Ahmed Doghman - Koussay Moujehd 

Plateforme où les étudiants de 2e et 3e année déposent leurs demandes de convention de stage d'été. Chaque demande est validée par l'enseignant encadrant, puis par une chargée des stages ; elle devient alors une convention. Les chargées gèrent les conventions et les entreprises d'accueil, et le directeur des stages suit l'avancement.

## Structure du dépôt

```
├── README.md
├── docs/                    ← documentation du projet
│   ├── responses.md         ← réponses du client (R1 à R14)
│   ├── exigences.md         ← exigences v2, règles métier, hors périmètre, questions ouvertes
│   ├── backlog.md           ← Product Backlog : priorités et stories prêtes
│   └── stories/             ← une User Story par fichier (US-01 à US-15)
└── tp/                      ← réponses aux questions des TP
    ├── TP1-reponses.md
    └── TP1-questions-client.md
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

## Story principale

**US-01 — Déposer une demande de convention.** Elle porte la règle centrale du sujet : une demande n'est acceptée que si elle respecte à la fois le règlement des stages (période, durée, délai de dépôt, année, département) et les places des encadrants, et si l'étudiant n'est pas bloqué pour désistement.
