
from graph import construire_graphe
from comparaison import (
    mesurer_algorithme,
    dijkstra,
    charger_coordonnees
)
from recherche_algorithmes import bfs, dfs, greedy, astar


# =====================================
# 1. CONSTRUIRE LE GRAPHE
# =====================================

graphe = construire_graphe(k=4)

# Charger les coordonnées GPS
coordonnees = charger_coordonnees()


# =====================================
# 2. CHOISIR LA DESTINATION
# =====================================

depart = "D"
arrivee = "C10"  # Change seulement cette ligne


# =====================================
# 3. DEFINIR LES ALGORITHMES
# =====================================

algorithmes = {
    "BFS": bfs,
    "DFS": dfs,

    "Greedy": lambda g, d, a: greedy(
        g, d, a, coordonnees
    ),

    "A*": lambda g, d, a: astar(
        g, d, a, coordonnees
    ),

    "Dijkstra": dijkstra
}


# =====================================
# 4. VERIFIER LA DESTINATION
# =====================================

if depart not in graphe:
    raise ValueError("Le dépôt D est absent du graphe.")

if arrivee not in graphe:
    raise ValueError(f"{arrivee} est absent du graphe.")


# =====================================
# 5. TESTER LES ALGORITHMES
# =====================================

print("\n====================================")
print("       TEST DES ALGORITHMES")
print("====================================")

print("Départ :", depart)
print("Arrivée :", arrivee)

for nom, fonction in algorithmes.items():

    print("\n------------------------------------")
    print("Algorithme :", nom)

    resultat = mesurer_algorithme(
        fonction,
        graphe,
        depart,
        arrivee
    )

    for cle, valeur in resultat.items():
        print(f"{cle} : {valeur}")


print("\n====================================")
print("          FIN DU TEST")
print("====================================")
