# US-04 — Voir les demandes où je suis choisi

En tant qu'enseignant encadrant, je veux voir les demandes de l'été où je suis choisi comme encadrant
afin de les traiter avant le début des stages.

**Exigences liées :** REQ-F-02, RM-14

## Exemples

Situation : été 2027. Mme Ben Salah est choisie dans la demande de Youssef (en attente de l'encadrant) et dans celle de Salma (refusée). M. Trabelsi est choisi dans 4 demandes.

| # | Demande de consultation | Résultat | Règle |
|----|------------------------|----------|-------|
| 1 | Mme Ben Salah, été 2027, toutes les demandes | Youssef (en attente de l'encadrant), Salma (refusée) | RM-14 |
| 2 | Mme Ben Salah, été 2027, statut « en attente de l'encadrant » | Youssef seulement | RM-14 |
| 3 | Mme Ben Salah, été 2027 | Aucune des 4 demandes de M. Trabelsi | RM-14 |
| 4 | Mme Ben Salah, statut « brouillon » | Refusée : statut inconnu | — |
| 5 | Enseignant inconnu | Refusée : enseignant introuvable | — |

## Critères d'acceptation

- [ ] Étant donné que Mme Ben Salah est choisie dans les demandes de Youssef et de Salma, quand elle consulte ses demandes de l'été 2027, alors elle voit ces 2 demandes avec leur état, et aucune demande de M. Trabelsi.
- [ ] Étant donné que la demande de Youssef est en attente et celle de Salma refusée, quand Mme Ben Salah filtre sur « en attente de l'encadrant », alors elle ne voit que la demande de Youssef.
- [ ] Étant donné que le statut « brouillon » n'existe pas, quand Mme Ben Salah filtre sur ce statut, alors la consultation est refusée et un message liste les statuts possibles.

## Questions ouvertes

- Aucune pour l'instant.
