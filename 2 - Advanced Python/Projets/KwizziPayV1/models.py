from exceptions import MontantInvalideError, SoldeInsuffisantError, KeyInexistanteError

import logging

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
        if not "solde" in donnees or "nom" not in donnees :
            raise KeyInexistanteError("La cle entree est absente dans le dictionnaire.")
        
        nom = donnees["nom"]
        solde = donnees["solde"]

        new_compte = cls(nom, solde)

        return new_compte

class Transaction():
    pass

class Portefeuille():
    pass

