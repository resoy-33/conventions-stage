# US-09 — Annuler une convention

En tant que chargée des stages, je veux annuler une convention validée en indiquant s'il s'agit d'un désistement de l'étudiant ou d'une annulation par l'entreprise
afin que la place de l'encadrant soit libérée et que les désistements tardifs soient sanctionnés.

**Exigences liées :** REQ-F-04, RM-07, RM-11, RM-12

## Exemples

Situation : la convention de Chahrazed (Vermeg, encadrante Mme Ben Salah) est validée, pour un stage du 1er au 28 juillet 2027. La convention de Youssef est déjà annulée. La demande de Yassine est encore en attente de l'encadrant.

| # | Annulation (convention, type, date) | Décision | Règle |
|----|-------------------------------------|----------|-------|
| 1 | Chahrazed, désistement, 01/06 | Annulée, pas de blocage | RM-07 : 30 jours avant le début |
| 2 | Chahrazed, désistement, 16/06 | À confirmer : annulée, blocage ? | Question ouverte : 15 jours exactement |
| 3 | Chahrazed, désistement, 17/06 | Annulée, bloquée : nouvelle demande à partir du 17/07 | RM-07 : 14 jours avant le début |
| 4 | Chahrazed, désistement, 21/06 | Annulée, bloquée : nouvelle demande à partir du 21/07 | RM-07 : exemple du client (R9) |
| 5 | Chahrazed, désistement (abandon), 10/07 | Annulée, bloquée : nouvelle demande à partir du 09/08 | RM-07 : abandon après le début |
| 6 | Chahrazed, annulation par l'entreprise, 25/06 | Annulée, pas de blocage | RM-07 : jamais un désistement |
| 7 | Youssef, désistement, 01/06 | Refusée : convention déjà annulée | RM-12 |
| 8 | Yassine, désistement, 01/06 | Refusée : ce n'est pas une convention validée | RM-12 |
| 9 | Chahrazed, type absent, 01/06 | Refusée : le type d'annulation est obligatoire | REQ-F-04 |

## Critères d'acceptation

- [ ] Étant donné que la convention de Chahrazed commence le 1er juillet, quand une chargée l'annule le 21 juin pour désistement, alors la convention est annulée et Chahrazed ne peut plus déposer de demande avant le 21 juillet.
- [ ] Étant donné que la convention de Chahrazed commence le 1er juillet, quand une chargée l'annule le 1er juin pour désistement, alors la convention est annulée et Chahrazed n'est pas bloquée.
- [ ] Étant donné que la convention de Chahrazed commence le 1er juillet, quand une chargée l'annule le 25 juin pour annulation par l'entreprise, alors la convention est annulée et Chahrazed n'est pas bloquée.
- [ ] Étant donné que Chahrazed a commencé son stage le 1er juillet, quand une chargée enregistre son abandon le 10 juillet, alors la convention est annulée et Chahrazed ne peut plus déposer de demande avant le 9 août.
- [ ] Étant donné que Mme Ben Salah a 2 stagiaires dont Chahrazed, quand la convention de Chahrazed est annulée, alors Mme Ben Salah ne compte plus qu'1 stagiaire.

## Questions ouvertes

- Ligne 2 : un désistement exactement 15 jours avant le début est-il « à moins de 15 jours » ? Hypothèse en attendant la réponse du client : non, pas de blocage.
- La date du désistement est la date où la chargée enregistre l'annulation. Hypothèse à confirmer : l'étudiant peut avoir prévenu plus tôt.

Ces questions ne bloquent pas le développement : on commence avec les hypothèses.
