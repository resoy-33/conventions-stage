"""US-01 — Déposer une demande de convention : les tests des critères d'acceptation
(docs/stories/US-01-deposer-une-demande.md).

Le critère 1 est testé ici en entier. Les critères 2 à 9 ont déjà leur exemple dans
test_us01_exemples.py (critère 2 : exemple 2, 3 : 7, 4 : 9, 5 : 14, 6 : 15 et 16, 7 : 17, 8 : 12,
9 : 22) : ici, on vérifie en plus le message que la story promet."""
import pytest

from app.service import EN_COURS
from test_us01_exemples import EXEMPLES, decision, jour


def stagiaires_de(depot, encadrant):
    """Les stagiaires qui comptent pour RM-04 : demandes en cours et conventions validées (RM-11)."""
    return [d for d in depot.lire_demandes_encadrant(encadrant, 2027) if d.statut in EN_COURS]


def test_critere_1_la_demande_est_enregistree(client, depot, horloge):
    # Étant donné : Chahrazed (3e année) n'a aucune demande, Mme Ben Salah a 1 stagiaire (conftest.py)
    assert len(stagiaires_de(depot, "Mme Ben Salah")) == 1
    # Quand : le 1er juin, Chahrazed dépose une demande chez Vermeg du 01/07 au 28/07 avec Mme Ben Salah
    reponse = client.post("/demandes", json={
        "etudiant": "Chahrazed Ouselati", "encadrant": "Mme Ben Salah", "entreprise": "Vermeg",
        "debut": "2027-07-01", "fin": "2027-07-28"})
    # Alors : la demande est enregistrée « en attente de l'encadrant »…
    assert reponse.status_code == 201
    assert reponse.json()["statut"] == "en attente de l'encadrant"
    # … et Mme Ben Salah compte 2 stagiaires
    assert len(stagiaires_de(depot, "Mme Ben Salah")) == 2


MESSAGES = [
    # critère, exemple, ce que le message indique
    (2, 2, ["28 à 56 jours"]),
    (3, 7, ["entre le 1er juillet et le 15 septembre"]),
    (4, 9, ["dernier jour de dépôt était le 16 juin"]),
    (5, 14, ["n'a plus de place"]),
    (6, 15, ["réservées aux étudiants de 3e année"]),
    (7, 17, ["à partir du 21 juillet"]),
    (8, 12, ["déjà une demande en cours"]),
    (9, 22, ["28 à 56 jours", "réservées aux étudiants de 3e année"]),
]


@pytest.mark.parametrize("critere, numero, phrases", MESSAGES, ids=[f"critère {m[0]}" for m in MESSAGES])
def test_le_message_dit_ce_que_la_story_promet(service, horloge, critere, numero, phrases):
    _, etudiant, encadrant, debut, fin, depose, _, _ = EXEMPLES[numero - 1]
    horloge.date = jour(depose)
    message = decision(service, etudiant, encadrant, debut, fin)
    for phrase in phrases:
        assert phrase in message, f"message reçu : {message!r}"
