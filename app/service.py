"""Couche Service : applique les règles métier (ADR-001).

Le Service fait toutes ses vérifications avant de répondre, pour que le message cite
toutes les règles non respectées (décision de conception, voir docs/stories/US-01-deposer-une-demande.md).
Les règles de la demande elle-même donnent 400 ; celles de l'état actuel donnent 409.
Si les deux sortes sont enfreintes, c'est 400 (exemples 22 et 23)."""
import datetime

from app.modeles import Demande

MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre",
        "octobre", "novembre", "décembre"]


def en_francais(date):
    """« 16 juin », « 1er juillet » : une date dans un message pour l'étudiant."""
    jour = "1er" if date.day == 1 else str(date.day)
    return f"{jour} {MOIS[date.month - 1]}"


# Les demandes qui comptent pour RM-03, RM-04 et RM-05 (RM-11) : une demande refusée
# ou une convention annulée ne compte plus.
EN_COURS = ("en attente de l'encadrant", "en attente de la chargée des stages", "validée")


class RegleNonRespectee(Exception):
    """La demande elle-même est fausse : code 400."""

    def __init__(self, message, regles=()):
        super().__init__(message)
        self.regles = list(regles)


class Conflit(Exception):
    """La demande est correcte, mais l'état actuel l'empêche : code 409."""

    def __init__(self, message, regles=()):
        super().__init__(message)
        self.regles = list(regles)


class ServiceDemandes:
    def __init__(self, depot, horloge=datetime.date.today):
        self.depot = depot
        self.horloge = horloge  # la date du jour : les tests la remplacent (RM-06 en dépend)

    def deposer_demande(self, demande):
        """US-01 — plan : docs/modeles/sequence-deposer-demande.drawio.png"""
        date_depot = self.horloge()
        refus_400 = []  # (règle, message) : règles de la demande elle-même
        refus_409 = []  # (règle, message) : règles de l'état actuel

        # 1. Dates : RM-01, RM-02, RM-06 ?
        if demande.fin < demande.debut:
            raise RegleNonRespectee("La date de fin doit être après la date de début.")
        debut_ete = datetime.date(demande.debut.year, 7, 1)
        fin_ete = datetime.date(demande.debut.year, 9, 15)
        if demande.debut < debut_ete or demande.fin > fin_ete:
            refus_400.append(("RM-01", "Le stage doit se dérouler entre le 1er juillet et le 15 septembre (RM-01)."))
        # RM-02 : de 28 à 56 jours, premier et dernier jour inclus.
        duree = (demande.fin - demande.debut).days + 1
        if duree < 28 or duree > 56:
            refus_400.append(("RM-02", "Un stage dure de 28 à 56 jours (RM-02)."))
        # RM-06 : déposée au moins 15 jours avant le début du stage.
        dernier_jour_de_depot = demande.debut - datetime.timedelta(days=15)
        if date_depot > dernier_jour_de_depot:
            refus_400.append(("RM-06", "Une demande se dépose au moins 15 jours avant le début du stage : "
                              f"le dernier jour de dépôt était le {en_francais(dernier_jour_de_depot)} (RM-06)."))

        # 2. Lire l'étudiant (année, département, blocage).
        etudiant = self.depot.lire_etudiant(demande.etudiant)
        if etudiant is None:
            raise RegleNonRespectee(f"L'étudiant {demande.etudiant} n'existe pas.")

        # 3. Lire l'encadrant et l'entreprise, avec les demandes qui les concernent.
        encadrant = self.depot.lire_enseignant(demande.encadrant)
        if encadrant is None:
            raise RegleNonRespectee(f"L'enseignant {demande.encadrant} n'existe pas.")
        if self.depot.lire_entreprise(demande.entreprise) is None:
            raise RegleNonRespectee(f"L'entreprise {demande.entreprise} n'existe pas : "
                                    "une chargée des stages doit d'abord l'ajouter.")
        # RM-08 : seuls les étudiants de 2e et de 3e année déposent une demande.
        if etudiant.annee not in (2, 3):
            refus_400.append(("RM-08", "Seuls les étudiants de 2e et de 3e année déposent une demande "
                              "de stage d'été (RM-08)."))
        # RM-09 : l'encadrant est un enseignant du département de l'étudiant.
        if encadrant.departement != etudiant.departement:
            refus_400.append(("RM-09", "L'encadrant doit être un enseignant de votre département (RM-09)."))
        # RM-03 (avec RM-11) : au plus une demande en cours ou une convention validée par été.
        ete = demande.debut.year
        if self._qui_comptent(self.depot.lire_demandes_etudiant(etudiant.nom, ete)):
            refus_409.append(("RM-03", "Vous avez déjà une demande en cours ou une convention validée "
                              "pour cet été (RM-03)."))
        # RM-04 : au plus 6 stagiaires par encadrant (demandes en cours et conventions validées).
        stagiaires = self._qui_comptent(self.depot.lire_demandes_encadrant(encadrant.nom, ete))
        if len(stagiaires) >= 6:
            refus_409.append(("RM-04", "L'encadrant n'a plus de place : il suit déjà 6 stagiaires (RM-04)."))
        # RM-05 : sur les 6 places, les étudiants de 2e année n'en prennent jamais plus de 4.
        if etudiant.annee == 2:
            en_deuxieme_annee = [d for d in stagiaires if self.depot.lire_etudiant(d.etudiant).annee == 2]
            if len(en_deuxieme_annee) >= 4:
                refus_409.append(("RM-05", "Les places restantes de cet encadrant sont réservées "
                                  "aux étudiants de 3e année (RM-05)."))
        # RM-07 : bloqué après un désistement tardif, jusqu'au dernier jour du blocage (inclus).
        if etudiant.bloque_jusquau is not None and date_depot <= etudiant.bloque_jusquau:
            reprise = etudiant.bloque_jusquau + datetime.timedelta(days=1)
            refus_409.append(("RM-07", "Vous êtes bloqué pour désistement : vous pourrez déposer "
                              f"à partir du {en_francais(reprise)} (RM-07)."))

        # 4. Au moins une règle non respectée ? 400 si l'une vient de la demande, sinon 409.
        if refus_400:
            raise RegleNonRespectee(" ".join(m for _, m in refus_400 + refus_409),
                                    [r for r, _ in refus_400 + refus_409])
        if refus_409:
            raise Conflit(" ".join(m for _, m in refus_409), [r for r, _ in refus_409])

        # 5. Enregistrer la demande, en attente de l'encadrant (RM-10).
        return self.depot.enregistrer(Demande(
            etudiant=demande.etudiant, encadrant=demande.encadrant, entreprise=demande.entreprise,
            date_depot=date_depot, debut=demande.debut, fin=demande.fin,
            statut="en attente de l'encadrant"))

    def _qui_comptent(self, demandes):
        """RM-11 : on garde les demandes en cours et les conventions validées."""
        return [d for d in demandes if d.statut in EN_COURS]
