
import pandas as pd
import requests

from config import DEPOT

# 1. Charger les 20 clients
clients = pd.read_csv("data/clients.csv")

# 2. Vérifier les coordonnées
clients = clients.dropna(
    subset=["latitude", "longitude"]
)

# 3. Construire la liste des points
# Le dépôt est le premier point
points = [
    {
        "id": "D",
        "latitude": DEPOT["latitude"],
        "longitude": DEPOT["longitude"]
    }
]

# Ajouter les clients
for _, client in clients.iterrows():
    points.append({
        "id": client["client_id"],
        "latitude": client["latitude"],
        "longitude": client["longitude"]
    })

# 4. Préparer les coordonnées
# OSRM utilise longitude,latitude
coordinates = ";".join(
    f'{p["longitude"]},{p["latitude"]}'
    for p in points
)

# 5. Appeler le service OSRM
url = (
    "https://router.project-osrm.org/table/v1/driving/"
    + coordinates
)

params = {
    "annotations": "distance,duration"
}

response = requests.get(
    url,
    params=params,
    timeout=60
)

response.raise_for_status()
result = response.json()

if result["code"] != "Ok":
    raise Exception("Erreur OSRM : " + result["code"])

# 6. Créer les noms des lignes et colonnes
labels = [p["id"] for p in points]

# 7. Créer la matrice des distances en kilomètres
distance_matrix = pd.DataFrame(
    result["distances"],
    index=labels,
    columns=labels
) / 1000

# 8. Créer la matrice des durées en minutes
duration_matrix = pd.DataFrame(
    result["durations"],
    index=labels,
    columns=labels
) / 60

# 9. Enregistrer les deux matrices
distance_matrix.to_csv(
    "data/distance_matrix.csv",
    encoding="utf-8-sig"
)

duration_matrix.to_csv(
    "data/duration_matrix.csv",
    encoding="utf-8-sig"
)

# 10. Afficher les résultats
print("Matrice des distances (km) :")
print(distance_matrix.round(2))

print("\nMatrice des durées (minutes) :")
print(duration_matrix.round(2))

print("\nNombre de points :", len(points))
print("Matrices créées avec succès !")
