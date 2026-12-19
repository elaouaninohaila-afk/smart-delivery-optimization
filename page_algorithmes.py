
import streamlit as st
import textwrap
import pandas as pd
import folium
import streamlit.components.v1 as components

from graph import construire_graphe
from comparaison import (
    dijkstra,
    mesurer_algorithme,
    charger_coordonnees
)
from recherche_algorithmes import (
    bfs,
    dfs,
    greedy,
    astar
)


# =====================================================
# 1. CONFIGURATION ET CHARGEMENT
# =====================================================

@st.cache_resource
def charger_graphe():
    return construire_graphe(k=4)


@st.cache_data
def charger_gps():
    return charger_coordonnees()


# =====================================================
# 2. DEFINITION DES ALGORITHMES
# =====================================================

def obtenir_algorithmes(coordonnees):

    return {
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


# =====================================================
# 3. FONCTION PRINCIPALE DE LA PAGE
# =====================================================

def afficher_page_algorithmes(clients):

    html_hero = textwrap.dedent("""
        <div class="hero">
            <div class="hero-tag">INTELLIGENT ROUTE OPTIMIZATION</div>
            <h1 style="color:white; margin:12px 0;">
                Algorithmes de recherche
            </h1>
            <p style="color:#DCE8E1;">
                Comparez les méthodes de recherche de chemin
                entre le dépôt et les clients de Béni Mellal.
            </p>
        </div>
    """).strip()

    st.markdown(
        html_hero,
        unsafe_allow_html=True
    )

    try:
        graphe = charger_graphe()
        coordonnees = charger_gps()
        algorithmes = obtenir_algorithmes(coordonnees)

    except Exception as erreur:
        st.error(f"Erreur de chargement : {erreur}")
        return

    # Vérifier les points disponibles
    destinations = sorted(
        [p for p in graphe.keys() if p != "D"],
        key=lambda x: int(x[1:]) if x.startswith("C") else x
    )

    if "D" not in graphe:
        st.error("Le dépôt D est absent du graphe.")
        return

    # =================================================
    # 4. PARAMETRES DE RECHERCHE
    # =================================================

    st.markdown("## Configuration de la recherche")

    col1, col2 = st.columns(2)

    with col1:
        depart = st.selectbox(
            "Point de départ",
            ["D"],
            help="D représente le dépôt principal."
        )

    with col2:
        arrivee = st.selectbox(
            "Destination",
            destinations,
            index=0
        )

    nom_algorithme = st.selectbox(
        "Choisir un algorithme",
        list(algorithmes.keys())
    )

    descriptions = {
        "BFS": "Recherche en largeur : explore les voisins niveau par niveau.",
        "DFS": "Recherche en profondeur : explore une branche avant les autres.",
        "Greedy": "Recherche gloutonne : privilégie le point estimé le plus proche de l'arrivée.",
        "A*": "Combine le coût parcouru et une estimation de la distance restante.",
        "Dijkstra": "Recherche le chemin de distance minimale dans le graphe pondéré."
    }

    st.info(descriptions[nom_algorithme])

    # =================================================
    # 5. EXECUTION DE LA RECHERCHE
    # =================================================

    if st.button(
        "Lancer la recherche",
        type="primary",
        use_container_width=True
    ):

        fonction = algorithmes[nom_algorithme]

        resultat = mesurer_algorithme(
            fonction,
            graphe,
            depart,
            arrivee
        )

        st.session_state["resultat_recherche"] = resultat
        st.session_state["algorithme_selectionne"] = nom_algorithme
        st.session_state["destination_selectionnee"] = arrivee

    # =================================================
    # 6. AFFICHAGE DES RESULTATS
    # =================================================

    if "resultat_recherche" in st.session_state:

        resultat = st.session_state["resultat_recherche"]

        nom = st.session_state["algorithme_selectionne"]

        destination = st.session_state["destination_selectionnee"]

        st.divider()

        st.markdown("## Résultat de la recherche")

        st.success(
            f"Recherche effectuée avec {nom} : D → {destination}"
        )

        c1, c2, c3, c4 = st.columns(4)

        c1.metric(
            "Distance",
            f"{resultat['Distance (km)']} km"
            if resultat["Distance (km)"] is not None
            else "Indisponible"
        )

        c2.metric(
            "Temps",
            f"{resultat['Temps (ms)']} ms"
        )

        c3.metric(
            "Mémoire",
            f"{resultat['Mémoire (Ko)']} Ko"
        )

        c4.metric(
            "Points visités",
            resultat["Points visités"]
        )

        st.markdown("### Chemin trouvé")

        st.code(resultat["Chemin"], language="text")

        # =============================================
        # 7. CARTE DU CHEMIN
        # =============================================

        st.markdown("## Visualisation cartographique")

        chemin = resultat["Chemin"]

        if chemin == "Aucun chemin":

            st.warning("Aucun chemin n'a été trouvé.")

        else:

            points = chemin.split(" -> ")

            positions = [
                coordonnees[p]
                for p in points
                if p in coordonnees
            ]

            carte = folium.Map(
                location=positions[0],
                zoom_start=14,
                tiles="OpenStreetMap"
            )

            # Ligne du chemin
            folium.PolyLine(
                positions,
                color="#183B35",
                weight=5,
                opacity=0.85,
                tooltip=f"Chemin {nom}"
            ).add_to(carte)

            # Marqueurs des points
            for i, point in enumerate(points):

                if point not in coordonnees:
                    continue

                if point == "D":
                    couleur = "red"
                    icone = "home"
                    texte = "Dépôt"

                elif point == destination:
                    couleur = "green"
                    icone = "flag"
                    texte = "Destination"

                else:
                    couleur = "blue"
                    icone = "info-sign"
                    texte = f"Étape {i}"

                folium.Marker(
                    location=coordonnees[point],
                    popup=f"{texte} : {point}",
                    tooltip=point,
                    icon=folium.Icon(
                        color=couleur,
                        icon=icone
                    )
                ).add_to(carte)

            carte.fit_bounds(positions)

            components.html(
                carte.get_root().render(),
                height=550,
                scrolling=False
            )

            st.caption(
                "La ligne représente les liaisons entre les sommets "
                "du graphe. Elle ne représente pas nécessairement "
                "le tracé exact des routes."
            )

    # =================================================
    # 8. COMPARAISON DES CINQ ALGORITHMES
    # =================================================

    st.divider()

    st.markdown("## Comparaison des algorithmes")

    st.write(
        "Exécutez les cinq algorithmes sur le même trajet "
        "pour comparer leurs performances."
    )

    if st.button(
        "Comparer les 5 algorithmes",
        use_container_width=True
    ):

        resultats = []

        for nom, fonction in algorithmes.items():

            mesure = mesurer_algorithme(
                fonction,
                graphe,
                depart,
                arrivee
            )

            mesure["Algorithme"] = nom

            resultats.append(mesure)

        tableau = pd.DataFrame(resultats)

        tableau = tableau[
            [
                "Algorithme",
                "Chemin",
                "Distance (km)",
                "Temps (ms)",
                "Mémoire (Ko)",
                "Points visités"
            ]
        ]

        st.session_state["tableau_comparaison"] = tableau

    if "tableau_comparaison" in st.session_state:

        tableau = st.session_state["tableau_comparaison"]

        st.markdown("### Tableau comparatif")

        st.dataframe(
            tableau,
            use_container_width=True,
            hide_index=True
        )

        # Graphique des distances
        st.markdown("### Comparaison des distances")

        donnees_distance = tableau.dropna(
            subset=["Distance (km)"]
        )

        if not donnees_distance.empty:

            import plotly.express as px

            fig = px.bar(
                donnees_distance,
                x="Algorithme",
                y="Distance (km)",
                color="Algorithme",
                text="Distance (km)",
                color_discrete_sequence=[
                    "#183B35",
                    "#6E9F8A",
                    "#D6A96C",
                    "#A8BDAF",
                    "#52796F"
                ]
            )

            fig.update_traces(
                textposition="outside"
            )

            fig.update_layout(
                paper_bgcolor="white",
                plot_bgcolor="white",
                font=dict(
                    family="DM Sans",
                    color="#253B35"
                ),
                showlegend=False
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        # Graphique du temps
        st.markdown("### Comparaison du temps d'exécution")

        import plotly.express as px

        fig_temps = px.bar(
            tableau,
            x="Algorithme",
            y="Temps (ms)",
            color="Algorithme",
            text="Temps (ms)",
            color_discrete_sequence=[
                "#183B35",
                "#6E9F8A",
                "#D6A96C",
                "#A8BDAF",
                "#52796F"
            ]
        )

        fig_temps.update_layout(
            paper_bgcolor="white",
            plot_bgcolor="white",
            showlegend=False
        )

        st.plotly_chart(
            fig_temps,
            use_container_width=True
        )

        # Télécharger les résultats
        csv = tableau.to_csv(
            index=False
        ).encode("utf-8-sig")

        st.download_button(
            "Télécharger la comparaison CSV",
            data=csv,
            file_name="comparaison_interactive.csv",
            mime="text/csv"
        )
