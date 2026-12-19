
import time
import tracemalloc
import heapq
import pandas as pd

from graph import construire_graphe

from recherche_algorithmes import (
    bfs,
    dfs,
    greedy,
    astar
)

from config import DEPOT


# ==================================================
# 1. DIJKSTRA : ALGORITHME DE REFERENCE
# ==================================================

def dijkstra(graphe, depart, arrivee):
    """
    Recherche le chemin de distance minimale
    dans un graphe pondéré.
    """

    file = [(0, depart)]

    distances = {depart: 0}
    parents = {depart: None}

    visites = []
    explores = set()

    while file:

        cout, sommet = heapq.heappop(file)

        if sommet in explores:
            continue

        explores.add(sommet)
        visites.append(sommet)

        if sommet == arrivee:
            break

        for voisin, poids in graphe[sommet].items():

            nouveau_cout = cout + poids

            if nouveau_cout < distances.get(
                voisin, float("inf")
            ):

                distances[voisin] = nouveau_cout
                parents[voisin] = sommet

                heapq.heappush(
                    file,
                    (nouveau_cout, voisin)
                )

    if arrivee not in distances:
        return None, float("inf"), visites

    chemin = []
    courant = arrivee

    while courant is not None:
        chemin.append(courant)
        courant = parents[courant]

    chemin.reverse()

    return chemin, distances[arrivee], visites


# ==================================================
# 2. MESURE DU TEMPS ET DE LA MEMOIRE
# ==================================================

def mesurer_algorithme(
    fonction,
    graphe,
    depart,
    arrivee
):
    """
    Mesure le temps d'exécution et la mémoire utilisée.
    """

    tracemalloc.start()

    debut = time.perf_counter()

    chemin, distance, visites = fonction(
        graphe, depart, arrivee
    )

    fin = time.perf_counter()

    _, memoire = tracemalloc.get_traced_memory()

    tracemalloc.stop()

    temps_ms = (fin - debut) * 1000
    memoire_ko = memoire / 1024

    return {
        "Chemin": (
            " -> ".join(chemin)
            if chemin
            else "Aucun chemin"
        ),
        "Distance (km)": (
            round(distance, 4)
            if chemin
            else None
        ),
        "Temps (ms)": round(temps_ms, 4),
        "Mémoire (Ko)": round(memoire_ko, 2),
        "Points visités": len(visites)
    }


# ==================================================
# 3. CHARGEMENT DES COORDONNEES GPS
# ==================================================

def charger_coordonnees():

    clients = pd.read_csv("data/clients.csv")

    colonnes_requises = [
        "client_id",
        "latitude",
        "longitude"
    ]

    for colonne in colonnes_requises:

        if colonne not in clients.columns:
            raise ValueError(
                f"Colonne manquante dans clients.csv : {colonne}"
            )

    coordonnees = {

        "D": (
            float(DEPOT["latitude"]),
            float(DEPOT["longitude"])
        )
    }

    for _, client in clients.iterrows():

        identifiant = str(client["client_id"])

        coordonnees[identifiant] = (
            float(client["latitude"]),
            float(client["longitude"])
        )

    return coordonnees


# ==================================================
# 4. PROGRAMME PRINCIPAL
# ==================================================

if __name__ == "__main__":

    print("\n====================================")
    print(" COMPARAISON DES ALGORITHMES")
    print("====================================")

    # Construire le graphe
    graphe = construire_graphe(k=4)

    # Charger les coordonnées GPS
    coordonnees = charger_coordonnees()

    # Choisir le point de départ et d'arrivée
    depart = "D"
    arrivee = "C20"

    # Vérifier les points
    if depart not in graphe:
        raise ValueError("Le dépôt D est absent du graphe.")

    if arrivee not in graphe:
        raise ValueError(
            f"Le client {arrivee} est absent du graphe."
        )

    # Vérifier les coordonnées
    for point in graphe:

        if point not in coordonnees:
            raise ValueError(
                f"Coordonnées GPS manquantes pour {point}"
            )

    # Définir les algorithmes à comparer
    algorithmes = {

        "BFS": bfs,

        "DFS": dfs,

        "Greedy": lambda g, d, a: greedy(
            g, d, a, coordonnees
        ),

        "A*": lambda g, d, a: astar(
            g, d, a, coordonnees
        ),

        "Dijkstra (référence)": dijkstra
    }

    resultats = []

    # Exécuter chaque algorithme
    for nom, fonction in algorithmes.items():

        print(f"\nExécution de {nom}...")

        resultat = mesurer_algorithme(
            fonction,
            graphe,
            depart,
            arrivee
        )

        resultat["Algorithme"] = nom

        resultats.append(resultat)

    # Créer le tableau de comparaison
    tableau = pd.DataFrame(resultats)

    colonnes = [
        "Algorithme",
        "Chemin",
        "Distance (km)",
        "Temps (ms)",
        "Mémoire (Ko)",
        "Points visités"
    ]

    tableau = tableau[colonnes]

    print("\n====================================")
    print(" RESULTATS DE LA COMPARAISON")
    print("====================================")

    print(tableau.to_string(index=False))

    # Enregistrer les résultats
    tableau.to_csv(
        "data/comparaison_algorithmes.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print("\n====================================")
    print("Résultats enregistrés avec succès !")
    print("Fichier : data/comparaison_algorithmes.csv")
    print("====================================")
