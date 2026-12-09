from models import Compte
from config import setup_logging

setup_logging()


c = Compte("Baba", 1000)

print(c)

a = Compte.depuis_dict({"nom": "Glenn", "solde": 100000})
b = a.vers_dict()
print(a, b)

fail = Compte.depuis_dict({"solde": 50000})