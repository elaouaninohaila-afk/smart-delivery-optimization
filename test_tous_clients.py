
import pandas as pd

from graph import construire_graphe
from comparaison import mesurer_algorithme, dijkstra, charger_coordonnees
from recherche_algorithmes import bfs, dfs, greedy, astar


# =========================================
# 1. CONSTRUIRE LE GRAPHE
# =========================================

graphe = construire_graphe(k=4)
coordonnees = charger_coordonnees()

depart = "D"


# =========================================
# 2. DEFINIR LES ALGORITHMES
# =========================================

algorithmes = {
    "BFS": bfs,
    "DFS": dfs,
    "Greedy": lambda g, d, a: greedy(g, d, a, coordonnees),
    "A*": lambda g, d, a: astar(g, d, a, coordonnees),
    "Dijkstra": dijkstra
}


# =========================================
# 3. TESTER TOUS LES CLIENTS
# =========================================

resultats = []

clients = [point for point in graphe if point != depart]

print("\n======================================")
print(" TEST AUTOMATIQUE DE TOUS LES CLIENTS")
print("======================================")

for arrivee in clients:

    print(f"\nTest de la destination : {arrivee}")

    for nom, fonction in algorithmes.items():

        resultat = mesurer_algorithme(
            fonction,
            graphe,
            depart,
            arrivee
        )

        resultat["Destination"] = arrivee
        resultat["Algorithme"] = nom

        resultats.append(resultat)


# =========================================
# 4. CREER LE TABLEAU FINAL
# =========================================

tableau = pd.DataFrame(resultats)

colonnes = [
    "Destination",
    "Algorithme",
    "Chemin",
    "Distance (km)",
    "Temps (ms)",
    "Mémoire (Ko)",
    "Points visités"
]

tableau = tableau[colonnes]

print("\n======================================")
print(" RESULTATS DE TOUS LES CLIENTS")
print("======================================")

print(tableau.to_string(index=False))


# =========================================
# 5. ENREGISTRER LES RESULTATS
# =========================================

tableau.to_csv(
    "data/tests_tous_clients.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nFichier créé : data/tests_tous_clients.csv")
print("Nombre de tests :", len(resultats))
print("Tests terminés avec succès !")
