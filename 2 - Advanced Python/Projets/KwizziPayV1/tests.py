from models import Compte
from config import setup_logging

setup_logging()


c = Compte("Baba", True)

print(c.solde)