# US-10 — Ajouter une entreprise d'accueil

En tant que chargée des stages, je veux ajouter une entreprise d'accueil
afin que les étudiants puissent la choisir dans leur demande.

**Exigences liées :** REQ-F-05a

## Critères d'acceptation

- [ ] Étant donné que Vermeg n'est pas dans la liste des entreprises, quand une chargée l'ajoute avec ses coordonnées, alors Vermeg apparaît dans la liste proposée aux étudiants.
- [ ] Étant donné que Vermeg est déjà dans la liste, quand une chargée essaie de l'ajouter une deuxième fois, alors l'ajout est refusé et un message indique que l'entreprise existe déjà.

## Questions ouvertes

- Quelles coordonnées sont obligatoires (adresse, téléphone, e-mail, représentant, matricule fiscal) ? Question 17, sans réponse. **Bloquante** : on ne sait pas quels champs le formulaire doit exiger.
- Comment reconnaître un doublon : même nom, ou même matricule fiscal ?
