"""Couche Dépôt : lit et enregistre les données dans la base (ADR-001).
Aucune règle métier ici : le Dépôt rend toutes les demandes, même refusées ou annulées.
C'est le Service qui décide lesquelles comptent (RM-11)."""
import sqlite3

from app.modeles import Demande, Enseignant, Entreprise, Etudiant


class Depot:
    def __init__(self, fichier=":memory:"):
        self.base = sqlite3.connect(fichier, check_same_thread=False)
        self.base.row_factory = sqlite3.Row
        self.base.executescript("""
            CREATE TABLE IF NOT EXISTS etudiant (
                nom TEXT PRIMARY KEY, annee INTEGER, departement TEXT, bloque_jusquau TEXT);
            CREATE TABLE IF NOT EXISTS enseignant (
                nom TEXT PRIMARY KEY, departement TEXT);
            CREATE TABLE IF NOT EXISTS entreprise (
                nom TEXT PRIMARY KEY, coordonnees TEXT);
            CREATE TABLE IF NOT EXISTS demande (
                id INTEGER PRIMARY KEY,
                etudiant TEXT REFERENCES etudiant(nom),
                encadrant TEXT REFERENCES enseignant(nom),
                entreprise TEXT REFERENCES entreprise(nom),
                date_depot TEXT, debut TEXT, fin TEXT, statut TEXT, motif_refus TEXT,
                date_validation TEXT, type_annulation TEXT, date_annulation TEXT);
        """)

    # --- Étudiants, enseignants, entreprises (importés ou ajoutés hors de US-01) ---

    def ajouter_etudiant(self, etudiant):
        self.base.execute("INSERT INTO etudiant VALUES (?, ?, ?, ?)",
                          (etudiant.nom, etudiant.annee, etudiant.departement,
                           _texte(etudiant.bloque_jusquau)))
        self.base.commit()

    def ajouter_enseignant(self, enseignant):
        self.base.execute("INSERT INTO enseignant VALUES (?, ?)", (enseignant.nom, enseignant.departement))
        self.base.commit()

    def ajouter_entreprise(self, entreprise):
        self.base.execute("INSERT INTO entreprise VALUES (?, ?)", (entreprise.nom, entreprise.coordonnees))
        self.base.commit()

    def lire_etudiant(self, nom):
        """L'étudiant qui porte ce nom, ou None s'il n'existe pas."""
        ligne = self.base.execute("SELECT * FROM etudiant WHERE nom = ?", (nom,)).fetchone()
        return Etudiant(nom=ligne["nom"], annee=ligne["annee"], departement=ligne["departement"],
                        bloque_jusquau=ligne["bloque_jusquau"]) if ligne else None

    def lire_enseignant(self, nom):
        """L'enseignant qui porte ce nom, ou None s'il n'existe pas."""
        ligne = self.base.execute("SELECT * FROM enseignant WHERE nom = ?", (nom,)).fetchone()
        return Enseignant(nom=ligne["nom"], departement=ligne["departement"]) if ligne else None

    def lire_entreprise(self, nom):
        """L'entreprise qui porte ce nom, ou None si une chargée des stages ne l'a pas ajoutée."""
        ligne = self.base.execute("SELECT * FROM entreprise WHERE nom = ?", (nom,)).fetchone()
        return Entreprise(nom=ligne["nom"], coordonnees=ligne["coordonnees"]) if ligne else None

    # --- Demandes ---

    def lire_demandes_etudiant(self, nom, ete):
        """Toutes les demandes d'un étudiant pour l'été de cette année (tous statuts)."""
        return self._demandes("SELECT * FROM demande WHERE etudiant = ? AND substr(debut, 1, 4) = ? ORDER BY id",
                              (nom, str(ete)))

    def lire_demandes_encadrant(self, nom, ete):
        """Toutes les demandes où cet enseignant est choisi, pour l'été de cette année (tous statuts)."""
        return self._demandes("SELECT * FROM demande WHERE encadrant = ? AND substr(debut, 1, 4) = ? ORDER BY id",
                              (nom, str(ete)))

    def enregistrer(self, demande):
        """Enregistre la demande et la rend, avec son numéro."""
        curseur = self.base.execute(
            "INSERT INTO demande (etudiant, encadrant, entreprise, date_depot, debut, fin, statut, motif_refus,"
            " date_validation, type_annulation, date_annulation) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (demande.etudiant, demande.encadrant, demande.entreprise, _texte(demande.date_depot),
             _texte(demande.debut), _texte(demande.fin), demande.statut, demande.motif_refus,
             _texte(demande.date_validation), demande.type_annulation, _texte(demande.date_annulation)))
        self.base.commit()
        return demande.model_copy(update={"id": curseur.lastrowid})

    def _demandes(self, requete, parametres):
        return [Demande(id=l["id"], etudiant=l["etudiant"], encadrant=l["encadrant"],
                        entreprise=l["entreprise"], date_depot=l["date_depot"], debut=l["debut"],
                        fin=l["fin"], statut=l["statut"], motif_refus=l["motif_refus"],
                        date_validation=l["date_validation"], type_annulation=l["type_annulation"],
                        date_annulation=l["date_annulation"])
                for l in self.base.execute(requete, parametres).fetchall()]


def _texte(date):
    """Une date écrite « 2027-07-01 » pour la base, ou None."""
    return date.isoformat() if date else None
