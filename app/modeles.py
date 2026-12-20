"""Les classes du modèle du domaine (docs/modeles/domaine.drawio.png).
Elles servent aussi de schémas au contrat d'API (docs/api/openapi.yaml)."""
import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field
from pydantic.alias_generators import to_camel

Statut = Literal[
    "en attente de l'encadrant",
    "en attente de la chargée des stages",
    "refusée",
    "validée",
    "annulée",
]


class Etudiant(BaseModel):
    nom: str
    annee: int
    departement: str
    bloque_jusquau: datetime.date | None = None  # RM-07 : dernier jour du blocage (inclus)


class Enseignant(BaseModel):
    nom: str
    departement: str


class Entreprise(BaseModel):
    nom: str
    coordonnees: str = ""


class Demande(BaseModel):
    """Une demande de convention. Dans le JSON du contrat, les noms sont en camelCase (dateDepot)."""
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)

    id: int | None = None
    etudiant: str
    encadrant: str
    entreprise: str
    date_depot: datetime.date
    debut: datetime.date
    fin: datetime.date
    statut: Statut = "en attente de l'encadrant"
    motif_refus: str | None = None
    # Ces trois champs servent aux stories suivantes (US-07, US-09) : ils sont absents du contrat de US-01.
    date_validation: datetime.date | None = Field(default=None, exclude=True)
    type_annulation: Literal["désistement", "entreprise"] | None = Field(default=None, exclude=True)
    date_annulation: datetime.date | None = Field(default=None, exclude=True)


class DemandeDepot(BaseModel):
    """Ce que l'étudiant envoie avec POST /demandes."""
    etudiant: str
    encadrant: str
    entreprise: str
    debut: datetime.date
    fin: datetime.date

    model_config = {"json_schema_extra": {"examples": [
        {"etudiant": "Chahrazed Ouselati", "encadrant": "Mme Ben Salah", "entreprise": "Vermeg",
         "debut": "2027-07-01", "fin": "2027-07-28"}]}}


class Erreur(BaseModel):
    message: str
    regles: list[str] = []
