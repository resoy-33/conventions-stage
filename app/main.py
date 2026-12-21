"""Couche API : reçoit les requêtes HTTP et renvoie les réponses (ADR-001).
Aucune règle métier ici : elles sont toutes dans le Service."""
import datetime

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.openapi.utils import get_openapi
from fastapi.responses import JSONResponse

from app.depot import Depot
from app.modeles import Demande, DemandeDepot, Enseignant, Entreprise, Erreur, Etudiant
from app.service import Conflit, RegleNonRespectee, ServiceDemandes


def reponse_refus(description):
    """Une réponse d'erreur du contrat : un objet Erreur, avec sa description."""
    return {"model": Erreur, "description": description}


def refus(code, erreur):
    return JSONResponse(status_code=code, content={"message": str(erreur), "regles": erreur.regles})


def creer_app(depot, horloge=datetime.date.today):
    service = ServiceDemandes(depot, horloge)
    app = FastAPI(title="Conventions de stage d'été", version="1.0.0")

    @app.exception_handler(RequestValidationError)
    def demande_mal_ecrite(requete, erreur):
        return JSONResponse(status_code=400, content={
            "message": "Demande mal écrite : vérifiez les noms et les dates (AAAA-MM-JJ).", "regles": []})

    @app.post("/demandes", summary="Déposer une demande de convention (US-01)", status_code=201,
              response_model=Demande, response_model_by_alias=True,
              response_description="Demande enregistrée, en attente de l'encadrant",
              responses={400: reponse_refus("La demande ne respecte pas une règle "
                                            "(dates, durée, délai de dépôt, année, département)"),
                         409: reponse_refus("Conflit avec l'état actuel (demande en cours, encadrant complet, "
                                            "places réservées à la 3e année, étudiant bloqué)")})
    def deposer(demande: DemandeDepot):
        try:
            return service.deposer_demande(demande)
        except RegleNonRespectee as erreur:
            return refus(400, erreur)
        except Conflit as erreur:
            return refus(409, erreur)

    app.openapi = lambda: contrat(app)
    return app


def contrat(app):
    """Le contrat affiché sur /docs. FastAPI y ajoute une réponse 422 que notre
    contrat n'a pas (une demande mal écrite reçoit 400) : on la retire."""
    if app.openapi_schema is None:
        schema = get_openapi(title=app.title, version=app.version, routes=app.routes)
        for operations in schema["paths"].values():
            for operation in operations.values():
                operation["responses"].pop("422", None)
        for nom in ("HTTPValidationError", "ValidationError"):
            schema["components"]["schemas"].pop(nom, None)
        app.openapi_schema = schema
    return app.openapi_schema


def depot_de_demonstration():
    """Quelques personnes des exemples de US-01, pour essayer l'application à la main."""
    depot = Depot()
    for etudiant in (Etudiant(nom="Chahrazed Ouselati", annee=3, departement="Informatique"),
                     Etudiant(nom="Yassine Askri", annee=2, departement="Informatique"),
                     Etudiant(nom="Mazen Mathlouthi", annee=1, departement="Informatique")):
        depot.ajouter_etudiant(etudiant)
    for enseignant in (Enseignant(nom="Mme Ben Salah", departement="Informatique"),
                       Enseignant(nom="M. Jaziri", departement="Gestion")):
        depot.ajouter_enseignant(enseignant)
    depot.ajouter_entreprise(Entreprise(nom="Vermeg"))
    return depot


# L'application lancée par : uvicorn app.main:app --reload
app = creer_app(depot_de_demonstration())
