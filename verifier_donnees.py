
import pandas as pd
from config import NOMBRE_VEHICULES, CAPACITE_VEHICULE

# Charger les clients
clients = pd.read_csv("data/clients.csv")

# Calculer les capacités
demande_totale = clients["demand"].sum()
capacite_totale = NOMBRE_VEHICULES * CAPACITE_VEHICULE

print("Nombre de clients :", len(clients))
print("Nombre de véhicules :", NOMBRE_VEHICULES)
print("Demande totale :", demande_totale, "kg")
print("Capacité totale :", capacite_totale, "kg")

if demande_totale <= capacite_totale:
    print("Les capacités sont suffisantes !")
else:
    print("Attention : capacité insuffisante !")
