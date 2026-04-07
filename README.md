# 📊 Analyse du taux de délinquance en France — Webapp Streamlit

Ce projet propose une **analyse exploratoire et interactive du taux de délinquance en France** à partir de données publiques officielles.
Il combine un **pipeline de nettoyage documenté**, un **tableau de bord Streamlit** et une **exploration multi-échelle** (région → commune).

---

## 🎯 Objectifs du projet

- Analyser les **dynamiques territoriales et temporelles** de la délinquance en France  
- Comparer les régions entre elles sur plusieurs années  
- Étudier la **structure des infractions**, à un niveau détaillé et via **5 grandes catégories**  
- Permettre une exploration **au niveau communal** à partir du nom de la commune  
- Proposer une visualisation **pédagogique, interactive et reproductible**

---

## 🧱 Structure du projet


delinquance-streamlit/
├── notebooks/
│   └── 01_Notebook_Communes.ipynb
├── data/
│   ├── communes_raw.csv
│   ├── communes_clean.csv
│   └── regions.geojson
├── streamlit/
│   ├── accueil.py
│   ├── utils.py
│   └── pages/
│   │   ├── 1_carte_interactive.py
│   │   └── 2_tableau_de_bord_analytique.py
│   └── regions.geojson
├── requirements.txt
└── README.md


🔄 Préparation et nettoyage des données
Le nettoyage et la préparation des données sont réalisés dans le notebook :

📁 notebooks/01_Notebook_Communes.ipynb

Ce notebook :

nettoie les données brutes (valeurs manquantes, non diffusées) ;

harmonise les types et les libellés ;

calcule les indicateurs (taux pour 1 000 habitants, évolutions annuelles) ;

construit une catégorisation en 5 grandes classes d’infractions ;

génère le fichier final df_analysis.csv.

👉 La webapp Streamlit repose exclusivement sur ce fichier consolidé.

📁 Données utilisées
🔹 Données de délinquance
Source : Ministère de l’Intérieur – SSMSI

Plateforme : https://www.data.gouv.fr

Données publiques relatives aux infractions enregistrées

🔹 Données démographiques
Source : INSEE

Utilisées pour le calcul des taux pour 1 000 habitants

⚠️ Les fichiers de données brutes ne sont pas inclus dans ce dépôt en raison de leur volume.
Ils sont accessibles publiquement via les sources officielles.

📊 Webapp Streamlit
L’application Streamlit permet :

une carte interactive du taux de délinquance par région ;

des graphiques temporels (évolution, variations annuelles) ;

des comparaisons interrégionales pour une année donnée ;

des analyses de structure par type d’infraction ;

une exploration via 5 grandes catégories d’infractions ;

une analyse au niveau communal, par recherche du nom de la commune.

ℹ️ À propos du code INSEE
Le code INSEE est un identifiant statistique officiel des communes, plus fiable que le code postal.
L’utilisateur n’a pas besoin de le connaître : la recherche s’effectue par nom de commune.
Les suffixes (ex. -les-Bains, -sur-Mer) peuvent ne pas être pris en compte selon les données sources.

🚀 Lancer l’application en local
1️⃣ Créer un environnement virtuel (recommandé)
bash
Copy code
python -m venv venv
source venv/bin/activate    # macOS / Linux
# ou
venv\Scripts\activate       # Windows

2️⃣ Installer les dépendances
bash
Copy code
pip install -r requirements.txt

3️⃣ Lancer Streamlit
bash
Copy code
streamlit run streamlit/accueil.py

🌐 Déploiement (Streamlit Cloud)
L’application est compatible avec Streamlit Cloud.

Principe :

le projet est hébergé sur GitHub (dépôt public) ;

Streamlit Cloud installe automatiquement les dépendances ;

chaque mise à jour du dépôt déclenche un redéploiement automatique.

⚠️ Limites et précautions d’interprétation
Les données analysées correspondent aux infractions enregistrées et non à la délinquance réelle
(phénomène de sous-déclaration possible).

Certaines valeurs peuvent être absentes ou non diffusées selon les territoires et les années.

Les comparaisons territoriales doivent être interprétées avec prudence,
en l’absence de variables socio-économiques complémentaires.

Ce projet vise une analyse exploratoire, non causale.

👥 Auteurs
Projet réalisé en binôme par :

Constance Keita
GitHub : https://github.com/ConstanceKEITA

Guillaume Patient
GitHub : https://github.com/patientgui

📜 Licence et usage
Les données utilisées sont publiques et soumises aux licences des plateformes sources
(data.gouv.fr, INSEE).

Le code de ce projet est fourni à des fins pédagogiques et analytiques.