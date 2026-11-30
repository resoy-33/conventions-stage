# Exigences — version 2

Sources : la demande initiale (TP1) et les réponses du client R1 à R14 ([`responses.md`](responses.md)).
Tout ce qui n'apparaît ni dans la demande ni dans R1 à R14 reste une hypothèse ou une question ouverte.

Vocabulaire :
- **Demande** : demande de convention déposée par un étudiant. Validée par l'encadrant puis par une chargée des stages, elle devient une **convention** (R1).
- **Été** : la période du 1er juillet au 15 septembre d'une année (R3).
- Le **service des stages** est représenté par les **chargées des stages** (R1).

## Exigences fonctionnelles

- **REQ-F-01** — Le système doit permettre à un étudiant de déposer une demande de convention, avec l'entreprise d'accueil, les dates du stage et l'encadrant qu'il choisit parmi les enseignants de son département. *(modifiée — R1)*
- **REQ-F-02** — Le système doit permettre à l'enseignant encadrant de valider une demande où il est choisi, ou de la refuser avec un motif. *(modifiée — R1, R10)*
- **REQ-F-03** — Le système doit permettre à une chargée des stages de valider une demande déjà validée par l'encadrant, ou de la refuser avec un motif. Validée par les deux, la demande devient une convention. *(modifiée — R1)*
- **REQ-F-04** — Le système doit permettre à une chargée des stages d'annuler une convention validée, en indiquant s'il s'agit d'un désistement de l'étudiant ou d'une annulation par l'entreprise. *(modifiée — R2, R5 ; remplace « gérer les conventions »)*
- **REQ-F-05a** — Le système doit permettre à une chargée des stages d'ajouter une entreprise d'accueil. *(modifiée — R5 ; remplace « gérer les entreprises »)*
- **REQ-F-05b** — Le système doit permettre à une chargée des stages de corriger les coordonnées d'une entreprise d'accueil. *(modifiée — R5)*
- **REQ-F-06** — Le système doit permettre au directeur des stages de voir, par département et pour l'été en cours : le nombre de demandes déposées, de conventions validées et de désistements, et le délai moyen de traitement. *(modifiée — R11)*
- **REQ-F-07** — Le système doit permettre à une chargée des stages de déposer une demande pour un étudiant après la date limite de dépôt. *(nouvelle — R10)*
- **REQ-F-08** — Le système doit permettre à une chargée des stages de lever, sur justificatif, le blocage d'un étudiant pour désistement. *(nouvelle — R10)*
- **REQ-F-09** — Le système doit refuser une demande qui ne respecte pas l'une des règles métier RM-01 à RM-09. *(nouvelle — R3, R4, R7, R8, R9, R12, R13 ; précise « les conventions doivent respecter le règlement »)*

## Règles métier

