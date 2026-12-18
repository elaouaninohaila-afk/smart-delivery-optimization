
import pandas as pd
from ortools.constraint_solver import pywrapcp, routing_enums_pb2
from config import DEPOT, NOMBRE_VEHICULES, CAPACITE_VEHICULE

# 1. Charger les données
clients = pd.read_csv("data/clients.csv")
distances = pd.read_csv("data/distance_matrix.csv", index_col=0)

# 2. Préparer les identifiants
labels = ["D"] + clients["client_id"].tolist()

# 3. Vérifier les dimensions
if distances.shape != (len(labels), len(labels)):
    raise ValueError("La matrice des distances ne correspond pas aux clients.")

# 4. Convertir les distances en mètres entiers
distance_data = (distances.loc[labels, labels] * 1000).round().astype(int)
distance_matrix = distance_data.values.tolist()

# 5. Préparer les demandes
demands = [0] + clients["demand"].astype(int).tolist()

# 6. Créer le gestionnaire des index
manager = pywrapcp.RoutingIndexManager(
    len(distance_matrix),
    NOMBRE_VEHICULES,
    0
)

# 7. Créer le modèle de routage
routing = pywrapcp.RoutingModel(manager)

# 8. Fonction de calcul de distance
def distance_callback(from_index, to_index):
    from_node = manager.IndexToNode(from_index)
    to_node = manager.IndexToNode(to_index)
    return distance_matrix[from_node][to_node]

distance_callback_index = routing.RegisterTransitCallback(distance_callback)
routing.SetArcCostEvaluatorOfAllVehicles(distance_callback_index)

# 9. Fonction de calcul des demandes
def demand_callback(from_index):
    from_node = manager.IndexToNode(from_index)
    return demands[from_node]

demand_callback_index = routing.RegisterUnaryTransitCallback(demand_callback)

# 10. Ajouter la contrainte de capacité
routing.AddDimensionWithVehicleCapacity(
    demand_callback_index,
    0,
    [CAPACITE_VEHICULE] * NOMBRE_VEHICULES,
    True,
    "Capacity"
)

# 11. Paramètres de recherche
search_parameters = pywrapcp.DefaultRoutingSearchParameters()
search_parameters.first_solution_strategy = (
    routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC
)
search_parameters.local_search_metaheuristic = (
    routing_enums_pb2.LocalSearchMetaheuristic.GUIDED_LOCAL_SEARCH
)
search_parameters.time_limit.seconds = 10

# 12. Lancer l'optimisation
solution = routing.SolveWithParameters(search_parameters)


# 13. Afficher et enregistrer les résultats

if solution:
    total_distance = 0
    tournees = []

    for vehicle_id in range(NOMBRE_VEHICULES):
        index = routing.Start(vehicle_id)

        route = ["D"]
        route_distance = 0
        route_demand = 0

        # Enregistrer le dépôt de départ
        tournees.append({
            "vehicle": f"V{vehicle_id + 1}",
            "position": 0,
            "point_id": "D"
        })

        position = 1

        while not routing.IsEnd(index):
            node = manager.IndexToNode(index)

            if node != 0:
                client_id = labels[node]
                route.append(client_id)
                route_demand += demands[node]

                tournees.append({
                    "vehicle": f"V{vehicle_id + 1}",
                    "position": position,
                    "point_id": client_id
                })

                position += 1

            previous_index = index
            index = solution.Value(routing.NextVar(index))

            route_distance += routing.GetArcCostForVehicle(
                previous_index, index, vehicle_id
            )

        route.append("D")

        # Enregistrer le dépôt d'arrivée
        tournees.append({
            "vehicle": f"V{vehicle_id + 1}",
            "position": position,
            "point_id": "D"
        })

        print(f"\nVéhicule V{vehicle_id + 1}")
        print("Tournée :", " -> ".join(route))
        print("Distance :", round(route_distance / 1000, 2), "km")
        print("Demande :", route_demand, "kg")

        total_distance += route_distance

    # Enregistrer toutes les tournées
    df_tournees = pd.DataFrame(tournees)
    df_tournees.to_csv(
        "data/tournees.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print("\nDistance totale :", round(total_distance / 1000, 2), "km")
    print("Fichier data/tournees.csv créé !")

else:
    print("Aucune solution trouvée.")
