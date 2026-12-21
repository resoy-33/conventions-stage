"""US-01 — Ce que les 23 exemples ne voient pas : les limites et les personnes inconnues."""
import datetime

import pytest

from app.modeles import DemandeDepot, Enseignant, Etudiant
from app.service import Conflit, RegleNonRespectee
from conftest import EN_ATTENTE_ENCADRANT, demande


def dossier(etudiant, encadrant="Mme Ben Salah", entreprise="Vermeg", debut=(1, 7), fin=(28, 7)):
    return DemandeDepot(etudiant=etudiant, encadrant=encadrant, entreprise=entreprise,
                        debut=datetime.date(2027, debut[1], debut[0]), fin=datetime.date(2027, fin[1], fin[0]))


def test_rm04_la_sixieme_place_est_acceptee_la_septieme_refusee(service, depot):
    """Aucun exemple ne s'arrête à 5 stagiaires : on vérifie la limite elle-même (>= 6, pas >= 5)."""
    depot.ajouter_enseignant(Enseignant(nom="M. Hamdi", departement="Informatique"))
    for i in range(1, 6):
        nom = f"Stagiaire Hamdi {i}"
        depot.ajouter_etudiant(Etudiant(nom=nom, annee=3, departement="Informatique"))
        depot.enregistrer(demande(nom, "M. Hamdi", EN_ATTENTE_ENCADRANT))
    service.deposer_demande(dossier("Chahrazed Ouselati", "M. Hamdi"))      # le 6e stagiaire : accepté
    with pytest.raises(Conflit) as refus:
        service.deposer_demande(dossier("Yassine Askri", "M. Hamdi"))       # le 7e : refusé
    assert refus.value.regles == ["RM-04"]


def test_rm05_la_deuxieme_annee_a_droit_a_quatre_places(service, depot):
    """Un encadrant avec 3 étudiants de 2e année accepte un 4e, puis refuse un 5e."""
    depot.ajouter_enseignant(Enseignant(nom="M. Hamdi", departement="Informatique"))
    for i in range(1, 4):
        nom = f"Deuxième année {i}"
        depot.ajouter_etudiant(Etudiant(nom=nom, annee=2, departement="Informatique"))
        depot.enregistrer(demande(nom, "M. Hamdi", EN_ATTENTE_ENCADRANT))
    service.deposer_demande(dossier("Yassine Askri", "M. Hamdi"))           # le 4e de 2e année : accepté
    depot.ajouter_etudiant(Etudiant(nom="Deuxième année 4", annee=2, departement="Informatique"))
    with pytest.raises(Conflit) as refus:
        service.deposer_demande(dossier("Deuxième année 4", "M. Hamdi"))    # le 5e : refusé
    assert refus.value.regles == ["RM-05"]


def test_la_fin_avant_le_debut_est_refusee(service):
    with pytest.raises(RegleNonRespectee):
        service.deposer_demande(dossier("Chahrazed Ouselati", debut=(28, 7), fin=(1, 7)))


@pytest.mark.parametrize("inconnu", [
    dossier("Personne Inconnue"),
    dossier("Chahrazed Ouselati", encadrant="M. Inconnu"),
    dossier("Chahrazed Ouselati", entreprise="Entreprise inconnue"),
], ids=["étudiant inconnu", "enseignant inconnu", "entreprise inconnue"])
def test_une_personne_ou_une_entreprise_inconnue_est_refusee(service, inconnu):
    with pytest.raises(RegleNonRespectee):
        service.deposer_demande(inconnu)
