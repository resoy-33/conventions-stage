# TP1 — Sujet 14 : Conventions de stages d'été

## 1. Référentiel de la demande client

- Les étudiants doivent pouvoir déposer leurs demandes de convention sur la plateforme, avec l'entreprise d'accueil et les dates du stage.
- L'enseignant encadrant doit valider chaque demande.
- Le service des stages doit valider chaque demande.
- Les chargées des stages doivent pouvoir gérer les conventions.
- Les chargées des stages doivent pouvoir gérer les entreprises.
- Le directeur des stages veut suivre l'avancement.
- Les conventions doivent respecter le règlement des stages.
- Les enseignants encadrants souhaitent recevoir les demandes longtemps avant le début du stage.
- Les chargées des stages voudraient que les étudiants puissent déposer jusqu'au dernier moment.
- Le processus doit être rapide.
- La plateforme doit être simple pour les étudiants.
- Le système doit garantir une répartition équilibrée des stagiaires entre les encadrants.
- Le système doit limiter les désistements de dernière minute.

## 2. Partie 1 — Problème, parties prenantes, objectifs

### Q1 — Formuler le problème métier

L'institut rencontre des difficultés dans le suivi, la validation et la répartition des conventions de stage d'été, ce qui complique l'encadrement des étudiants et la gestion des relations avec les entreprises.

### Q2 — Identifier les parties prenantes

| Partie prenante | Statut et attente |
|-----------------|-------------------|
| Étudiant | Explicite — Déposer leur demande de convention |
| Enseignant encadrant | Explicite — Valider chaque demande de convention |
| Service des stages | Explicite — Valider chaque demande de convention |
| Chargée des stages | Explicite — Gérer les conventions et les entreprises |
| Directeur des stages | Explicite — Suivre l'avancement des demandes |
| Service informatique | Potentielle — exploitation / maintenance |

### Q3 — Formuler des objectifs SMART

- **OBJ-01** — Réduire le risque de ne pas trouver un encadrant de stage disponible de [valeur actuelle à mesurer] à [valeur cible à valider] dans les [délai à valider] suivant la mise en service.
- **OBJ-02** — Augmenter le nombre de demandes de stage étudiées par le service des stages par semaine de [valeur actuelle à mesurer] à [valeur cible à valider] dans les [délai à valider] suivant la mise en service.

### Q4 — Objectif difficile à mesurer

La rapidité de traitement est difficile à mesurer car « vite » est une notion vague qui ne précise pas les délais attendus. Il faut définir des indicateurs : temps moyen de dépôt d'une demande, délai de validation par les encadrants et le service des stages, temps de traitement global, etc., puis fixer des valeurs cibles avec le client.

## 3. Partie 2 — Ce que l'on sait et ce que l'on ne sait pas

### Q5 — Tableau de classification de référence

| Élément | Catégorie | Justification |
|---------|-----------|---------------|
| Étudiants : déposer leurs demandes de convention | Dans le périmètre | Explicitement demandé. |
| Enseignant : valider chaque demande | Dans le périmètre | Explicitement demandé. |
| Service des stages : valider chaque demande | Dans le périmètre | Explicitement demandé. |
| Chargées des stages : gérer les conventions | Dans le périmètre, à préciser | Le verbe « gérer » est ambigu. |
| Chargées des stages : gérer les entreprises | Dans le périmètre, à préciser | Le verbe « gérer » est ambigu. |
| Directeur des stages : suivre l'avancement | Dans le périmètre, à préciser | Le terme « avancement » est vague. |
| Plateforme simple à utiliser pour l'étudiant | BNF / qualité à préciser | Explicite mais non mesurable en l'état. |
| Le processus doit être rapide | BNF / qualité à préciser | Explicite mais non mesurable en l'état. |
| Limiter les désistements de dernière minute | Règle / exigence initiale | Explicitement demandé. |
| Garantir une répartition équilibrée des stagiaires entre les encadrants | Règle / exigence initiale | Explicitement demandé. |
| Les conventions doivent respecter le règlement des stages | Règle / exigence initiale | Explicitement demandé. |
| Chaque enseignant possède un compte universitaire | Hypothèse | Non indiqué. |
| Chaque étudiant possède un compte universitaire | Hypothèse | Non indiqué. |
| Authentification obligatoire | Point ouvert | Non précisé. |
| Annulation de convention possible | Point ouvert | Non précisé. |
| Suppression d'une entreprise possible | Point ouvert | Non précisé. |
| Nombre maximum d'étudiants pour chaque encadrant | Point ouvert | Non précisé. |

