"""Les données de départ de chaque test. pytest les recrée avant chaque test.
C'est la « situation de départ » de US-01 : été 2027, département Informatique sauf mention,
entreprise d'accueil Vermeg (docs/stories/US-01-deposer-une-demande.md)."""
import datetime

import pytest
from fastapi.testclient import TestClient

from app.depot import Depot
from app.main import creer_app
from app.modeles import Demande, Enseignant, Entreprise, Etudiant
from app.service import ServiceDemandes

EN_ATTENTE_ENCADRANT = "en attente de l'encadrant"
EN_ATTENTE_CHARGEE = "en attente de la chargée des stages"


def date(jour, mois):
    """date(1, 7) est le 1er juillet 2027."""
    return datetime.date(2027, mois, jour)


def demande(etudiant, encadrant, statut, depose=date(20, 5), debut=date(1, 7), fin=date(28, 7), **autres):
    """Une demande déjà dans la base, pour l'été 2027."""
    return Demande(etudiant=etudiant, encadrant=encadrant, entreprise="Vermeg", date_depot=depose,
                   debut=debut, fin=fin, statut=statut, **autres)


class Horloge:
    """La date du jour, que le test peut changer. Au départ : le 1er juin 2027,
    la date de dépôt des exemples (« sauf mention »)."""

    def __init__(self):
        self.date = date(1, 6)

    def __call__(self):
        return self.date


@pytest.fixture
def horloge():
    return Horloge()


@pytest.fixture
def depot():
    """Étant donné : la situation de départ de US-01 (personnes et demandes)."""
    depot = Depot()
    # Étudiants (CT-01 : importés de la scolarité)
    depot.ajouter_etudiant(Etudiant(nom="Chahrazed Ouselati", annee=3, departement="Informatique"))
    depot.ajouter_etudiant(Etudiant(nom="Yassine Askri", annee=2, departement="Informatique"))
    depot.ajouter_etudiant(Etudiant(nom="Youssef Amari", annee=3, departement="Informatique"))
    depot.ajouter_etudiant(Etudiant(nom="Salma Ben Hamza", annee=3, departement="Informatique"))
    depot.ajouter_etudiant(Etudiant(nom="Sarra Triki", annee=2, departement="Informatique",
                                    bloque_jusquau=date(20, 7)))  # désistée le 21 juin : 30 jours de blocage
    depot.ajouter_etudiant(Etudiant(nom="Mazen Mathlouthi", annee=1, departement="Informatique"))
    # Enseignants
    for nom, departement in [("Mme Ben Salah", "Informatique"), ("Mme Gharbi", "Informatique"),
                             ("M. Trabelsi", "Informatique"), ("M. Jaziri", "Gestion")]:
        depot.ajouter_enseignant(Enseignant(nom=nom, departement=departement))
    # Entreprise d'accueil (ajoutée par une chargée des stages)
    depot.ajouter_entreprise(Entreprise(nom="Vermeg"))

    # Youssef : une demande en cours chez Mme Ben Salah (son seul stagiaire)
    depot.enregistrer(demande("Youssef Amari", "Mme Ben Salah", EN_ATTENTE_ENCADRANT))
    # Salma : une demande refusée le 20 mai (elle ne compte plus, RM-11)
    depot.enregistrer(demande("Salma Ben Hamza", "Mme Ben Salah", "refusée", depose=date(10, 5),
                              motif_refus="Dossier incomplet"))
    # Sarra : convention annulée par un désistement le 21 juin (elle ne compte plus, RM-11)
    depot.enregistrer(demande("Sarra Triki", "Mme Ben Salah", "annulée", depose=date(5, 5),
                              date_validation=date(10, 5), type_annulation="désistement",
                              date_annulation=date(21, 6)))
    # Mme Gharbi : 6 stagiaires, complet (3 conventions validées, 3 demandes en cours)
    for i in range(1, 7):
        nom = f"Stagiaire Gharbi {i}"
        depot.ajouter_etudiant(Etudiant(nom=nom, annee=3, departement="Informatique"))
        depot.enregistrer(demande(nom, "Mme Gharbi", "validée" if i <= 3 else EN_ATTENTE_ENCADRANT))
    # M. Trabelsi : 4 stagiaires de 2e année (2 conventions validées, 2 demandes en cours)
    for i in range(1, 5):
        nom = f"Stagiaire Trabelsi {i}"
        depot.ajouter_etudiant(Etudiant(nom=nom, annee=2, departement="Informatique"))
        depot.enregistrer(demande(nom, "M. Trabelsi", "validée" if i <= 2 else EN_ATTENTE_CHARGEE))
    return depot


@pytest.fixture
def service(depot, horloge):
    """Le Service seul, sans HTTP."""
    return ServiceDemandes(depot, horloge)


@pytest.fixture
def client(depot, horloge):
    """Un client qui envoie de vraies requêtes HTTP à l'API."""
    return TestClient(creer_app(depot, horloge))
