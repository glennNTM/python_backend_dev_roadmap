from models import Compte, Transaction, Portefeuille
from config import setup_logging

setup_logging()


g = Compte("Glenn")
print(g)

h = Compte("Glenn", 5000)
print(h)