### Q6 — Hors périmètre

Les enseignants encadrants souhaitent recevoir les demandes longtemps avant le début du stage.

> Remarque (Partie 4, Q11) : ce classement masquait un conflit avec le souhait des chargées des stages. Il a été corrigé en question au client.

## 4. Partie 3 — Premières exigences

### Q7 — Exigences possibles et traçabilité

| ID | Exigence | Type | Source | Appréciation |
|----|----------|------|--------|--------------|
| REQ-F-01 | Le système doit permettre à un étudiant de déposer une demande de convention avec l'entreprise d'accueil et les dates du stage. | F | « Les étudiants doivent pouvoir y déposer leur demande de convention, avec l'entreprise d'accueil et les dates du stage. » | Acceptable. |
| REQ-F-02 | Le système doit permettre à l'enseignant encadrant de valider une demande de convention. | F | « L'enseignant encadrant et le service des stages doivent valider chaque demande. » | Acceptable. |
| REQ-F-03 | Le système doit permettre au service des stages de valider une demande de convention. | F | Même phrase. | Acceptable. |
| REQ-F-04 | Le système doit permettre aux chargées des stages de gérer les conventions. | F | « Les chargées des stages doivent pouvoir gérer les conventions et les entreprises. » | Acceptable comme exigence initiale, mais « gérer » est ambigu. |
| REQ-F-05 | Le système doit permettre aux chargées des stages de gérer les entreprises. | F | Même phrase. | Acceptable comme exigence initiale, mais « gérer » est ambigu. |
| REQ-F-06 | Le système doit permettre au directeur des stages de suivre l'avancement des demandes. | F | « …le directeur des stages veut suivre l'avancement. » | Acceptable, mais « avancement » est vague. |
| REQ-NF-01 | Le système doit être simple à utiliser pour les étudiants. | NF | « …la plateforme doit être simple pour les étudiants. » | Besoin initial, non vérifiable en l'état. |

### Q8 — Critique de REQ-F-07 et REQ-F-08

| Exigence proposée | Problème | Version corrigée / point ouvert |
|-------------------|----------|---------------------------------|
| REQ-F-07 — Le système doit garantir une répartition équilibrée des stagiaires entre les encadrants. | « Garantir » est trop fort. « Équilibrée » n'est pas défini (égalité stricte ? nombre maximum par enseignant ?). Le client décrit un problème, pas une solution, et ne dit pas si la répartition doit être automatique. | Ne pas la garder comme exigence. Question au client : qu'entend-on par répartition équilibrée ? Existe-t-il un nombre maximum de stagiaires par encadrant ? Le système doit-il bloquer, alerter ou répartir automatiquement ? |
| REQ-F-08 — Le système doit limiter les désistements de dernière minute. | Le client dit « décourager », pas « limiter ». « Dernière minute » n'est pas défini. Le moyen (pénalité, avertissement…) n'est pas précisé. Le système ne peut pas empêcher un étudiant de renoncer. | Ne pas la garder comme exigence. Question au client : à partir de quand un désistement est-il tardif ? Quelles mesures sont envisagées pour le décourager ? |

### Q9 — « Simple à utiliser » et « rapide »

**Pourquoi ce n'est pas vérifiable ?** Parce que « simple » et « rapide » sont subjectifs, sans indicateur ni valeur cible. De plus, « rapide » ne dit pas ce qui doit aller vite : le dépôt, la validation ou le temps de réponse du système.

## 5. Partie 4 — Analyse des propositions de l'IA

