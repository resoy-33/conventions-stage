# TP3 — Réponses (Sujet 14 : Conventions de stage d'été)

Sources : [`docs/exigences.md`](../docs/exigences.md), [`docs/backlog.md`](../docs/backlog.md), les stories de `docs/stories/` et les réponses du client R1 à R14.
Stories du contrat d'API et des séquences : **US-01** (déposer une demande, POST), **US-04** (voir les demandes où je suis choisi, GET), **US-05** (valider une demande, encadrant, POST).
Pour Q6 et Q8, qui demandent de « lire l'exemple » du TP, nous lisons nos propres exemples : le `GET /demandes` (US-04) et la séquence de US-04.

---

## Q1 — Les acteurs

**a) Qui utilise le système ?**

| Acteur | Story qui le montre |
|--------|---------------------|
| Étudiant | US-01 : « En tant qu'étudiant de 2e ou de 3e année, je veux déposer une demande de convention… » |
| Enseignant encadrant | US-05 : « En tant qu'enseignant encadrant, je veux valider une demande où je suis choisi… » |
| Chargée des stages | US-07 : « En tant que chargée des stages, je veux valider une demande déjà validée par l'encadrant… » |
| Directeur des stages | US-14 : « En tant que directeur des stages, je veux voir, par département… » |

**b) Pourquoi ce ne sont pas des acteurs ?**

- **Entreprise d'accueil** : elle n'utilise pas la plateforme ; la signature électronique par l'entreprise est hors de la première version (R6) et aucune story ne lui donne d'objectif.
- **Scolarité (service informatique)** : elle importe les étudiants et les enseignants en dehors de l'application (R7, CT-01) ; aucune story ne lui donne d'objectif.
- **Base de données** : elle fait partie du système, elle est dans le cadre, pas à l'extérieur.

(Le « service des stages » est représenté par les chargées des stages, R1 : ce n'est pas un acteur de plus.)

## Q2 — Les cas d'utilisation

**a)**

| Étudiant | Enseignant encadrant | Chargée des stages | Directeur des stages |
|----------|----------------------|--------------------|----------------------|
| Déposer une demande de convention | Voir les demandes où je suis choisi | Valider une demande (service des stages) | Suivre l'avancement |
| Voir les encadrants disponibles | Valider une demande (encadrant) | Refuser une demande (service des stages) | |
| Suivre ma demande | Refuser une demande (encadrant) | Annuler une convention | |
| | | Ajouter une entreprise d'accueil | |
| | | Corriger les coordonnées d'une entreprise | |
| | | Déposer une demande hors délai pour un étudiant | |
| | | Lever un blocage pour désistement | |

14 cas d'utilisation. **US-15 « Signature électronique de la convention »** ne devient pas un cas d'utilisation : elle est en Won't, pas dans la première version (R6).

**b)** Avec nos trois propositions équivalentes : « Annuler une convention » — « Saisir les dates dans le formulaire » — « Vérifier la durée du stage ».

- « **Annuler une convention** » est un cas d'utilisation : c'est un objectif de la chargée des stages, qui libère la place de l'encadrant.
- « Saisir les dates dans le formulaire » n'en est pas un : c'est une étape d'écran à l'intérieur de « Déposer une demande ».
- « Vérifier la durée du stage » n'en est pas un : c'est le système qui le fait (RM-02), pas l'étudiant ; on la retrouve dans le diagramme de séquence.

Test : l'acteur peut-il dire « aujourd'hui, j'ai utilisé le système pour… » ? « … annuler une convention » : oui ; les deux autres : non.

## Q4 — Les classes et leurs attributs

**a) D'où viennent les attributs d'Étudiant** (équivalent des quatre attributs de Salle)

| Attribut | Source |
|----------|--------|
| nom | CT-01 / R7 : les étudiants sont importés de la scolarité ; REQ-F-01 : savoir qui dépose |
| annee | RM-05 (R8 : 2e année plafonnée à 4 places), RM-08 (R13 : 2e et 3e année seulement) |
| departement | RM-09 (R1 : l'encadrant est du même département) ; REQ-F-06 (R11 : indicateurs par département) |
| bloqueJusquau | RM-07 (R9 : 30 jours de blocage après un désistement tardif) ; REQ-F-08 (levée du blocage, R10) |

**b) Attributs de Demande, d'Enseignant et d'Entreprise**

