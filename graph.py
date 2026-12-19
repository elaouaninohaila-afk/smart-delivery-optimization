
import pandas as pd


def construire_graphe(fichier="data/distance_matrix.csv", k=4):
    """
    Construit un graphe à partir de la matrice des distances routières.

    Chaque point est relié à ses k voisins les plus proches.
    Si A est voisin de B, on conserve les deux directions :
    A -> B et B -> A, avec leurs distances routières respectives.

    Le graphe est donc orienté et pondéré.
    """

    matrice = pd.read_csv(fichier, index_col=0)

    # Vérifier la forme de la matrice
    if matrice.shape[0] != matrice.shape[1]:
        raise ValueError("La matrice doit être carrée.")

    # Vérifier les mêmes points dans les lignes et les colonnes
    if set(matrice.index) != set(matrice.columns):
        raise ValueError(
            "Les lignes et colonnes de la matrice ne correspondent pas."
        )

    # Vérifier les valeurs numériques
    matrice = matrice.apply(pd.to_numeric, errors="coerce")

    if matrice.isna().any().any():
        raise ValueError("La matrice contient des valeurs manquantes.")

    if (matrice < 0).any().any():
        raise ValueError("Les distances ne doivent pas être négatives.")

    if k < 1:
        raise ValueError("k doit être supérieur ou égal à 1.")

    graphe = {point: {} for point in matrice.index}

    # Déterminer les k voisins les plus proches de chaque point
    for origine in matrice.index:

        distances = matrice.loc[origine].drop(origine)
        voisins = distances.nsmallest(min(k, len(distances)))

        for destination in voisins.index:

            # Conserver les distances réelles dans les deux sens
            graphe[origine][destination] = float(
                matrice.loc[origine, destination]
            )

            graphe[destination][origine] = float(
                matrice.loc[destination, origine]
            )

    return graphe


if __name__ == "__main__":

    graphe = construire_graphe(k=4)

    print("===== GRAPHE CONSTRUIT =====")
    print("Nombre de points :", len(graphe))

    print("\nVoisins du dépôt D :")

    for voisin, distance in graphe["D"].items():
        print(f"D -> {voisin} : {distance:.4f} km")
