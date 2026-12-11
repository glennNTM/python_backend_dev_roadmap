from models import Compte, Transaction
from config import setup_logging

setup_logging()


t = Transaction("Glenn", "depot", 5000000)

print(t)
t.montant = 100