| Classe | Attribut | Règle qui le justifie |
|--------|----------|-----------------------|
| Demande | dateDepot | RM-06 (délai de 15 jours), RM-13 (dépôt hors délai), RM-15 (délai de traitement) |
| Demande | debut, fin | RM-01 (période), RM-02 (durée), RM-06 (début du stage) |
| Demande | statut | RM-10 (validation en série), RM-11 (refusée ou annulée ne compte plus), RM-12 (refusée = close) |
| Demande | motifRefus | RM-10 : « tout refus porte un motif » (R1) |
| Demande | dateValidation | RM-15 : délai entre le dépôt et la validation par la chargée ; une convention validée puis annulée reste comptée |
| Demande | typeAnnulation | REQ-F-04 (R2, R5) : désistement ou annulation par l'entreprise ; RM-07 |
| Demande | dateAnnulation | RM-07 : le blocage de 30 jours se compte à partir du désistement ou de l'abandon |
| Enseignant | nom | REQ-F-01 : l'étudiant choisit son encadrant ; RM-14 ; CT-01 |
| Enseignant | departement | RM-09 (R1) |
| Entreprise | nom | REQ-F-01, REQ-F-05a |
| Entreprise | coordonnees | REQ-F-05b (R5 : corriger ses coordonnées). Le contenu exact est une question ouverte. |

La chargée des stages et le directeur sont des acteurs, pas des classes : aucune règle n'oblige à garder qui a validé ou qui consulte.

## Q5 a — Les multiplicités

- Un étudiant fait **0..*** demandes. Une demande est faite par **1** étudiant.
- Un enseignant encadre **0..*** demandes. Une demande est encadrée par **1** enseignant.
- Une entreprise reçoit **0..*** demandes. Une demande concerne **1** entreprise.

**Pourquoi Demande est une classe :** elle relie un étudiant, un encadrant et une entreprise, et porte ses propres informations (dates, statut, motif, annulation). Un étudiant peut avoir plusieurs demandes au fil du temps, car une demande refusée est close et rien n'est supprimé (RM-12) ; un simple attribut d'Étudiant ne pourrait ni en garder plusieurs, ni dire qui les encadre. « Au plus une demande en cours ou validée » (RM-03) est une règle sur ces demandes, pas une multiplicité : c'est pourquoi on écrit 0..* et non 1.

## Q6 — Lire notre exemple de contrat : `GET /demandes` (US-04)

**a)** Les données envoyées sont dans `parameters` : `encadrant`, `ete` et `statut`, avec `in: query` (elles sont dans l'adresse). Les réponses possibles sont dans `responses`, une par code : `"200"` et `"400"`.

**b)** Si le statut est inconnu (par exemple « brouillon ») ou si l'enseignant est introuvable, l'encadrant reçoit le code **400**, avec un objet `Erreur` qui contient un `message` (par exemple la liste des statuts possibles).

**c)** `$ref: "#/components/schemas/Demande"` renvoie au schéma `Demande`, défini une seule fois dans `components/schemas`. On ne le recopie pas : il sert aussi à `POST /demandes` et à `POST /demandes/{id}/validation-encadrant`, et si `Demande` change, on la modifie à un seul endroit.

## Q7 c — 409 ou 400 aujourd'hui, 201 demain ?

**409 aujourd'hui, 201 demain : oui.** Lignes 17 et 18 de US-01 : Sarra, bloquée pour désistement, demande un stage du 05/08 au 01/09. Déposée le 20 juillet, la demande reçoit 409 (RM-07) ; la même demande déposée le 21 juillet reçoit 201, car le blocage est terminé. De même pour la ligne 12 : si l'encadrante refuse la demande en cours de Youssef, il peut déposer à nouveau (RM-11).

