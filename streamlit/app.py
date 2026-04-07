import streamlit as st

st.set_page_config(
    page_title="Analyse du taux de délinquance en France",
    layout="wide"
)

st.markdown("""
<style>
/* Fond général de l'application */
.stApp {
    background-color: #f6f9ff;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
.stApp {
    background-color: #f6f9ff;
}

section[data-testid="stSidebar"] {
    background-color: #eaf2fb;
}
</style>
""", unsafe_allow_html=True)


st.title("📊 Analyse du taux de délinquance en France")

st.markdown(
    """
    ## 🧭 Présentation de la webapp

    Cette application interactive propose une analyse exploratoire du taux de délinquance en France
    à l’échelle régionale, sur plusieurs années.

    Elle permet de :
    - visualiser les niveaux et évolutions du taux de délinquance par région ;
    - comparer les régions entre elles pour une année donnée ;
    - analyser la structure des infractions, à la fois de manière détaillée
      et à travers 5 grandes catégories d’infractions ;
    - observer l’évolution temporelle** de ces structures.

    L’objectif principal est de fournir une lecture synthétique, visuelle et pédagogique**
    des dynamiques territoriales et temporelles de la délinquance.
    """
)

st.divider()

st.markdown(
    """
    ## 📁 Données utilisées

    Les analyses reposent sur un jeu de données consolidé (`df_analysis.csv`) contenant,
    pour chaque région et chaque année :

    - le nombre d’infractions enregistrées ;
    - la population de référence ;
    - le taux de délinquance, exprimé pour 1 000 habitants ;
    - le type d’infraction (niveau détaillé) ;
    - une catégorisation en 5 grandes classes d’infractions, construite lors de la phase de nettoyage.

    Les données géographiques proviennent d’un fichier GeoJSON des régions françaises
    (`regions.geojson`), utilisé pour la cartographie interactive.
    """

    """
    **Source des données**

    Les données relatives aux infractions proviennent des statistiques publiques du
    Ministère de l’Intérieur – Service statistique ministériel de la sécurité intérieure (SSMSI),
    mises à disposition via la plateforme data.gouv.fr.

    Les données démographiques utilisées pour le calcul des taux (population de référence)
    sont issues de l’INSEE.

    Les données ont été nettoyées, agrégées et restructurées dans le cadre de ce projet
    à des fins d’analyse exploratoire.
    """
)


st.divider()

st.markdown(
    """
    ## 🔎 Méthodologie et indicateurs

    - Le **taux de délinquance régional** est calculé comme suit :

      > *(Nombre d’infractions / population régionale) × 1 000*

    - La variation annuelle correspond à la différence du taux entre deux années consécutives
      pour une même région.
    - Les analyses par type d’infraction sont proposées à deux niveaux :
        - niveau détaillé, correspondant aux libellés d’origine ;
        - niveau agrégé, regroupant les infractions en 5 grandes catégories :
          atteintes aux biens, atteintes aux personnes, violences, stupéfiants,
          infractions économiques.

    Les visualisations incluent :
    - cartes choroplèthes ;
    - graphiques en courbes et en barres ;
    - heatmaps ;
    - analyses de structure (parts relatives, graphiques empilés).
    """
)

st.divider()

st.markdown(
    """
    ## ⚠️ Limites et précautions d’interprétation

    - Les données analysées correspondent aux infractions enregistrées et non
      à la délinquance réelle (phénomène de sous-déclaration possible).
    - Certaines valeurs peuvent être absentes ou non diffusées selon les territoires
      et les années.
    - Les comparaisons régionales doivent être interprétées avec prudence,
      notamment en raison de différences démographiques et socio-économiques
      non prises en compte ici.

    Cette application s’inscrit dans une démarche exploratoire et vise à illustrer
    des tendances générales plutôt qu’à produire des conclusions causales.
    """
)

st.divider()

st.markdown(
    """
    👉 Utilisez le menu de navigation à gauche pour accéder :
    - à la carte interactive de la France ;
    - au tableau de bord graphique détaillant les analyses.
    """
)

st.info(
    "Projet réalisé dans le cadre d’un travail d’analyse de données — "
    "objectif : visualisation, interprétation et communication des résultats."
)

st.caption(
    "Auteurs : Constance Keita &  Guillaume — "
    "[GitHub Constance](https://github.com/ConstanceKEITA) | [GitHub Guillaume](https://github.com/patientgui)"
)

st.divider()
st.caption(
    "Sources : Ministère de l’Intérieur – SSMSI "
    "(https://www.data.gouv.fr/fr/datasets/statistiques-de-la-delinquance-enregistree/) "
    "et INSEE (https://www.insee.fr)."
)
