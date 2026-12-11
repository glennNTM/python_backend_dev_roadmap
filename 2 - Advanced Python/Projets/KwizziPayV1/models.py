from dataclasses import dataclass, field
from datetime import datetime
import logging

from exceptions import MontantInvalideError, SoldeInsuffisantError, KeyInexistanteError, OperationInvalideError, CompteDejaExistantError, CompteInexistantError


logger = logging.getLogger(__name__)  

class Compte():

    def __init__(self, nom: str, solde: int = 0):
        self._nom = nom
        if type(solde) == bool:
            logger.warning(f"La valeur {solde} est invalide. Le compte {self.nom} n'a ete initialise. ")
            raise MontantInvalideError("La valeur entree comme solde initial est invalide. Entrer un nombre entier positif")
        elif not isinstance(solde, int):
            logger.warning(f"La valeur {solde} est invalide. Le compte {self.nom} n'a ete initialise. ")
            raise MontantInvalideError("La valeur entree comme solde initial est invalide. Entrer un nombre entier positif")
        if solde < 0:
            logger.warning(f"Le compte {self.nom} a ete initialise avec un solde invalide de {solde}. ")
            raise MontantInvalideError("Le solde initial doit etre positif.")
        self._solde = solde


    def __str__(self):
        return f"Compte de {self._nom}: {self._solde} XAF."

    def __repr__(self):
        return f"Compte('{self._nom}', {self._solde})"

    @property
    def nom(self):
        return self._nom
    
    @property
    def solde(self):
        return self._solde

    @staticmethod
    def est_montant_valide(montant: int):
        if type(montant) == bool:
            logger.warning(f"Le type du montant n'est pas valide. {montant} est de type {type(montant)} ")
            raise MontantInvalideError("Le type du montant n'est pas valide. Le montant doit etre un entier positif.")
        elif not isinstance(montant, int):
            logger.warning(f"Le type du montant n'est pas valide. {montant} est de type {type(montant)} ")
            raise MontantInvalideError("Le type du montant n'est pas valide. Le montant doit etre un entier positif.")
        elif montant <= 0:
            logger.warning(f"La valeur du montant n'est pas valide. Montant: {montant} ")
            raise MontantInvalideError("Le type du montant n'est pas valide. Le montant doit etre un entier positif.")
            
        
    def deposer(self, montant):
        self.est_montant_valide(montant)

        self._solde += montant
        logger.info(f"Depot de {montant} sur le compte de {self.nom} efectue avec succes. Solde: {self._solde} XAF.")
        return self._solde
        

    def retirer(self, montant: int):
        self.est_montant_valide(montant)

        if montant > self._solde:
            logger.warning(f"Retrait refuse car le solde est insufisant. Compte: {self.nom}. Solde: {self._solde}. Montant de l'operation: {montant} ")
            raise SoldeInsuffisantError("L'operation ne peut pas etre effectuer. Le solde est inferieur au montant a retirer.")
        
        self._solde -= montant
        logger.info(f"Retrait de {montant} sur le compte de {self.nom} efectue avec succes. Solde: {self._solde} XAF.")

        return self._solde

    def vers_dict(self):
        """Convertit une instance de Compte en dictionnaire pour pouvoir la stocker et retourne le dictionnaire"""
        compte_dict = {}

        compte_dict["nom"] = self._nom
        compte_dict["solde"] = self._solde

        return compte_dict

    @classmethod
    def depuis_dict(cls, donnees: dict):
        """Convertit un dictionnaire lu du JSON en une instance de compte et """
        if not all(cle in donnees for cle in ("nom", "solde")):
            raise KeyInexistanteError("Une cle entree est absente dans le dictionnaire.")
        
        nom = donnees["nom"]
        solde = donnees["solde"]

        new_compte = cls(nom, solde)

        return new_compte


@dataclass(frozen=True)
class Transaction():
    nom_compte: str
    type_operation: str
    montant: int
    date: datetime = field(default_factory=datetime.now)

    def __post_init__(self):
        Compte.est_montant_valide(montant=self.montant)
        if not self.type_operation in ("depot", "retrait"):
            raise OperationInvalideError("Operation invalide. Veuillez choisir une operation valide.")
    
    def vers_dict(self):
        """Convertit une instance de Transaction en dictionnaire pour pouvoir la stocker et retourne le dictionnaire"""

        trans_dict = {}

        trans_dict["nom"] = self.nom_compte
        trans_dict["type"] = self.type_operation
        trans_dict["montant"] = self.montant
        trans_dict["date"] = self.date.isoformat()

        return trans_dict

    @classmethod
    def depuis_dict(cls, donnees: dict):
        if not all(cle in donnees for cle in ("nom", "type", "montant", "date")):
            raise KeyInexistanteError("Une cle entree est absente dans le dictionnaire.")

        nom = donnees["nom"]
        type_de_transaction = donnees["type"]
        montant = donnees["montant"]
        date = datetime.fromisoformat(donnees["date"])
        

        new_transaction = cls(nom, type_de_transaction, montant, date)

        return new_transaction


class Portefeuille():
    def __init__(self):
        self.comptes = {}
        self.transactions = [{}]

    def creer_compte(self, nom: str, solde_initial: int) -> Compte:
            if nom in self.comptes[nom]:
                logger.warning(f"Le compte {nom} existe deja. Il n'a pas ete recree.")
                raise CompteDejaExistantError(f"Le compte {nom} existe deja.")

            nouveau_compte = Compte(nom=nom, solde=solde_initial)
            self.comptes[nom] = nouveau_compte
            logger.info(f"Le compte {nom} a ete cree avec succes.")

            return nouveau_compte

    def obtenir_compte(self, nom: str):
        if not nom in self.comptes:
            raise  CompteInexistantError("Ce compte n'existe pas.")
        return self.comptes[nom]