**400 aujourd'hui, 201 demain : non.** Ligne 2 (27 jours) ou ligne 9 (déposée le 17 juin pour un début le 1er juillet) : la demande enfreint une règle quelle que soit la situation des encadrants (RM-02, RM-06). Le temps ne fait qu'aggraver la ligne 9. Il faut changer la demande.

Avec 400, l'étudiant doit corriger sa demande ; avec 409, sa demande est bonne, mais la situation actuelle (place, blocage, demande en cours) l'empêche.

## Q8 — Lire notre séquence : « Voir les demandes où je suis choisi » (US-04)

**a)** Les quatre participants sont **Enseignant, API, Service, Dépôt**. L'enseignant ne parle jamais au Dépôt à cause de l'architecture en couches (ADR-001) : il ne s'adresse qu'à l'API, qui passe la demande au Service ; seul le Service lit le Dépôt.

**b)** Flèche pleine : un message, c'est-à-dire une demande (`GET /demandes`, `voirDemandes`, « lire l'enseignant »). Pointillés : une réponse (« enseignant », « demandes », « 200 + liste », « 400 + liste des statuts possibles »).

**c)** Non. Si le statut est inconnu, le cadre `break [statut inconnu]` renvoie 400 puis arrête le scénario ; la flèche « lire l'enseignant » est sous le cadre et n'est jamais atteinte.

## Q9 — Préparer le scénario de US-01

**a)**

| Étape | Qui envoie | Qui reçoit | Message |
|-------|------------|------------|---------|
| 1 | Étudiant | API | POST /demandes (étudiant, encadrant, entreprise, dates) |
| 2 | API | Service | deposerDemande(demande) |
| 3 | Service | Service | vérifier les dates : RM-01, RM-02, RM-06 |
| 4 | Service | Dépôt | lire l'étudiant (année, département, blocage) |
| 5 | Service | Dépôt | lire l'encadrant et ses stagiaires |
| 6 | Service | Service | vérifier l'étudiant et l'encadrant : RM-03, 04, 05, 07, 08, 09 |
| 7 | Service | Dépôt | enregistrer la demande |
| 8 | Service | API | demande créée (réponse) |
| 9 | API | Étudiant | 201 + demande (réponse) |

Points clés : les étapes 3 et 6 sont des vérifications que le Service fait lui-même ; les étapes 4, 5 et 7 vont toujours du Service au Dépôt, jamais de l'API au Dépôt.

**b)** Notre scénario s'arrête avant la fin à **un seul endroit** (un cadre `break` unique, juste après l'étape 6), avec **deux issues** selon la règle enfreinte :

| Arrêt | Après l'étape | Réponse | Lignes de US-01 |
|-------|---------------|---------|-----------------|
| Une règle de la demande n'est pas respectée (RM-01, 02, 06, 08, 09) | 6 | 400 + message | 2, 4, 5, 7, 9, 10, 11, 22, 23 |
| L'état actuel l'empêche (RM-03, 04, 05, 07) | 6 | 409 + message | 12, 14, 15, 17, 21 |

**Pourquoi un seul cadre :** nous avons décidé que le message cite toutes les règles non respectées, pour que l'étudiant corrige tout en une fois (lignes 22 et 23). Le Service fait donc toutes ses vérifications avant de répondre : d'abord celles qui ne demandent aucune lecture (dates), puis celles qui demandent le Dépôt. S'il s'arrêtait à la première règle enfreinte, il ne pourrait pas citer les autres. Si le client préfère s'arrêter à la première règle, on remplacera ce cadre par un cadre par arrêt.

## Q11 — Pourquoi le Service, et pas l'API ?

Les places des encadrants (RM-04, RM-05) et le blocage (RM-07) sont des règles métier, et l'ADR-001 place les règles métier dans le Service. L'API se contente de recevoir la requête et de traduire le résultat en code HTTP (400, 409 ou 201).

Autres raisons valables : le Service a besoin du Dépôt pour compter les stagiaires de l'encadrant, et seul le Service l'appelle ; la règle se teste sans HTTP (TP4) ; elle reste au même endroit si on ajoute un autre point d'entrée.
