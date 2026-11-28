from models import Compte
from config import setup_logging

setup_logging()


c = Compte("Baba", 10000)
b = Compte("Mike")


c.deposer(1000)
c.retirer(500)
print(c, b)
