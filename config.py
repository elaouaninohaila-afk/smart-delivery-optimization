
# =====================================
# CONFIGURATION DU PROJET DE LIVRAISON
# =====================================

# 1. Dépôt de départ (coordonnées provisoires)
DEPOT = {
    "name": "Depot_Beni_Mellal",
    "latitude": 32.3373,
    "longitude": -6.3498
}

# 2. Nombre de véhicules
NOMBRE_VEHICULES = 3

# 3. Capacité maximale de chaque véhicule (kg)
CAPACITE_VEHICULE = 100

# 4. Capacités des trois véhicules
VEHICULES = [
    {"id": "V1", "capacity": 100},
    {"id": "V2", "capacity": 100},
    {"id": "V3", "capacity": 100}
]

# 5. Afficher la configuration
print("DEPOT :", DEPOT)
print("NOMBRE DE VEHICULES :", NOMBRE_VEHICULES)

for vehicule in VEHICULES:
    print(vehicule)
