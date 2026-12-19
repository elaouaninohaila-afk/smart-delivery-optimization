
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
import streamlit.components.v1 as components
import folium
import requests

from config import NOMBRE_VEHICULES, CAPACITE_VEHICULE
from page_algorithmes import afficher_page_algorithmes

# =====================================================
# 1. CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Smart Delivery | Pro",
    page_icon="🚚",
    layout="wide",
    initial_sidebar_state="expanded"
)

DARK = "#183B35"
GREEN = "#6E9F8A"
GOLD = "#D6A96C"
BG = "#F4F6F2"
TEXT = "#253B35"
MUTED = "#82918A"

COLORS = ["#183B35", "#6E9F8A", "#D6A96C", "#A8BDAF"]

# =====================================================
# 2. DESIGN CSS
# =====================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #F4F6F2;
    color: #253B35;
}

.block-container {
    max-width: 1500px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: #183B35;
}

[data-testid="stSidebar"] * {
    color: white;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 8px 10px;
    border-radius: 9px;
}

[data-testid="stSidebar"] hr {
    border-color: #49665E;
}

.hero {
    background: linear-gradient(120deg, #183B35, #315E50);
    padding: 35px;
    border-radius: 22px;
    color: white;
    margin-bottom: 25px;
    box-shadow: 0 10px 30px rgba(24,59,53,0.12);
}

.hero-tag {
    color: #D6A96C;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 3px;
}

.hero h1 {
    color: white;
    font-size: 32px;
    font-weight: 800;
    margin: 12px 0;
}

.hero p {
    color: #DCE8E1;
    font-size: 14px;
    margin-bottom: 0;
}

.section-title {
    font-size: 21px;
    font-weight: 800;
    color: #183B35;
    margin-top: 18px;
    margin-bottom: 14px;
}

.section-subtitle {
    color: #82918A;
    font-size: 13px;
    margin-top: -10px;
    margin-bottom: 20px;
}

.kpi-card {
    background: white;
    border: 1px solid #E6EBE6;
    border-radius: 17px;
    padding: 20px;
    min-height: 135px;
    box-shadow: 0 5px 18px rgba(24,59,53,0.04);
    transition: all 0.2s ease;
}

.kpi-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 10px 25px rgba(24,59,53,0.10);
}

.kpi-label {
    font-size: 12px;
    color: #82918A;
    font-weight: 700;
    letter-spacing: 0.5px;
}

.kpi-value {
    font-size: 29px;
    color: #183B35;
    font-weight: 800;
    margin-top: 12px;
}

.kpi-description {
    color: #9AA69F;
    font-size: 11px;
    margin-top: 5px;
}

.panel {
    background: white;
    border: 1px solid #E6EBE6;
    border-radius: 17px;
    padding: 20px;
}

div[data-testid="stTabs"] button {
    font-weight: 600;
    color: #183B35;
}

.stButton button,
.stDownloadButton button {
    background: #183B35;
    color: white;
    border-radius: 10px;
    border: none;
    font-weight: 600;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background: #315E50;
    color: white;
}

div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E6EBE6;
    padding: 15px;
    border-radius: 14px;
}

div[data-testid="stDataFrame"] {
    border-radius: 12px;
}
/* Texte visible dans le filtre */
[data-testid="stSelectbox"] div[data-baseweb="select"] {
    background-color: white !important;
}

[data-testid="stSelectbox"] div[data-baseweb="select"] * {
    color: #000000 !important;
}

