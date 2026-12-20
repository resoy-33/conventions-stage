"""US-01 — Déposer une demande de convention : un test par exemple de la story
(docs/stories/US-01-deposer-une-demande.md, tableaux « Exemples » et « Combinaisons de règles »)."""
import datetime
import re

import pytest

from app.modeles import DemandeDepot
from app.service import Conflit, RegleNonRespectee

ETUDIANTS = {
    "Chahrazed": "Chahrazed Ouselati", "Yassine": "Yassine Askri", "Youssef": "Youssef Amari",
    "Salma": "Salma Ben Hamza", "Sarra": "Sarra Triki", "Mazen": "Mazen Mathlouthi",
}
ENCADRANTS = {
    "Ben Salah": "Mme Ben Salah", "Gharbi": "Mme Gharbi", "Trabelsi": "M. Trabelsi", "Jaziri": "M. Jaziri",
}
ENTREPRISE = "Vermeg"


def jour(texte):
    """« 01/07 » est le 1er juillet 2027."""
    j, m = texte.split("/")
    return datetime.date(2027, int(m), int(j))


EXEMPLES = [
    # n°  étudiant    encadrant    début    fin      dépôt    décision          code HTTP
    (1,  "Chahrazed", "Ben Salah", "01/07", "28/07", "01/06", "acceptée",        201),
    (2,  "Chahrazed", "Ben Salah", "01/07", "27/07", "01/06", "RM-02",           400),
    (3,  "Chahrazed", "Ben Salah", "01/07", "25/08", "01/06", "acceptée",        201),
    (4,  "Chahrazed", "Ben Salah", "01/07", "26/08", "01/06", "RM-02",           400),
    (5,  "Chahrazed", "Ben Salah", "30/06", "30/07", "01/06", "RM-01",           400),
    (6,  "Chahrazed", "Ben Salah", "19/08", "15/09", "01/06", "acceptée",        201),
    (7,  "Chahrazed", "Ben Salah", "20/08", "16/09", "01/06", "RM-01",           400),
    (8,  "Chahrazed", "Ben Salah", "01/07", "28/07", "16/06", "acceptée",        201),
    (9,  "Chahrazed", "Ben Salah", "01/07", "28/07", "17/06", "RM-06",           400),
    (10, "Mazen",     "Ben Salah", "01/07", "28/07", "01/06", "RM-08",           400),
    (11, "Chahrazed", "Jaziri",    "01/07", "28/07", "01/06", "RM-09",           400),
    (12, "Youssef",   "Ben Salah", "01/07", "28/07", "01/06", "RM-03",           409),
    (13, "Salma",     "Ben Salah", "01/07", "28/07", "01/06", "acceptée",        201),  # RM-11
    (14, "Chahrazed", "Gharbi",    "01/07", "28/07", "01/06", "RM-04",           409),
    (15, "Yassine",   "Trabelsi",  "01/07", "28/07", "01/06", "RM-05",           409),
    (16, "Chahrazed", "Trabelsi",  "01/07", "28/07", "01/06", "acceptée",        201),
    (17, "Sarra",     "Ben Salah", "05/08", "01/09", "20/07", "RM-07",           409),
    (18, "Sarra",     "Ben Salah", "05/08", "01/09", "21/07", "acceptée",        201),
    (19, "Chahrazed", "Ben Salah", "19/08", "15/09", "04/08", "acceptée",        201),
    (20, "Salma",     "Trabelsi",  "01/07", "25/08", "01/06", "acceptée",        201),
    (21, "Sarra",     "Trabelsi",  "05/08", "01/09", "21/07", "RM-05",           409),
    (22, "Yassine",   "Trabelsi",  "01/07", "27/07", "01/06", "RM-02, RM-05",    400),
    (23, "Chahrazed", "Gharbi",    "01/07", "28/07", "17/06", "RM-04, RM-06",    400),
]

par_exemple = pytest.mark.parametrize(
    "n, etudiant, encadrant, debut, fin, depose, attendu, code", EXEMPLES,
    ids=[f"exemple {e[0]}" for e in EXEMPLES])


def demande_de(etudiant, encadrant, debut, fin):
    return DemandeDepot(etudiant=ETUDIANTS[etudiant], encadrant=ENCADRANTS[encadrant],
                        entreprise=ENTREPRISE, debut=jour(debut), fin=jour(fin))


def decision(service, etudiant, encadrant, debut, fin):
    """« acceptée », ou le message de refus (qui cite les règles)."""
    try:
        service.deposer_demande(demande_de(etudiant, encadrant, debut, fin))
        return "acceptée"
    except (RegleNonRespectee, Conflit) as refus:
        return str(refus)


@par_exemple
def test_regle(service, horloge, n, etudiant, encadrant, debut, fin, depose, attendu, code):
    """Le Service, sans HTTP : la bonne décision, pour les bonnes règles (ni plus, ni moins)."""
    horloge.date = jour(depose)
    resultat = decision(service, etudiant, encadrant, debut, fin)
    if attendu == "acceptée":
        assert resultat == "acceptée"
    else:
        regles_citees = set(re.findall(r"RM-\d\d", resultat))
        assert regles_citees == set(attendu.split(", ")), f"message reçu : {resultat!r}"


@par_exemple
def test_contrat(client, horloge, n, etudiant, encadrant, debut, fin, depose, attendu, code):
    """L'API : même demande, même code HTTP que dans la story."""
    horloge.date = jour(depose)
    reponse = client.post("/demandes", json={
        "etudiant": ETUDIANTS[etudiant], "encadrant": ENCADRANTS[encadrant], "entreprise": ENTREPRISE,
        "debut": jour(debut).isoformat(), "fin": jour(fin).isoformat()})
    assert reponse.status_code == code
