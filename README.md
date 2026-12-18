# 🚚 Smart Delivery – Intelligent Route Optimization

## 📌 Présentation du projet

**Smart Delivery** est un projet académique qui vise à optimiser les tournées de livraison à Béni Mellal en utilisant des techniques d'intelligence artificielle et d'optimisation combinatoire.

L'objectif est de proposer des itinéraires efficaces pour plusieurs véhicules afin de réduire les distances parcourues et de respecter les capacités de transport.

Le projet utilise des données géographiques issues d'OpenStreetMap et des algorithmes d'optimisation pour organiser automatiquement les livraisons.

## 🎯 Objectifs du projet

- Collecter des données géographiques réelles à partir d'OpenStreetMap.
- Identifier différents établissements pouvant représenter des points de livraison.
- Construire une matrice des distances et des durées routières.
- Répartir les clients entre plusieurs véhicules.
- Optimiser les tournées de livraison.
- Visualiser les itinéraires sur une carte interactive.
- Analyser les performances à travers un tableau de bord dynamique.

## 🛠️ Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Langage de programmation |
| Pandas | Manipulation des données |
| NumPy | Calcul numérique |
| OpenStreetMap | Données géographiques |
| OSRM | Calcul des distances routières |
| OR-Tools | Optimisation des tournées |
| Folium | Cartographie interactive |
| Streamlit | Développement du dashboard |
| Plotly | Visualisation des données |
| Git & GitHub | Gestion du code source |

## 🧠 Méthodologie

Le projet est organisé en plusieurs étapes :

### 1. Collecte des données
Extraction des établissements de Béni Mellal à partir d'OpenStreetMap.

### 2. Préparation des données
Nettoyage, sélection des points de livraison et création du dataset des clients.

### 3. Calcul des distances
Utilisation de OSRM pour construire les matrices des distances et des durées routières.

### 4. Optimisation des tournées
Utilisation de Google OR-Tools pour résoudre un problème de tournées de véhicules avec contraintes de capacité (CVRP).

### 5. Visualisation
Affichage des itinéraires et des points de livraison sur une carte interactive avec Folium.

### 6. Tableau de bord
Création d'une interface interactive avec Streamlit pour analyser les résultats et filtrer les tournées par véhicule.

## 📂 Structure du projet

```text
smart-delivery-optimization/
│
├── app.py
├── config.py
├── distance_matrix.py
├── optimisation.py
├── visualisation.py
├── verifier_donnees.py
│
├── data/
│   ├── clients.csv
│   ├── etablissements.csv
│   ├── distance_matrix.csv
│   └── duration_matrix.csv
│
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation et exécution

### 1. Cloner le dépôt

```bash
git clone https://github.com/elaouaninohaila-afk/smart-delivery-optimization.git
```

### 2. Accéder au dossier

```bash
cd smart-delivery-optimization
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

### 4. Exécuter le tableau de bord

```bash
streamlit run app.py
```

L'application sera accessible depuis le navigateur à l'adresse locale indiquée par Streamlit.

## 📊 Fonctionnalités du dashboard

- Vue générale des résultats.
- Analyse des performances des véhicules.
- Gestion des véhicules et de leurs capacités.
- Recherche et filtrage des clients.
- Cartographie interactive des tournées.
- Filtrage des itinéraires par véhicule (V1, V2, V3).

## 📍 Zone géographique

**Béni Mellal – Maroc**

## 📌 Hypothèses expérimentales

Certaines données utilisées dans ce projet sont simulées ou définies pour les besoins de l'expérimentation :

- Les demandes des clients sont générées artificiellement.
- Les capacités des véhicules sont des hypothèses de travail.
- Le dépôt est un point de référence provisoire.

Les établissements géographiques proviennent d'OpenStreetMap et ne représentent pas nécessairement des clients réels.

## 👩‍💻 Projet académique

**Thème :** Optimisation intelligente des tournées de livraison.

**Domaine :** Intelligence artificielle, Data Science et Recherche opérationnelle.

**Année :** 2026

---

⭐ *Smart Delivery – Making delivery routes smarter and more efficient.*
