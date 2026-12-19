# 🚚 Optimisation des tournées de livraison par les algorithmes de recherche

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas)
![Status](https://img.shields.io/badge/Status-Implementation%20completed-success)

## 📌 Présentation du projet

Ce projet consiste à développer un système intelligent d'aide à l'optimisation des tournées de livraison dans la ville de **Béni Mellal**, en utilisant plusieurs algorithmes de recherche en intelligence artificielle.

L'objectif est de comparer différentes méthodes de recherche afin d'étudier leurs performances en matière de distance parcourue, de temps d'exécution, de mémoire utilisée et de nombre de points visités.

Une application interactive développée avec **Streamlit** permet de visualiser les données, d'explorer les résultats et de comparer les algorithmes.

## 🎯 Objectifs

- Modéliser le réseau de livraison sous forme de graphe.
- Préparer et analyser les données géographiques des clients.
- Calculer les distances entre les différents points.
- Implémenter plusieurs algorithmes de recherche.
- Comparer les performances des algorithmes.
- Visualiser les itinéraires et les résultats dans un dashboard interactif.
- Étudier la capacité des véhicules par rapport à la demande totale.

## 🧠 Algorithmes implémentés

Cinq algorithmes de recherche sont étudiés :

| Algorithme | Description |
|---|---|
| BFS | Recherche en largeur, explore les voisins niveau par niveau. |
| DFS | Recherche en profondeur, explore un chemin avant de revenir en arrière. |
| Greedy Best-First Search | Choisit le prochain sommet selon l'heuristique. |
| A* | Combine le coût parcouru et une estimation du coût restant. |
| Dijkstra | Recherche le chemin de distance minimale dans un graphe pondéré. |

Les algorithmes sont comparés selon les critères suivants :

- Distance du chemin (km).
- Temps d'exécution (ms).
- Mémoire utilisée (Ko).
- Nombre de points visités.

## 📊 Données utilisées

Le projet utilise un jeu de données de livraison associé à la ville de Béni Mellal.

| Élément | Valeur |
|---|---:|
| Nombre de clients | 20 |
| Nombre de véhicules | 3 |
| Demande totale | 241 kg |
| Capacité d'un véhicule | 100 kg |
| Capacité totale | 300 kg |
| Capacité restante | 59 kg |

Les coordonnées géographiques des clients et du dépôt sont utilisées pour construire le graphe et calculer les distances.

## 🏗️ Architecture du projet

```mermaid
flowchart TD
    A["Données des clients"] --> B["Préparation et analyse des données"]
    B --> C["Matrice des distances"]
    C --> D["Construction du graphe"]
    D --> E["Algorithmes de recherche"]
    E --> F["Comparaison des performances"]
    F --> G["Visualisation des résultats"]
    G --> H["Dashboard Streamlit"]
```

## ✨ Fonctionnalités de l'application

Le dashboard Streamlit contient les pages suivantes :

1. **Vue générale** : présentation des indicateurs principaux du projet.
2. **Performances** : visualisation et analyse des performances.
3. **Gestion des véhicules** : consultation des véhicules et de leurs capacités.
4. **Gestion des clients** : consultation des informations des clients.
5. **Cartographie** : visualisation géographique des tournées.
6. **Algorithmes de recherche** :
   - Sélection d'un algorithme.
   - Choix d'une destination.
   - Affichage du chemin calculé.
   - Affichage des indicateurs de performance.
   - Comparaison des cinq algorithmes.
   - Visualisation des résultats sous forme de graphiques.
   - Exportation des résultats au format CSV.

## 🛠️ Technologies utilisées

- **Python** : langage principal.
- **Pandas** : manipulation et analyse des données.
- **NumPy** : calcul numérique.
- **Streamlit** : développement de l'application interactive.
- **Plotly** : création des graphiques.
- **Folium** : visualisation cartographique.
- **GeoJSON** : représentation des données géographiques.
- **Git et GitHub** : gestion des versions du projet.

## 📁 Structure du projet

```text
Optimisation_Livraison/
│
├── app.py
├── page_algorithmes.py
├── recherche_algorithmes.py
├── comparaison.py
├── graph.py
├── distance_matrix.py
├── optimisation.py
├── visualisation.py
├── analyse_resultats.py
├── graphiques_comparaison.py
├── config.py
│
├── analyse_dataset.ipynb
├── prepare_data.ipynb
│
├── test_algorithmes.py
├── test_tous_clients.py
├── verifier_donnees.py
│
├── data/
│   ├── clients.csv
│   ├── clients.geojson
│   ├── distance_matrix.csv
│   ├── duration_matrix.csv
│   ├── tournees.csv
│   ├── comparaison_algorithmes.csv
│   ├── synthese_algorithmes.csv
│   ├── ecarts_distance.csv
│   ├── etablissements.csv
│   ├── tests_tous_clients.csv
│   └── graphiques/
│
├── carte_tournees.html
├── requirements.txt
└── README.md
```

## ⚙️ Installation

### 1. Cloner le dépôt

```bash
git clone https://github.com/elaouaninohaila-afk/smart-delivery-optimization.git
cd smart-delivery-optimization
```

### 2. Créer un environnement virtuel

```bash
python -m venv venv
```

### 3. Activer l'environnement virtuel

Sous Windows PowerShell :

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Installer les dépendances

```bash
pip install -r requirements.txt
```

## 🚀 Exécution du projet

Pour lancer le dashboard :

```bash
python -m streamlit run app.py
```

L'application sera accessible à l'adresse :

http://localhost:8501

## 🧪 Tests et validation

Plusieurs scripts permettent de vérifier le fonctionnement du projet.

### Vérifier la syntaxe des fichiers Python

```bash
python -m py_compile app.py page_algorithmes.py recherche_algorithmes.py comparaison.py graph.py distance_matrix.py optimisation.py visualisation.py analyse_resultats.py graphiques_comparaison.py config.py test_algorithmes.py test_tous_clients.py verifier_donnees.py
```

### Tester les algorithmes

```bash
python test_algorithmes.py
```

### Tester tous les clients

```bash
python test_tous_clients.py
```

Ce test évalue les cinq algorithmes pour les 20 destinations, soit **100 tests**.

### Vérifier les données et les capacités

```bash
python verifier_donnees.py
```

Les tests réalisés ont été exécutés avec succès.

## 📈 Résultats et comparaison

Les résultats obtenus pour la destination C10 sont présentés ci-dessous :

| Algorithme | Distance (km) |
|---|---:|
| BFS | 1.7390 |
| DFS | 2.5882 |
| Greedy | 1.7103 |
| A* | 1.7081 |
| Dijkstra | 1.7081 |

Dans cette expérience, A* et Dijkstra obtiennent la même distance minimale parmi les résultats observés. DFS produit un chemin plus long.

Les résultats dépendent de la structure du graphe et des données utilisées. Les temps d'exécution et la mémoire sont également mesurés afin de compléter la comparaison.

## 🔮 Perspectives d'amélioration

- Utiliser des données routières réelles pour améliorer la représentation du réseau.
- Intégrer les contraintes de circulation et les temps de trajet.
- Améliorer l'affectation des clients aux véhicules.
- Étudier des méthodes d'optimisation adaptées au problème de tournées de véhicules (VRP).
- Ajouter des fonctionnalités de suivi et de mise à jour des tournées.

## 👥 Équipe du projet

**Étudiantes :**
- Elaouani Nouhaila
- Baalla Kaoutar
- Kartitou Aya

**Établissement :** École Supérieure de Technologie de Béni Mellal (EST Béni Mellal).

**Sujet :** Optimisation des tournées de livraison par les algorithmes de recherche.

**Année universitaire :** 2026.
