# 📊 Analyse du taux de délinquance en France  
### Webapp interactive — Python / Streamlit

---

## 🧭 Présentation générale

Cette webapp interactive permet d’explorer et de visualiser le **taux de délinquance en France**
sur plusieurs années, à différentes échelles territoriales (**régions** et **communes**).

L’application a été conçue dans une démarche **d’analyse exploratoire de données**, avec un fort
accent mis sur :
- la **visualisation** ;
- la **comparaison spatiale et temporelle** ;
- la **compréhension de la structure des infractions** ;
- la **pédagogie et l’interprétation des résultats**.

Elle s’adresse aussi bien à un **public académique** (projet de formation) qu’à un public
souhaitant découvrir les dynamiques de la délinquance à partir de données ouvertes.

---

## 🎯 Objectifs de l’application

La webapp permet notamment de :

- visualiser l’**évolution du taux de délinquance par région** ;
- comparer les régions entre elles pour une **année donnée** ;
- analyser les **variations annuelles** du taux ;
- explorer la **distribution** des taux régionaux ;
- mettre en évidence des **tendances de fond** via un lissage temporel ;
- analyser la **répartition des infractions** :
  - au niveau détaillé (types d’infractions),
  - et au niveau agrégé (5 grandes catégories) ;
- étudier l’**évolution de la composition de la délinquance** dans le temps ;
- identifier les **20 communes les plus importantes** par région et par année.

---

## 🖥️ Structure de la webapp

L’application est organisée en plusieurs pages accessibles via le menu Streamlit :

### 🔹 Page d’accueil
- Présentation de la webapp
- Description des données utilisées
- Méthodologie et indicateurs
- Limites et précautions d’interprétation
- Sources officielles et auteurs

### 🔹 Page « Graphiques »
- Courbes d’évolution du taux par région
- Variations annuelles
- Comparaisons régionales (année au choix)
- Heatmap région × année
- Distribution des taux (boxplots)
- Tendance lissée (moyenne mobile)
- Répartition des infractions (volumes et structure)
- Évolution de la composition des infractions
- Top 20 communes par région et par année

Chaque graphique est accompagné d’une **phrase explicative** facilitant la lecture
et l’interprétation.

---

## 📁 Données utilisées

### 🔸 Infractions
- **Ministère de l’Intérieur – Service statistique ministériel de la sécurité intérieure (SSMSI)**
- Données ouvertes disponibles sur data.gouv.fr :  
  👉 https://www.data.gouv.fr/fr/datasets/statistiques-de-la-delinquance-enregistree/

### 🔸 Population
- **INSEE** — données démographiques utilisées pour le calcul des taux :  
  👉 https://www.insee.fr/fr/statistiques

### 🔸 Données géographiques
- Fichier **GeoJSON des régions françaises**, utilisé pour la cartographie.

Les données ont été **nettoyées, agrégées et restructurées** dans le cadre de ce projet
à des fins d’analyse exploratoire.

---

## 🔎 Méthodologie et indicateurs

- Le **taux de délinquance** est exprimé pour **1 000 habitants (‰)** :

- La **variation annuelle** correspond à la différence du taux entre deux années consécutives
pour une même région.
- Les infractions sont analysées à deux niveaux :
- **niveau détaillé** (libellés d’origine),
- **niveau agrégé** via 5 grandes catégories :
  - Atteintes aux biens
  - Atteintes aux personnes
  - Violences
  - Stupéfiants
  - Infractions économiques

L’analyse vise à identifier des **tendances générales et structurelles**, sans prétendre
à une interprétation causale.

---

## ⚠️ Limites et précautions d’interprétation

- Les données analysées correspondent aux **infractions enregistrées** par les services
de sécurité et non à la délinquance réelle.
- Des phénomènes de **sous-déclaration** ou de changement de pratiques peuvent exister.
- Les comparaisons territoriales doivent être interprétées avec prudence,
notamment en raison de facteurs socio-économiques non pris en compte ici.
- Cette application a une **finalité exploratoire et pédagogique**.

---

## 🗂️ Structure du projet

```text
analyse-delinquance/
├── app.py                      # Page d’accueil
├── utils.py                    # Fonctions de chargement et de calcul
├── df_analysis.csv             # Données nettoyées (peut être exclu du repo)
├── regions.geojson             # Données géographiques
├── pages/ 1_carte_interactive  # Carte interactive pour visualisation des résultats
│   └── 2_graphiques.py         # Page principale d’analyse graphique
├── requirements.txt            # Dépendances Python
├── README.md                   # Documentation
└── .gitignore



### 1️⃣ Cloner le dépôt
```bash
git clone https://github.com/TON_PSEUDO/analyse-delinquance.git
cd analyse-delinquance
