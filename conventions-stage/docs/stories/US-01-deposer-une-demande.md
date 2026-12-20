# US-01 — Déposer une demande de convention

En tant qu'étudiant de 2e ou de 3e année, je veux déposer une demande de convention avec l'entreprise d'accueil, les dates du stage et mon encadrant
afin d'obtenir une convention pour mon stage d'été.

**Exigences liées :** REQ-F-01, REQ-F-09, RM-01 à RM-09, RM-11

## Exemples

Situation de départ — été 2027, département Informatique sauf mention. Entreprise d'accueil : Vermeg. Chaque ligne part de cette même situation.

| Personne | Situation |
|----------|-----------|
| Chahrazed Ouselati | 3e année, aucune demande |
| Yassine Askri | 2e année, aucune demande |
| Youssef Amari | 3e année, une demande en cours (encadrant : Mme Ben Salah) |
| Salma Ben Hamza | 3e année, une demande refusée le 20 mai 2027 |
| Sarra Triki | 2e année, s'est désistée le 21 juin 2027 d'une convention qui commençait le 1er juillet : bloquée, nouvelle demande possible à partir du 21 juillet |
| Mazen Mathlouthi | 1re année |
| Mme Ben Salah | encadrante, 1 stagiaire (Youssef) |
| Mme Gharbi | encadrante, 6 stagiaires : complet |
| M. Trabelsi | encadrant, 4 stagiaires de 2e année : il lui reste 2 places, pour la 3e année |
| M. Jaziri | enseignant du département Gestion |

Date de dépôt : 1er juin 2027, sauf mention.

| # | Demande (étudiant, encadrant, dates du stage) | Décision | Règle | Code HTTP |
|----|------------------------------------------------|----------|-------|-----------|
| 1 | Chahrazed, Ben Salah, 01/07 → 28/07 | Acceptée | RM-02 : 28 jours, minimum inclus | 201 |
| 2 | Chahrazed, Ben Salah, 01/07 → 27/07 | Refusée | RM-02 : 27 jours, moins de 28 | 400 |
| 3 | Chahrazed, Ben Salah, 01/07 → 25/08 | Acceptée | RM-02 : 56 jours, maximum inclus | 201 |
| 4 | Chahrazed, Ben Salah, 01/07 → 26/08 | Refusée | RM-02 : 57 jours, plus de 56 | 400 |
| 5 | Chahrazed, Ben Salah, 30/06 → 30/07 | Refusée | RM-01 : commence avant le 1er juillet | 400 |
| 6 | Chahrazed, Ben Salah, 19/08 → 15/09 | Acceptée | RM-01 : finit le 15 septembre, inclus | 201 |
| 7 | Chahrazed, Ben Salah, 20/08 → 16/09 | Refusée | RM-01 : finit après le 15 septembre | 400 |
| 8 | Chahrazed, Ben Salah, 01/07 → 28/07, déposée le 16/06 | Acceptée | RM-06 : dernier jour de dépôt | 201 |
| 9 | Chahrazed, Ben Salah, 01/07 → 28/07, déposée le 17/06 | Refusée | RM-06 : moins de 15 jours avant le début | 400 |
| 10 | Mazen, Ben Salah, 01/07 → 28/07 | Refusée | RM-08 : 1re année | 400 |
| 11 | Chahrazed, Jaziri, 01/07 → 28/07 | Refusée | RM-09 : encadrant d'un autre département | 400 |
| 12 | Youssef, Ben Salah, 01/07 → 28/07 | Refusée | RM-03 : demande déjà en cours | 409 |
| 13 | Salma, Ben Salah, 01/07 → 28/07 | Acceptée | RM-11 : la demande refusée ne compte plus | 201 |
| 14 | Chahrazed, Gharbi, 01/07 → 28/07 | Refusée | RM-04 : encadrante complète (6) | 409 |
| 15 | Yassine, Trabelsi, 01/07 → 28/07 | Refusée | RM-05 : déjà 4 étudiants de 2e année | 409 |
| 16 | Chahrazed, Trabelsi, 01/07 → 28/07 | Acceptée | RM-05 : la 3e année peut prendre les 2 places restantes | 201 |
| 17 | Sarra, Ben Salah, 05/08 → 01/09, déposée le 20/07 | Refusée | RM-07 : bloquée jusqu'au 20 juillet inclus | 409 |
| 18 | Sarra, Ben Salah, 05/08 → 01/09, déposée le 21/07 | Acceptée | RM-07 : fin du blocage (et RM-06 : dernier jour de dépôt) | 201 |

Codes HTTP : **400** si au moins une règle de la demande elle-même n'est pas respectée (RM-01, RM-02, RM-06, RM-08, RM-09), car la même demande sera toujours refusée ; **409** si la demande est correcte mais que l'état actuel l'empêche (RM-03, RM-04, RM-05, RM-07), car elle peut réussir plus tard. Quand les deux sortes de règles sont enfreintes (lignes 22 et 23), le code est 400 et le message cite toutes les règles.

