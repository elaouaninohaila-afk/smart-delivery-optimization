
import pandas as pd
import folium
import requests
from config import DEPOT

# 1. Charger les fichiers
clients = pd.read_csv("data/clients.csv")
tournees = pd.read_csv("data/tournees.csv")

# 2. Créer la carte centrée sur le dépôt
carte = folium.Map(
    location=[DEPOT["latitude"], DEPOT["longitude"]],
    zoom_start=14,
    tiles=None
)

folium.TileLayer(
    tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
    attr="Esri",
    name="Esri World Street Map"
).add_to(carte)

# 3. Ajouter le dépôt
folium.Marker(
    location=[DEPOT["latitude"], DEPOT["longitude"]],
    popup="Dépôt principal",
    tooltip="Dépôt",
    icon=folium.Icon(color="red", icon="home")
).add_to(carte)

# 4. Préparer les coordonnées de chaque point
coordonnees = {
    "D": [DEPOT["latitude"], DEPOT["longitude"]]
}

for _, client in clients.iterrows():
    coordonnees[client["client_id"]] = [
        client["latitude"],
        client["longitude"]
    ]

# 5. Définir une couleur pour chaque véhicule
couleurs = {
    "V1": "blue",
    "V2": "green",
    "V3": "purple"
}

# 6. Ajouter les clients sur la carte
for _, client in clients.iterrows():
    folium.Marker(
        location=[
            client["latitude"],
            client["longitude"]
        ],
        popup=(
            f'Client : {client["client_id"]}<br>'
            f'Nom : {client["name"]}<br>'
            f'Catégorie : {client["category"]}<br>'
            f'Demande : {client["demand"]} kg'
        ),
        tooltip=client["client_id"],
        icon=folium.Icon(color="orange", icon="shopping-cart")
    ).add_to(carte)

# 7. Tracer les itinéraires des véhicules
for vehicule in ["V1", "V2", "V3"]:

    route = tournees[
        tournees["vehicle"] == vehicule
    ].sort_values("position")

    points = [
        coordonnees[point_id]
        for point_id in route["point_id"]
    ]

    # Ne pas tracer les véhicules sans client
    if len(points) <= 2:
        continue

    # OSRM calcule le trajet routier
    coords_osrm = ";".join(
        f"{longitude},{latitude}"
        for latitude, longitude in points
    )

    url = (
        "https://router.project-osrm.org/route/v1/driving/"
        + coords_osrm
    )

    try:
        response = requests.get(
            url,
            params={
                "overview": "full",
                "geometries": "geojson"
            },
            timeout=60
        )
        response.raise_for_status()

        resultat = response.json()

        if resultat["code"] != "Ok":
            raise ValueError("Itinéraire OSRM indisponible")

        geometrie = resultat["routes"][0]["geometry"]
        trajet = [
            [latitude, longitude]
            for longitude, latitude in geometrie["coordinates"]
        ]

        folium.PolyLine(
            trajet,
            color=couleurs[vehicule],
            weight=5,
            opacity=0.8,
            tooltip=f"Tournée {vehicule}"
        ).add_to(carte)

    except Exception as erreur:
        print(f"Erreur pour {vehicule} :", erreur)

folium.LayerControl().add_to(carte)
# 8. Enregistrer la carte
carte.save("carte_tournees.html")

print("Carte créée : carte_tournees.html")
