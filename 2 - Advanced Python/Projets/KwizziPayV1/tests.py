from models import Compte
from config import setup_logging

setup_logging()


c = Compte("Baba", 1000)

a = c.vers_dict()
a["solde"] = 5000


print(a, c.solde )