[data-testid="stSelectbox"] svg {
    fill: #000000 !important;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# =====================================================
# 3. CHARGEMENT DES DONNEES
# =====================================================

@st.cache_data
def charger_donnees():
    clients = pd.read_csv("data/clients.csv")
    tournees = pd.read_csv("data/tournees.csv")
    distances = pd.read_csv("data/distance_matrix.csv", index_col=0)

    return clients, tournees, distances


try:
    clients, tournees, distances = charger_donnees()

except Exception as erreur:
    st.error(f"Erreur de chargement : {erreur}")
    st.info(
        "Vérifie les fichiers CSV dans le dossier data "
        "et exécute les programmes de préparation."
    )
    st.stop()

# Vérification des colonnes
colonnes_clients = {
    "client_id", "name", "category",
    "latitude", "longitude", "demand"
}

colonnes_tournees = {
    "vehicle", "position", "point_id"
}

if not colonnes_clients.issubset(clients.columns):
    st.error("Le fichier clients.csv ne contient pas toutes les colonnes nécessaires.")
    st.stop()

if not colonnes_tournees.issubset(tournees.columns):
    st.error("Le fichier tournees.csv ne contient pas les colonnes nécessaires.")
    st.stop()

# =====================================================
# 4. CALCUL DES RESULTATS
# =====================================================

resultats = []

for i in range(NOMBRE_VEHICULES):

    vehicule = f"V{i+1}"

    route = tournees[
        tournees["vehicle"].astype(str) == vehicule
    ].sort_values("position")

    points = route["point_id"].astype(str).tolist()

    distance = 0

    for j in range(len(points) - 1):
        origine = points[j]
        destination = points[j+1]

        distance += distances.loc[origine, destination]

    clients_visites = [p for p in points if p != "D"]

    demande = clients[
        clients["client_id"].astype(str).isin(clients_visites)
    ]["demand"].sum()

    resultats.append({
        "Véhicule": vehicule,
        "Clients": len(clients_visites),
        "Demande (kg)": int(demande),
        "Distance (km)": round(distance, 2),
        "Tournée": " → ".join(points)
    })

df_resultats = pd.DataFrame(resultats)

# =====================================================
# 5. SIDEBAR ET NAVIGATION
# =====================================================

with st.sidebar:

    st.markdown("# 🚚 SMART")
    st.markdown("## DELIVERY")
    st.caption("INTELLIGENT LOGISTICS PLATFORM")

    st.divider()

    st.markdown("### NAVIGATION")

    page = st.radio(
        "Choisir une page",
        [
            "Vue générale",
            "Performances",
            "Gestion des véhicules",
            "Gestion des clients",
            "Cartographie",
            "Algorithmes de recherche"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### FILTRES")

    choix_vehicule = st.selectbox(
        "Véhicule",
        ["Tous"] + df_resultats["Véhicule"].tolist()
    )

    st.divider()

    st.markdown("### CONFIGURATION")
    st.write("📍 Béni Mellal")
    st.write(f"🚚 {NOMBRE_VEHICULES} véhicules")
    st.write(f"📦 {CAPACITE_VEHICULE} kg / véhicule")

    st.divider()

    if st.button("🔄 Actualiser les données", use_container_width=True):
        st.cache_data.clear()
        st.rerun()

    st.caption("SMART DELIVERY • 2026")

# =====================================================
# 6. FILTRE GLOBAL
# =====================================================

if choix_vehicule == "Tous":
    resultats_filtres = df_resultats.copy()
else:
    resultats_filtres = df_resultats[
        df_resultats["Véhicule"] == choix_vehicule
    ].copy()

distance_totale = resultats_filtres["Distance (km)"].sum()
demande_totale = resultats_filtres["Demande (kg)"].sum()
nombre_clients = resultats_filtres["Clients"].sum()

# =====================================================
# 7. FONCTIONS DESIGN
# =====================================================

def afficher_titre(titre, description):
    st.markdown(
        f'<div class="section-title">{titre}</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f'<div class="section-subtitle">{description}</div>',
        unsafe_allow_html=True
    )


def afficher_kpi(colonne, titre, valeur, description):
    colonne.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">{titre}</div>
        <div class="kpi-value">{valeur}</div>
        <div class="kpi-description">{description}</div>
    </div>
    """, unsafe_allow_html=True)


def configurer_graphique(fig):
    fig.update_layout(
        paper_bgcolor="white",
        plot_bgcolor="white",
        font=dict(
            family="DM Sans",
            color=TEXT
        ),
        margin=dict(l=20, r=20, t=60, b=30),
        legend_title_text=""
    )

    return fig


# =====================================================
# 8. HEADER
# =====================================================

st.markdown("""
<div class="hero">
    <div class="hero-tag">SMART LOGISTICS PLATFORM</div>
    <h1>Delivery Intelligence Dashboard</h1>
    <p>
        Gérez vos clients, analysez les performances
        et visualisez vos tournées de livraison à Béni Mellal.
    </p>
</div>
""", unsafe_allow_html=True)

# =====================================================
# 9. PAGE : VUE GENERALE
# =====================================================

if page == "Vue générale":

    afficher_titre(
        "Vue générale",
        "Vue synthétique de votre activité logistique."
    )

    c1, c2, c3, c4 = st.columns(4)

    afficher_kpi(
        c1, "CLIENTS VISITES",
        nombre_clients, "Clients de la sélection"
    )

    afficher_kpi(
        c2, "VEHICULES",
        len(resultats_filtres), "Véhicules sélectionnés"
    )

    afficher_kpi(
        c3, "DEMANDE TOTALE",
        f"{demande_totale} kg", "Marchandises à livrer"
    )

    afficher_kpi(
        c4, "DISTANCE TOTALE",
        f"{distance_totale:.2f} km", "Distance routière"
    )

    st.write("")

    col1, col2 = st.columns([1.5, 1])

    with col1:

        afficher_titre(
            "Distances par véhicule",
            "Comparaison des distances parcourues."
        )

        fig = px.bar(
            resultats_filtres,
            x="Véhicule",
            y="Distance (km)",
            color="Véhicule",
            text="Distance (km)",
            color_discrete_sequence=COLORS
        )

        fig.update_traces(
            textposition="outside",
            marker_line_width=0
        )

        fig = configurer_graphique(fig)

        st.plotly_chart(fig, use_container_width=True)

    with col2:

        afficher_titre(
            "Répartition des demandes",
            "Part de chaque véhicule dans la demande totale."
        )

        if demande_totale > 0:

            fig2 = px.pie(
                resultats_filtres,
                names="Véhicule",
                values="Demande (kg)",
                hole=0.65,
                color_discrete_sequence=COLORS
            )

            fig2.update_traces(
                textposition="inside",
                textinfo="percent+label"
            )

            fig2 = configurer_graphique(fig2)

            st.plotly_chart(fig2, use_container_width=True)

        else:
            st.info("Aucune demande à afficher.")

    afficher_titre(
        "Résumé de la flotte",
        "Résultats détaillés de chaque véhicule."
    )

    st.dataframe(
        resultats_filtres[
            ["Véhicule", "Clients", "Demande (kg)", "Distance (km)"]
        ],
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "⬇️ Télécharger le résumé CSV",
        resultats_filtres.to_csv(index=False).encode("utf-8-sig"),
        file_name="resume_tournees.csv",
        mime="text/csv"
    )

# =====================================================
# 10. PAGE : PERFORMANCES
# =====================================================

elif page == "Performances":

    afficher_titre(
        "Analyse des performances",
        "Analysez les distances et la répartition des livraisons."
    )

    fig = px.bar(
        resultats_filtres,
        x="Véhicule",
        y="Distance (km)",
        color="Véhicule",
        text="Distance (km)",
        color_discrete_sequence=COLORS,
        title="Distance parcourue par véhicule"
    )

    fig.update_traces(textposition="outside")
    fig = configurer_graphique(fig)

    st.plotly_chart(fig, use_container_width=True)

    fig2 = px.scatter(
        resultats_filtres,
        x="Distance (km)",
        y="Demande (kg)",
        size="Clients",
        color="Véhicule",
        hover_name="Véhicule",
        color_discrete_sequence=COLORS,
        title="Relation entre distance et demande"
    )

    fig2 = configurer_graphique(fig2)

    st.plotly_chart(fig2, use_container_width=True)

    st.dataframe(
        resultats_filtres,
        use_container_width=True,
        hide_index=True
    )

# =====================================================
# 11. PAGE : VEHICULES
# =====================================================

elif page == "Gestion des véhicules":

    afficher_titre(
        "Gestion de la flotte",
        "Consultez les informations et les capacités des véhicules."
    )

    for _, ligne in resultats_filtres.iterrows():

        vehicule = ligne["Véhicule"]
        demande = int(ligne["Demande (kg)"])
        distance = ligne["Distance (km)"]
        nb_clients = int(ligne["Clients"])

        with st.container(border=True):

            st.markdown(f"### 🚚 {vehicule}")

            c1, c2, c3 = st.columns(3)

            c1.metric("Clients", nb_clients)
            c2.metric("Demande", f"{demande} kg")
            c3.metric("Distance", f"{distance} km")

            taux = demande / CAPACITE_VEHICULE if CAPACITE_VEHICULE else 0

            st.write("**Utilisation de la capacité**")

            st.progress(min(taux, 1.0))

            st.caption(
                f"{demande} kg sur {CAPACITE_VEHICULE} kg "
                f"({taux * 100:.1f} %)"
            )

            if demande > CAPACITE_VEHICULE:
                st.error("Capacité dépassée.")
            else:
                st.success("Capacité respectée.")

            st.write("**Ordre de livraison**")
            st.info(ligne["Tournée"])

# =====================================================
# 12. PAGE : CLIENTS
# =====================================================

elif page == "Gestion des clients":

    afficher_titre(
        "Gestion des clients",
        "Recherchez, filtrez et consultez les points de livraison."
    )

    col1, col2 = st.columns(2)

    with col1:
        recherche = st.text_input(
            "🔎 Rechercher par nom ou identifiant"
        )

    with col2:
        categories = ["Toutes"] + sorted(
            clients["category"].dropna().astype(str).unique().tolist()
        )

        categorie = st.selectbox(
            "Catégorie",
            categories
        )

    clients_filtres = clients.copy()

    if recherche:
        masque = (
            clients_filtres["name"].astype(str).str.contains(
                recherche, case=False, na=False
            )
            |
            clients_filtres["client_id"].astype(str).str.contains(
                recherche, case=False, na=False
            )
        )

        clients_filtres = clients_filtres[masque]

    if categorie != "Toutes":
        clients_filtres = clients_filtres[
            clients_filtres["category"] == categorie
        ]

    st.write(f"**{len(clients_filtres)} résultat(s)**")

    st.dataframe(
        clients_filtres,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "⬇️ Télécharger les clients",
        clients_filtres.to_csv(index=False).encode("utf-8-sig"),
        file_name="clients_filtres.csv",
        mime="text/csv"
    )

    afficher_titre(
        "Répartition par catégorie",
        "Nombre de clients dans chaque catégorie."
    )

    repartition = (
        clients["category"]
        .value_counts()
        .reset_index()
    )

    repartition.columns = ["Catégorie", "Nombre"]

    fig = px.bar(
        repartition,
        x="Catégorie",
        y="Nombre",
        color_discrete_sequence=[GREEN],
        text="Nombre"
    )

    fig.update_traces(textposition="outside")
    fig = configurer_graphique(fig)

    st.plotly_chart(fig, use_container_width=True)

# =====================================================
# 13. PAGE : CARTOGRAPHIE
# =====================================================

elif page == "Cartographie":

    afficher_titre(
        "Cartographie des tournées",
        "Visualisez toutes les tournées ou isolez un véhicule."
    )

    # Coordonnées du dépôt définies dans config.py
    from config import DEPOT

    # Associer chaque identifiant client à ses coordonnées
    clients_carte = clients.copy()
    clients_carte["client_id"] = clients_carte["client_id"].astype(str)

    coordonnees = {
        "D": [DEPOT["latitude"], DEPOT["longitude"]]
    }

    for _, client in clients_carte.iterrows():
        coordonnees[str(client["client_id"])] = [
            float(client["latitude"]),
            float(client["longitude"])
        ]

    # Appliquer le filtre global du véhicule
    if choix_vehicule == "Tous":
        tournees_carte = tournees.copy()
        st.info("Affichage de toutes les tournées : V1, V2 et V3.")
    else:
        tournees_carte = tournees[
            tournees["vehicle"].astype(str) == choix_vehicule
        ].copy()
        st.success(f"Véhicule sélectionné : {choix_vehicule}")

    # Créer une carte directement selon le filtre sélectionné
    carte = folium.Map(
        location=[
            DEPOT["latitude"],
            DEPOT["longitude"]
        ],
        zoom_start=14,
        tiles=None
    )

    # Fond de carte alternatif au serveur OpenStreetMap standard
    folium.TileLayer(
        tiles="https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
        attr="Esri",
        name="Esri World Street Map"
    ).add_to(carte)

    # Marqueur du dépôt
    folium.Marker(
        location=coordonnees["D"],
        popup="Dépôt principal",
        tooltip="Dépôt",
        icon=folium.Icon(color="red", icon="home", prefix="fa")
    ).add_to(carte)

    couleurs_vehicules = {
        "V1": "blue",
        "V2": "green",
        "V3": "orange"
    }

    # Afficher uniquement les clients appartenant aux tournées visibles
    points_a_afficher = set(
        tournees_carte["point_id"].astype(str).tolist()
    )
    points_a_afficher.discard("D")

    for _, client in clients_carte.iterrows():
        client_id = str(client["client_id"])

        if client_id in points_a_afficher:
            folium.Marker(
                location=coordonnees[client_id],
                popup=(
                    f"<b>{client['name']}</b><br>"
                    f"Catégorie : {client['category']}<br>"
                    f"Demande : {client['demand']} kg"
                ),
                tooltip=str(client["name"]),
                icon=folium.Icon(
                    color="cadetblue",
                    icon="shopping-cart",
                    prefix="fa"
                )
            ).add_to(carte)

    # Tracer chaque tournée affichée
    erreurs_osrm = []

    for vehicule in tournees_carte["vehicle"].astype(str).unique():

        route = tournees_carte[
            tournees_carte["vehicle"].astype(str) == vehicule
        ].sort_values("position")

        points = route["point_id"].astype(str).tolist()

        # S'assurer que le trajet commence et termine au dépôt
        if not points or points[0] != "D":
            points.insert(0, "D")
        if points[-1] != "D":
            points.append("D")

        # Retirer les identifiants qui ne possèdent pas de coordonnées
        points_valides = [point for point in points if point in coordonnees]

        if len(points_valides) < 2:
            continue

        locations = [coordonnees[point] for point in points_valides]
        couleur = couleurs_vehicules.get(vehicule, "gray")

        # Demander à OSRM le tracé routier du véhicule sélectionné
        coordonnees_osrm = ";".join(
            f"{longitude},{latitude}"
            for latitude, longitude in locations
        )

        try:
            url_osrm = (
                "https://router.project-osrm.org/route/v1/driving/"
                + coordonnees_osrm
            )
            reponse = requests.get(
                url_osrm,
                params={"overview": "full", "geometries": "geojson"},
                timeout=20
            )
            reponse.raise_for_status()
            donnees_osrm = reponse.json()

            if donnees_osrm.get("code") != "Ok" or not donnees_osrm.get("routes"):
                raise ValueError("Tracé routier indisponible")

            # OSRM renvoie les coordonnées dans l'ordre longitude, latitude
            geometrie = donnees_osrm["routes"][0]["geometry"]["coordinates"]
            ligne = [[latitude, longitude] for longitude, latitude in geometrie]

            folium.PolyLine(
                locations=ligne,
                color=couleur,
                weight=5,
                opacity=0.85,
                tooltip=f"Tournée {vehicule} — itinéraire routier"
            ).add_to(carte)

        except Exception:
            # Solution de secours : relier les points par segments directs
            erreurs_osrm.append(vehicule)

            folium.PolyLine(
                locations=locations,
                color=couleur,
                weight=4,
                opacity=0.8,
                dash_array="8, 8",
                tooltip=f"Tournée {vehicule} — liaison directe (OSRM indisponible)"
            ).add_to(carte)

        # Numéroter les étapes de livraison
        numero_etape = 0
        for point in points_valides:
            if point == "D":
                continue

            numero_etape += 1
            latitude, longitude = coordonnees[point]

            folium.Marker(
                location=[latitude, longitude],
                tooltip=f"{vehicule} — Étape {numero_etape}",
                icon=folium.DivIcon(
                    html=f"""
                    <div style="
                        background:{couleur};
                        color:white;
                        border-radius:50%;
                        width:24px;
                        height:24px;
                        text-align:center;
                        line-height:24px;
                        font-weight:bold;
                        border:2px solid white;
                        box-shadow:0 1px 4px rgba(0,0,0,.35);
                    ">{numero_etape}</div>
                    """
                )
            ).add_to(carte)

    folium.LayerControl().add_to(carte)

    # Ajuster automatiquement la carte à la zone des points affichés
    bornes = [coordonnees["D"]]
    bornes.extend(
        coordonnees[point]
        for point in points_a_afficher
        if point in coordonnees
    )
    if len(bornes) > 1:
        carte.fit_bounds(bornes)

    # Légende
    if choix_vehicule == "Tous":
        elements_legende = [
            ("V1", "blue"),
            ("V2", "green"),
            ("V3", "orange")
        ]
    else:
        elements_legende = [
            (choix_vehicule, couleurs_vehicules.get(choix_vehicule, "gray"))
        ]

    legende_html = """
    <div style="
        background:white;
        padding:12px 16px;
        border-radius:10px;
        border:1px solid #E6EBE6;
        margin-bottom:12px;
        display:flex;
        gap:22px;
        flex-wrap:wrap;
        color:#253B35;
        font-size:13px;
    ">
    <b>Légende :</b>
    """

    for nom, couleur in elements_legende:
        legende_html += (
            f'<span><span style="color:{couleur};">●</span> {nom}</span>'
        )

    legende_html += '<span>🔴 Dépôt</span></div>'
    st.markdown(legende_html, unsafe_allow_html=True)

    components.html(
        carte.get_root().render(),
        height=700,
        scrolling=True
    )

    if erreurs_osrm:
        st.warning(
            "Le tracé routier OSRM n'a pas répondu pour "
            + ", ".join(erreurs_osrm)
            + ". Les segments en pointillés représentent des liaisons directes "
              "de secours et non des routes réelles."
        )

    st.caption(
        "La carte affiche uniquement les clients et les tournées correspondant "
        "au filtre sélectionné."
    )

elif page == "Algorithmes de recherche":

    afficher_page_algorithmes(clients)

# =====================================================
# 15. FOOTER
# =====================================================

st.divider()

st.markdown("""
<div style="text-align:center; padding:15px; color:#82918A;">
    <b style="color:#183B35;">SMART DELIVERY</b>
    <br>
    Intelligent Route Optimization • Béni Mellal
    <br>
    Projet académique — 2026
</div>

""", unsafe_allow_html=True)
