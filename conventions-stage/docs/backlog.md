# Product Backlog

| ID | Titre | Rôle | Exigences | Priorité | Prêt ? |
|-------|------------------------------------------------|----------------------|------------------------------|----------|--------|
| US-01 | Déposer une demande de convention | Étudiant | REQ-F-01, REQ-F-09, RM-01 à RM-09 | Must | Oui |
| US-04 | Voir les demandes où je suis choisi | Enseignant encadrant | REQ-F-02, RM-14 | Must | Oui |
| US-05 | Valider une demande (encadrant) | Enseignant encadrant | REQ-F-02, RM-10 | Must | Oui |
| US-07 | Valider une demande (service des stages) | Chargée des stages | REQ-F-03, RM-10 | Must | Oui |
| US-09 | Annuler une convention | Chargée des stages | REQ-F-04, RM-07 | Must | Oui |
| US-10 | Ajouter une entreprise d'accueil | Chargée des stages | REQ-F-05a | Must | Non |
| US-02 | Voir les encadrants disponibles | Étudiant | REQ-F-01, RM-04, RM-05 | Should | Non |
| US-03 | Suivre ma demande | Étudiant | REQ-F-02, REQ-F-03 (à valider) | Should | Non |
| US-06 | Refuser une demande (encadrant) | Enseignant encadrant | REQ-F-02, RM-10 | Should | Non |
| US-08 | Refuser une demande (service des stages) | Chargée des stages | REQ-F-03, RM-10 | Should | Non |
| US-12 | Déposer une demande hors délai pour un étudiant | Chargée des stages | REQ-F-07, RM-13 | Should | Non |
| US-13 | Lever un blocage pour désistement | Chargée des stages | REQ-F-08, RM-07 | Should | Non |
| US-14 | Suivre l'avancement | Directeur des stages | REQ-F-06, RM-15 | Should | Non |
| US-11 | Corriger les coordonnées d'une entreprise | Chargée des stages | REQ-F-05b | Could | Non |
| US-15 | Signature électronique de la convention | — | R6 | Won't | Non |

Toutes les exigences fonctionnelles (REQ-F-01 à REQ-F-09) sont couvertes par au moins une story. REQ-NF-01 et REQ-NF-02 ne deviennent pas des stories : elles s'appliquent à toutes.

## Priorités (Q7)

| Priorité | Stories | Justification |
|----------|---------|---------------|
| Must (6 sur 15) | US-01, US-04, US-05, US-07, US-09, US-10 | R7 : l'essentiel est un dépôt conforme au règlement et aux places des encadrants (US-01), validé par l'encadrant puis le service (US-04, US-05, US-07, R1), et des désistements sanctionnés (US-09). Les entreprises ne sont pas importées (R7 ne cite que les étudiants et les enseignants) : sans US-10, aucun étudiant ne peut choisir d'entreprise. |
| Should | US-02, US-03, US-06, US-08, US-12, US-13, US-14 | Utiles dès le début, mais la première version peut démarrer sans elles. Le refus (US-06, US-08) attend : une demande non conforme est déjà refusée au dépôt par US-01. |
| Could | US-11 | Corriger une entreprise : on peut d'abord vivre avec les coordonnées saisies à l'ajout. |
| Won't | US-15 | R6 : pas dans la première version, mais gardée au backlog. |

## Stories prêtes (Q8)

Prêtes : **US-01, US-04, US-05, US-07, US-09** (priorité, au moins 2 critères, aucune question bloquante ; les questions de US-01 et US-09 ont une hypothèse).

Pas prêtes :
- **US-10** a 2 critères, mais une question bloquante : les coordonnées obligatoires d'une entreprise (question 17).
- **US-02, US-03, US-06, US-08, US-11, US-12, US-13, US-14** : aucun critère d'acceptation pour l'instant. US-02 et US-03 doivent aussi être validées par le client.
- **US-15** : Won't, hors de la première version.
