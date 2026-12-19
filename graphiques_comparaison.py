
import pandas as pd
import matplotlib.pyplot as plt
import os

# =====================================
# 1. CHARGER LES RESULTATS
# =====================================

# Chemin du projet
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

fichier = os.path.join(
    BASE_DIR, "data", "tests_tous_clients.csv"
)

dossier = os.path.join(
    BASE_DIR, "data", "graphiques"
)

df = pd.read_csv(fichier)

synthese = df.groupby("Algorithme").agg({
    "Distance (km)": "mean",
    "Temps (ms)": "mean",
    "Mémoire (Ko)": "mean",
    "Points visités": "mean"
}).round(4)

os.makedirs(dossier, exist_ok=True)

print("Données chargées avec succès !")
print(synthese)

# =====================================
# 2. FONCTION POUR CREER UN GRAPHIQUE
# =====================================

def creer_graphique(colonne, titre, ylabel, nom_fichier):

    plt.figure(figsize=(9, 5))

    synthese[colonne].sort_values().plot(
        kind="bar",
        edgecolor="black"
    )

    plt.title(titre)
    plt.xlabel("Algorithmes")
    plt.ylabel(ylabel)
    plt.xticks(rotation=0)
    plt.grid(axis="y", alpha=0.3)
    plt.tight_layout()

    chemin = os.path.join(dossier, nom_fichier)

    plt.savefig(chemin, dpi=300, bbox_inches="tight")

    plt.close()

    print("Graphique créé :", chemin)


# =====================================
# 3. CREATION DES 4 GRAPHIQUES
# =====================================

creer_graphique(
    "Distance (km)",
    "Distance moyenne par algorithme",
    "Distance moyenne (km)",
    "distance.png"
)

creer_graphique(
    "Temps (ms)",
    "Temps moyen d'exécution",
    "Temps (ms)",
    "temps.png"
)

creer_graphique(
    "Mémoire (Ko)",
    "Mémoire moyenne utilisée",
    "Mémoire (Ko)",
    "memoire.png"
)

creer_graphique(
    "Points visités",
    "Nombre moyen de points visités",
    "Points visités",
    "points_visites.png"
)

# =====================================
# 4. FIN
# =====================================

print("\n================================")
print("LES 4 GRAPHIQUES ONT ETE CREES !")
print("================================")
print("Dossier :", dossier)