| Proposition IA | Décision | Justification |
|----------------|----------|---------------|
| 1. Préciser la conformité au règlement des stages. | Acceptée | Le respect du règlement est explicite. Demander sa version applicable et les règles à vérifier, sans inventer de contrôles. |
| 2. Authentification par compte universitaire avec SSO. | À valider | L'identification et les accès ne sont pas précisés. Le compte universitaire reste une hypothèse ; SSO ou LDAP ne peuvent pas être imposés. |
| 3. Annulation ou modification d'une demande par l'étudiant. | À valider | Ces opérations sont plausibles mais non demandées. Clarifier les droits et les conditions, en lien avec les désistements. |
| 4. Préciser « gérer les conventions » et « gérer les entreprises ». | Acceptée | Le verbe « gérer » est ambigu. Demander les opérations attendues ; création, modification, suppression ou archivage restent des possibilités à discuter. |
| 5. Notifications par e-mail et rappel 48 h avant une échéance. | Rejetée comme exigence | La fonction, le canal et le délai sont inventés. L'échéance elle-même doit être précisée. Transformer la proposition en question client. |
| 6. Signature électronique des conventions. | Rejetée comme exigence | Aucune signature électronique n'est demandée. Son utilité éventuelle ne suffit pas à justifier son inclusion. |
| 7. Portail pour les entreprises d'accueil. | Rejetée comme exigence | Les entreprises sont bien mentionnées, mais aucun accès direct ne leur est attribué. Le portail ajoute un usage à faire valider. |
| 8. Application mobile native. | Rejetée | C'est un choix technique non demandé. Ne pas déduire une application mobile du seul terme « plateforme ». |
| 9. Maximum de 8 stagiaires par enseignant. | Rejetée comme exigence | Le problème de surcharge est explicite, mais aucun quota n'est fourni. La capacité et les critères de répartition sont à clarifier. |
| 10. Priorité aux étudiants dont le stage est obligatoire. | À valider | Le client signale leur difficulté à trouver un encadrant. Une règle de priorité est un mécanisme possible, non une règle déjà acquise. |
| 11. Pénalités financières pour les désistements tardifs. | Rejetée comme exigence | « Décourager » ne précise aucune mesure. Le caractère financier, le montant et la définition de « tardif » sont absents de la demande. |
| 12. Date limite de dépôt fixée à 15 jours avant le stage. | Rejetée en l'état | Le délai de 15 jours est inventé. Le principe d'une date limite et les exceptions doivent être arbitrés entre dépôt anticipé et dépôt tardif. |
| 13. Rendre mesurables « vite » et « simple pour les étudiants ». | Acceptée | Ces qualités sont demandées mais non vérifiables en l'état. Définir avec le client les indicateurs et les cibles, sans inventer de valeurs. |

### Q10 — Proposition plausible mais inventée

**Exemple retenu :** notifications par e-mail et rappel 48 heures avant une échéance.

Cette proposition paraît convaincante car elle est fréquente dans les outils de suivi de dossiers. Elle pourrait informer les étudiants et rappeler aux intervenants les demandes à traiter. Son utilité apparente peut la faire passer pour un besoin déjà exprimé.

Elle est pourtant dangereuse si elle est acceptée sans validation : le client n'a demandé aucune notification. Elle ajoute un dispositif d'envoi, des destinataires, des déclencheurs, des tests et des coûts. Le délai de 48 heures et l'échéance visée sont également non définis.

Nous la rejetons comme exigence acquise et posons la question : « Souhaitez-vous des notifications ? Si oui, pour quels événements, à quels destinataires, par quel canal et à quel moment ? »

### Q11 — Ambiguïté détectée grâce à l'IA

**Ambiguïté retenue :** le conflit sur les délais de dépôt des demandes.

Les encadrants souhaitent recevoir les demandes « longtemps avant le début du stage », tandis que les chargées des stages souhaitent autoriser le dépôt « jusqu'au dernier moment », car les entreprises répondent tard. Les deux attentes sont explicites, mais aucune règle ne permet de les concilier.

Dans notre partie 2, le souhait des encadrants avait été classé hors périmètre. Cela masquait le conflit : il s'agit d'une attente présente dans la demande, à clarifier avec l'autre partie prenante. La proposition d'une date limite met en évidence la nécessité d'un arbitrage du client.

Question au client : « Quelle date limite de dépôt faut-il retenir pour laisser le temps d'étudier les demandes tout en tenant compte des réponses tardives des entreprises ? Quelles exceptions sont autorisées ? » Aucun délai ne doit être fixé par l'équipe sans réponse.
