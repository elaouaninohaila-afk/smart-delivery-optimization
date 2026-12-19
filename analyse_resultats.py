
import pandas as pd

# 1. Charger les résultats
df = pd.read_csv("data/tests_tous_clients.csv")

# 2. Calculer les moyennes par algorithme
synthese = df.groupby("Algorithme").agg({
    "Distance (km)": "mean",
    "Temps (ms)": "mean",
    "Mémoire (Ko)": "mean",
    "Points visités": "mean"
}).round(4)

print("\n========== SYNTHESE DES ALGORITHMES ==========")
print(synthese)

# 3. Comparer les distances avec Dijkstra
distances = df.pivot(
    index="Destination",
    columns="Algorithme",
    values="Distance (km)"
)

reference = distances["Dijkstra"]

ecarts = pd.DataFrame(index=distances.index)

for algo in ["BFS", "DFS", "Greedy", "A*"]:
    ecarts[algo] = (
        (distances[algo] - reference)
        / reference
    ) * 100

ecarts = ecarts.round(2)

print("\n========== ECARTS PAR RAPPORT A DIJKSTRA (%) ==========")
print(ecarts)

# 4. Compter les distances identiques à Dijkstra
print("\n========== DISTANCES IDENTIQUES A DIJKSTRA ==========")

for algo in ["BFS", "DFS", "Greedy", "A*"]:
    nombre = (
        (distances[algo] - reference).abs() < 0.00001
    ).sum()

    print(f"{algo} : {nombre}/20 destinations")

# 5. Enregistrer les tableaux
synthese.to_csv(
    "data/synthese_algorithmes.csv",
    encoding="utf-8-sig"
)

ecarts.to_csv(
    "data/ecarts_distance.csv",
    encoding="utf-8-sig"
)

print("\nLes deux fichiers de synthèse ont été créés.")
