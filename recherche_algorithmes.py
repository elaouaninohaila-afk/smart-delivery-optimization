
from collections import deque
import heapq
import math


# ==================================================
# 1. DISTANCE GEOGRAPHIQUE : HAVERSINE
# ==================================================

def distance_haversine(coord1, coord2):
    """
    Calcule la distance directe entre deux coordonnées GPS.
    Résultat en kilomètres.
    """

    lat1, lon1 = coord1
    lat2, lon2 = coord2

    rayon_terre = 6371

    lat1 = math.radians(lat1)
    lon1 = math.radians(lon1)
    lat2 = math.radians(lat2)
    lon2 = math.radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(dlon / 2) ** 2
    )

    c = 2 * math.atan2(
        math.sqrt(a),
        math.sqrt(1 - a)
    )

    return rayon_terre * c


# ==================================================
# 2. RECONSTRUCTION DU CHEMIN
# ==================================================

def reconstruire_chemin(parents, depart, arrivee):

    if arrivee not in parents:
        return None

    chemin = []
    courant = arrivee

    while courant is not None:
        chemin.append(courant)
        courant = parents[courant]

    chemin.reverse()

    return chemin


# ==================================================
# 3. CALCUL DE LA DISTANCE TOTALE
# ==================================================

def calculer_distance(graphe, chemin):

    if chemin is None:
        return float("inf")

    distance = 0

    for i in range(len(chemin) - 1):

        origine = chemin[i]
        destination = chemin[i + 1]

        distance += graphe[origine][destination]

    return distance


# ==================================================
# 4. BFS : RECHERCHE EN LARGEUR
# ==================================================

def bfs(graphe, depart, arrivee):

    file = deque([depart])

    parents = {depart: None}
    visites = []

    while file:

        sommet = file.popleft()
        visites.append(sommet)

        if sommet == arrivee:
            break

        for voisin in graphe[sommet]:

            if voisin not in parents:

                parents[voisin] = sommet
                file.append(voisin)

    chemin = reconstruire_chemin(
        parents, depart, arrivee
    )

    distance = calculer_distance(graphe, chemin)

    return chemin, distance, visites


# ==================================================
# 5. DFS : RECHERCHE EN PROFONDEUR
# ==================================================

def dfs(graphe, depart, arrivee):

    pile = [depart]

    parents = {depart: None}
    visites = []

    while pile:

        sommet = pile.pop()
        visites.append(sommet)

        if sommet == arrivee:
            break

        voisins = list(graphe[sommet].keys())

        for voisin in reversed(voisins):

            if voisin not in parents:

                parents[voisin] = sommet
                pile.append(voisin)

    chemin = reconstruire_chemin(
        parents, depart, arrivee
    )

    distance = calculer_distance(graphe, chemin)

    return chemin, distance, visites


# ==================================================
# 6. GREEDY BEST-FIRST SEARCH
# ==================================================

def greedy(graphe, depart, arrivee, coordonnees):
    """
    Greedy choisit le point qui semble le plus proche
    géographiquement de la destination.

    Il utilise h(n), sans tenir compte du coût déjà parcouru.
    Il ne garantit pas le chemin optimal.
    """

    file = []

    h_depart = distance_haversine(
        coordonnees[depart],
        coordonnees[arrivee]
    )

    heapq.heappush(file, (h_depart, depart))

    parents = {depart: None}
    visites = []
    explores = set()

    while file:

        _, sommet = heapq.heappop(file)

        if sommet in explores:
            continue

        explores.add(sommet)
        visites.append(sommet)

        if sommet == arrivee:
            break

        for voisin in graphe[sommet]:

            if voisin not in explores and voisin not in parents:

                parents[voisin] = sommet

                h = distance_haversine(
                    coordonnees[voisin],
                    coordonnees[arrivee]
                )

                heapq.heappush(
                    file,
                    (h, voisin)
                )

    chemin = reconstruire_chemin(
        parents, depart, arrivee
    )

    distance = calculer_distance(graphe, chemin)

    return chemin, distance, visites


# ==================================================
# 7. A* : A-STAR
# ==================================================

def astar(graphe, depart, arrivee, coordonnees):
    """
    A* utilise :
    g(n) = distance routière déjà parcourue.
    h(n) = distance géographique estimée jusqu'à l'arrivée.
    f(n) = g(n) + h(n).

    L'heuristique Haversine est admissible si les distances
    routières de la matrice sont au moins égales aux distances
    géographiques directes.
    """

    def heuristique(point):

        return distance_haversine(
            coordonnees[point],
            coordonnees[arrivee]
        )

    file = []

    heapq.heappush(
        file,
        (heuristique(depart), 0, depart)
    )

    parents = {depart: None}
    couts = {depart: 0}

    visites = []
    explores = set()

    while file:

        _, cout_actuel, sommet = heapq.heappop(file)

        if sommet in explores:
            continue

        explores.add(sommet)
        visites.append(sommet)

        if sommet == arrivee:
            break

        for voisin, distance in graphe[sommet].items():

            nouveau_cout = cout_actuel + distance

            if nouveau_cout < couts.get(
                voisin, float("inf")
            ):

                couts[voisin] = nouveau_cout
                parents[voisin] = sommet

                f = nouveau_cout + heuristique(voisin)

                heapq.heappush(
                    file,
                    (f, nouveau_cout, voisin)
                )

    chemin = reconstruire_chemin(
        parents, depart, arrivee
    )

    distance = calculer_distance(graphe, chemin)

    return chemin, distance, visites