Combinaisons de règles :

| # | Demande (étudiant, encadrant, dates du stage) | Décision | Règles combinées | Code HTTP |
|----|------------------------------------------------|----------|------------------|-----------|
| 19 | Chahrazed, Ben Salah, 19/08 → 15/09, déposée le 04/08 | Acceptée | RM-01 (fin le 15/09), RM-02 (28 jours) et RM-06 (dernier jour de dépôt) : trois limites atteintes en même temps | 201 |
| 20 | Salma, Trabelsi, 01/07 → 25/08 | Acceptée | RM-11 (sa demande refusée ne compte plus), RM-05 (3e année : places restantes) et RM-02 (56 jours) | 201 |
| 21 | Sarra, Trabelsi, 05/08 → 01/09, déposée le 21/07 | Refusée | RM-07 respectée (fin du blocage), mais RM-05 : M. Trabelsi a déjà 4 étudiants de 2e année | 409 |
| 22 | Yassine, Trabelsi, 01/07 → 27/07 | Refusée | RM-02 (27 jours) et RM-05 (2e année) : le message cite les deux règles | 400 |
| 23 | Chahrazed, Gharbi, 01/07 → 28/07, déposée le 17/06 | Refusée | RM-06 (délai dépassé) et RM-04 (encadrante complète) : le message cite les deux règles | 400 |

## Critères d'acceptation

- [ ] Étant donné que Chahrazed (3e année) n'a aucune demande et que Mme Ben Salah a 1 stagiaire, quand Chahrazed dépose le 1er juin une demande chez Vermeg du 01/07 au 28/07 avec Mme Ben Salah, alors la demande est enregistrée « en attente de l'encadrant » et Mme Ben Salah compte 2 stagiaires.
- [ ] Étant donné que Chahrazed n'a aucune demande, quand elle demande un stage du 01/07 au 27/07, alors la demande est refusée et un message indique qu'un stage dure de 28 à 56 jours.
- [ ] Étant donné que Chahrazed n'a aucune demande, quand elle demande un stage du 20/08 au 16/09, alors la demande est refusée et un message indique que le stage doit se dérouler entre le 1er juillet et le 15 septembre.
- [ ] Étant donné que nous sommes le 17 juin, quand Chahrazed demande un stage qui commence le 1er juillet, alors la demande est refusée et un message indique que le dernier jour de dépôt était le 16 juin.
- [ ] Étant donné que Mme Gharbi a déjà 6 stagiaires, quand Chahrazed la choisit comme encadrante, alors la demande est refusée et un message indique que l'encadrante n'a plus de place.
- [ ] Étant donné que M. Trabelsi a 4 stagiaires de 2e année, quand Yassine (2e année) le choisit, alors la demande est refusée et un message indique que les places restantes sont réservées à la 3e année ; quand Chahrazed (3e année) le choisit, alors sa demande est enregistrée.
- [ ] Étant donné que Sarra s'est désistée le 21 juin d'une convention qui commençait le 1er juillet, quand elle dépose une demande le 20 juillet, alors la demande est refusée et un message indique qu'elle pourra déposer à partir du 21 juillet.
- [ ] Étant donné que Youssef a une demande en cours, quand il dépose une deuxième demande pour le même été, alors la demande est refusée et un message indique qu'il a déjà une demande en cours.
- [ ] Étant donné que Yassine (2e année) choisit M. Trabelsi, qui a déjà 4 étudiants de 2e année, quand il demande un stage du 01/07 au 27/07, alors la demande est refusée et le message cite les deux règles non respectées : la durée et les places réservées à la 3e année.

## Questions ouvertes

- Entreprise absente de la liste : l'étudiant ne peut choisir qu'une entreprise déjà ajoutée par une chargée (R5) ? Hypothèse en attendant la réponse du client : oui.
- Désistement exactement 15 jours avant le début (par exemple le 16 juin pour le 1er juillet) : R9 dit « moins de 15 jours ». Hypothèse : pas de blocage. Exemple à ajouter quand le client aura répondu.
- Youssef peut-il retirer sa demande en cours pour en déposer une autre (autre encadrant) ? R2 ne parle que de modification. Hypothèse : non, il attend la réponse de l'encadrant.
- Quand plusieurs règles ne sont pas respectées (lignes 22 et 23), on choisit de toutes les citer dans le message, pour que l'étudiant corrige tout en une fois. À confirmer avec le client.
- Année de l'étudiant (RM-05, RM-08) : on prend l'année importée de la scolarité (CT-01) au moment du dépôt. Hypothèse à confirmer.

- Codes HTTP (TP3) : le choix 400 / 409 décrit ci-dessus est une décision de conception ; il ne change aucune règle du client.

Ces questions ne bloquent pas le développement : on commence avec les hypothèses.