- **RM-01** — Le stage se déroule entre le 1er juillet et le 15 septembre inclus. *(nouvelle — R3)*
- **RM-02** — Le stage dure de 28 à 56 jours, comptés en jours calendaires, premier et dernier jour inclus (de 4 à 8 semaines). *(nouvelle — R3)*
- **RM-03** — Un étudiant a au plus une demande en cours ou une convention validée par été. *(nouvelle — R4)*
- **RM-04** — Un encadrant suit au plus 6 stagiaires par été, demandes en cours et conventions validées comprises. *(nouvelle — R4 ; remplace REQ-F-07 du TP1 « répartition équilibrée »)*
- **RM-05** — Sur les 6 places d'un encadrant, les étudiants de 2e année n'en prennent jamais plus de 4 ; ceux de 3e année peuvent les prendre toutes. *(nouvelle — R8)*
- **RM-06** — Une demande est déposée au moins 15 jours avant le début du stage : pour un stage qui commence le 1er juillet, le dernier jour de dépôt est le 16 juin. *(nouvelle — R12)*
- **RM-07** — Un étudiant qui se désiste d'une convention validée moins de 15 jours avant le début du stage, ou qui abandonne après le début du stage, ne peut plus déposer de demande pendant 30 jours à partir du désistement. Une annulation par l'entreprise n'est jamais un désistement. *(nouvelle — R9 ; remplace REQ-F-08 du TP1 « limiter les désistements »)*
- **RM-08** — Seuls les étudiants de 2e et de 3e année déposent une demande de stage d'été. *(nouvelle — R13)*
- **RM-09** — L'encadrant choisi est un enseignant du département de l'étudiant. *(nouvelle — R1)*
- **RM-10** — Une demande est validée en série : d'abord par l'encadrant, puis par une chargée des stages. Tout refus porte un motif. *(nouvelle — R1)*
- **RM-11** — Une demande refusée ou une convention annulée ne compte plus pour RM-03, RM-04 et RM-05. *(nouvelle — R4)*
- **RM-12** — Une demande refusée est close : l'étudiant en dépose une nouvelle. Une convention validée ne change plus ; seule son annulation est possible. Rien n'est supprimé. *(nouvelle — R2, R5)*
- **RM-13** — Une chargée des stages peut déposer une demande pour un étudiant après la date limite, jusqu'à 7 jours avant le début du stage (le 24 juin pour le 1er juillet). Toutes les autres règles s'appliquent aussi à elle. *(nouvelle — R10)*
- **RM-14** — L'encadrant ne traite que les demandes où il est choisi. *(nouvelle — R10)*
- **RM-15** — Le délai moyen de traitement se calcule en jours, entre le dépôt et la validation par la chargée des stages, sur les conventions validées. Une convention validée puis annulée compte parmi les conventions validées et dans le délai moyen. *(nouvelle — R11)*
- **RM-16** — Seul le directeur des stages voit les indicateurs d'avancement. *(nouvelle — R11)*

## Exigences non fonctionnelles

- **REQ-NF-01** — Le système doit être simple à utiliser pour les étudiants. *(inchangée — à rendre mesurable, voir Questions ouvertes)*
- **REQ-NF-02** — Le processus doit être rapide. *(inchangée — à rendre mesurable, voir Questions ouvertes)*

## Contraintes

- **CT-01** — Les étudiants (avec leur année et leur département) et les enseignants sont importés depuis la scolarité ; la plateforme ne les saisit pas. *(nouvelle — R7)*

## Hors périmètre v1

- Signature électronique de la convention par l'entreprise — R6 (gardée au backlog en Won't, US-15)
- Modification d'une demande ou d'une convention — R2
- Suppression d'une demande, d'une convention ou d'une entreprise — R5
- Stages de fin d'études (autre procédure, hors plateforme) — R13
- Demandes des étudiants de 1re année — R13
- Saisie des étudiants et des enseignants dans la plateforme (import depuis la scolarité) — R7
- Accès aux indicateurs d'avancement pour d'autres rôles que le directeur des stages — R11

## Questions ouvertes

- **Attestation de fin de stage** — R14 : le dépôt en ligne n'est pas encore décidé.
- **Notifications** (TP1, Q10) : le client n'a pas répondu. Faut-il prévenir l'encadrant, la chargée ou l'étudiant, et par quel canal ?
- **Délai de réponse** (question 6) : quel délai pour l'encadrant et la chargée des stages ? Que se passe-t-il si une demande reste sans réponse (elle occupe une place de l'encadrant, RM-04) ?
- **Entreprise absente de la liste** : l'étudiant choisit-il seulement parmi les entreprises ajoutées par les chargées (R5) ? *Hypothèse : oui ; l'étudiant demande à une chargée d'ajouter l'entreprise.*
- **Informations d'une entreprise** (question 17) : quelles coordonnées sont obligatoires (adresse, téléphone, e-mail, représentant, matricule fiscal) ?
- **Retrait d'une demande en cours** : l'étudiant peut-il retirer sa demande avant qu'elle soit traitée, par exemple pour choisir un autre encadrant ? R2 ne parle que de modification.
- **Désistement exactement 15 jours avant le début** : RM-07 dit « moins de 15 jours ». *Hypothèse : à 15 jours, pas de blocage.*
- **Authentification** (question 18) : non tranchée. *Hypothèse : comptes importés depuis la scolarité (CT-01).*
- **Simplicité et rapidité** (questions 20 à 24) : indicateurs et valeurs cibles à fixer avec le client (REQ-NF-01, REQ-NF-02).
- **Exports des indicateurs** (question 19) : non tranché.
