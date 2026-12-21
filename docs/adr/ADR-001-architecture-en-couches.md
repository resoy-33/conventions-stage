# ADR-001 — Architecture en couches

- **Statut :** acceptée
- **Concerne :** toute la plateforme de conventions de stage d'été

## Contexte
La plateforme sert un seul institut : quelques centaines d'étudiants, une seule base de données,
une équipe de 4 personnes. Les règles métier (RM-01 à RM-16) sont le cœur du système :
elles doivent être faciles à trouver et à tester.

## Décision
Un **monolithe en couches**. Une requête traverse toujours les couches dans le même ordre :

API → Service → Dépôt → Base de données

- **API :** reçoit les requêtes HTTP et renvoie les réponses (code, message). Aucune règle métier.
- **Service :** applique les règles métier.
- **Dépôt :** lit et enregistre les données.
- **Base de données :** stocke les étudiants, les enseignants, les entreprises et les demandes.

Chaque couche n'appelle que la couche juste en dessous.

## Alternatives écartées
- **Microservices :** plusieurs applications à déployer et à faire communiquer. Trop lourd pour cette taille,
  sans bénéfice ici.
- **Tout dans l'API, sans couches :** les règles seraient mélangées avec le code HTTP, difficiles à tester
  et impossibles à réutiliser.

## Conséquences
- Les règles métier se testent sans serveur HTTP (TP4).
- Chaque couche a un rôle clair : on sait où chercher une règle ou une requête à la base.
- Un peu plus de fichiers qu'une application sans couches.
- Si la plateforme grandit beaucoup, on pourra découper plus tard.
