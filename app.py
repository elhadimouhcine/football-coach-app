
# app.py
# -*- coding: utf-8 -*-
"""
Système d'Aide à la Décision Tactique - Football Analytics Pro
Lancement : streamlit run app.py
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# -------------------------------------------------------------------------
# 1. CONFIGURATION DE LA PAGE
# -------------------------------------------------------------------------
st.set_page_config(
    page_title="TactiCore Pro | Aide à la Décision Coach",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------------------------------------------------
# 2. DESIGN SYSTEM & CSS PERSONNALISÉ (DARK PRO SPORT UI)
# -------------------------------------------------------------------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: radial-gradient(circle at top right, #0f172a, #090d16);
        color: #f8fafc;
    }

    [data-testid="stSidebar"] {
        background-color: #0b1120;
        border-right: 1px solid #1e293b;
    }

    .hero-header {
        background: linear-gradient(135deg, #064e3b 0%, #0f172a 60%, #1e1b4b 100%);
        padding: 24px 30px;
        border-radius: 16px;
        border: 1px solid rgba(16, 185, 129, 0.3);
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4);
        margin-bottom: 24px;
    }
    .hero-title {
        font-size: 2rem;
        font-weight: 800;
        background: linear-gradient(90deg, #34d399, #38bdf8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin: 0;
    }
    .hero-subtitle {
        color: #94a3b8;
        font-size: 0.95rem;
        margin-top: 6px;
    }

    .kpi-card {
        background: rgba(30, 41, 59, 0.6);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(148, 163, 184, 0.15);
        border-radius: 14px;
        padding: 18px 20px;
        transition: transform 0.2s ease, border-color 0.2s ease;
    }
    .kpi-card:hover {
        transform: translateY(-3px);
        border-color: #10b981;
    }
    .kpi-label {
        color: #94a3b8;
        font-size: 0.82rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    .kpi-value {
        font-size: 1.85rem;
        font-weight: 800;
        color: #f8fafc;
        margin: 6px 0;
    }
    .kpi-delta {
        font-size: 0.82rem;
        color: #34d399;
        font-weight: 600;
    }

    .alert-box {
        padding: 14px 18px;
        border-radius: 12px;
        margin-bottom: 10px;
        font-size: 0.92rem;
        border-left: 4px solid;
    }
    .alert-danger {
        background: rgba(239, 68, 68, 0.12);
        border-color: #ef4444;
        color: #fecaca;
    }
    .alert-warning {
        background: rgba(245, 158, 11, 0.12);
        border-color: #f59e0b;
        color: #fde68a;
    }
    .alert-success {
        background: rgba(16, 185, 129, 0.12);
        border-color: #10b981;
        color: #a7f3d0;
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: rgba(15, 23, 42, 0.8);
        padding: 6px;
        border-radius: 12px;
        border: 1px solid #1e293b;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        color: #94a3b8;
        font-weight: 600;
        padding: 8px 18px;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(90deg, #059669, #0284c7) !important;
        color: #ffffff !important;
    }
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------------------------------
# 3. BASE DE DONNÉES DES JOUEURS (EFFECTIF PRO)
# -------------------------------------------------------------------------
@st.cache_data
def charger_effectif():
    data = [
        {"Num": 1,  "Joueur": "Yassine Bounou",     "Poste": "Gardien",   "Note": 8.4, "Forme": 94, "Fatigue": 18, "Buts": 0,  "Passes_D": 0,  "Distance_km": 5.2,  "Vitesse_max": 24.5, "Passes_reussies": 88, "Duels_gagnes": 78, "Statut": "Titulaire"},
        {"Num": 2,  "Joueur": "Achraf Hakimi",      "Poste": "Défenseur", "Note": 8.7, "Forme": 91, "Fatigue": 42, "Buts": 4,  "Passes_D": 7,  "Distance_km": 11.8, "Vitesse_max": 35.4, "Passes_reussies": 86, "Duels_gagnes": 71, "Statut": "Titulaire"},
        {"Num": 5,  "Joueur": "Nayef Aguerd",       "Poste": "Défenseur", "Note": 7.9, "Forme": 86, "Fatigue": 35, "Buts": 2,  "Passes_D": 1,  "Distance_km": 10.1, "Vitesse_max": 31.2, "Passes_reussies": 91, "Duels_gagnes": 82, "Statut": "Titulaire"},
        {"Num": 6,  "Joueur": "Romain Saïss",       "Poste": "Défenseur", "Note": 7.6, "Forme": 79, "Fatigue": 68, "Buts": 1,  "Passes_D": 0,  "Distance_km": 9.6,  "Vitesse_max": 29.8, "Passes_reussies": 89, "Duels_gagnes": 79, "Statut": "Titulaire"},
        {"Num": 3,  "Joueur": "Noussair Mazraoui",  "Poste": "Défenseur", "Note": 8.0, "Forme": 88, "Fatigue": 39, "Buts": 1,  "Passes_D": 4,  "Distance_km": 11.2, "Vitesse_max": 32.6, "Passes_reussies": 88, "Duels_gagnes": 74, "Statut": "Titulaire"},
        {"Num": 4,  "Joueur": "Sofyan Amrabat",     "Poste": "Milieu",    "Note": 8.3, "Forme": 90, "Fatigue": 54, "Buts": 0,  "Passes_D": 3,  "Distance_km": 12.4, "Vitesse_max": 31.0, "Passes_reussies": 92, "Duels_gagnes": 85, "Statut": "Titulaire"},
        {"Num": 8,  "Joueur": "Azzedine Ounahi",    "Poste": "Milieu",    "Note": 8.1, "Forme": 87, "Fatigue": 46, "Buts": 3,  "Passes_D": 5,  "Distance_km": 12.1, "Vitesse_max": 31.8, "Passes_reussies": 89, "Duels_gagnes": 66, "Statut": "Titulaire"},
        {"Num": 10, "Joueur": "Brahim Díaz",        "Poste": "Milieu",    "Note": 8.8, "Forme": 95, "Fatigue": 32, "Buts": 7,  "Passes_D": 8,  "Distance_km": 11.5, "Vitesse_max": 33.5, "Passes_reussies": 87, "Duels_gagnes": 68, "Statut": "Titulaire"},
        {"Num": 7,  "Joueur": "Hakim Ziyech",       "Poste": "Attaquant", "Note": 8.2, "Forme": 82, "Fatigue": 61, "Buts": 6,  "Passes_D": 9,  "Distance_km": 10.7, "Vitesse_max": 31.9, "Passes_reussies": 83, "Duels_gagnes": 61, "Statut": "Titulaire"},
        {"Num": 9,  "Joueur": "Youssef En-Nesyri",  "Poste": "Attaquant", "Note": 8.0, "Forme": 89, "Fatigue": 44, "Buts": 11, "Passes_D": 2,  "Distance_km": 10.9, "Vitesse_max": 33.1, "Passes_reussies": 76, "Duels_gagnes": 73, "Statut": "Titulaire"},
        {"Num": 11, "Joueur": "Abde Ezzalzouli",    "Poste": "Attaquant", "Note": 7.8, "Forme": 92, "Fatigue": 28, "Buts": 5,  "Passes_D": 4,  "Distance_km": 11.4, "Vitesse_max": 34.6, "Passes_reussies": 80, "Duels_gagnes": 65, "Statut": "Titulaire"},
        {"Num": 12, "Joueur": "Munir Mohamedi",     "Poste": "Gardien",   "Note": 7.4, "Forme": 91, "Fatigue": 12, "Buts": 0,  "Passes_D": 0,  "Distance_km": 4.9,  "Vitesse_max": 23.8, "Passes_reussies": 84, "Duels_gagnes": 72, "Statut": "Remplaçant"},
        {"Num": 15, "Joueur": "Chadi Riad",         "Poste": "Défenseur", "Note": 7.7, "Forme": 93, "Fatigue": 20, "Buts": 1,  "Passes_D": 0,  "Distance_km": 10.2, "Vitesse_max": 31.5, "Passes_reussies": 90, "Duels_gagnes": 80, "Statut": "Remplaçant"},
        {"Num": 17, "Joueur": "Bilal El Khannouss", "Poste": "Milieu",    "Note": 8.1, "Forme": 94, "Fatigue": 22, "Buts": 3,  "Passes_D": 6,  "Distance_km": 11.7, "Vitesse_max": 32.1, "Passes_reussies": 88, "Duels_gagnes": 64, "Statut": "Remplaçant"},
        {"Num": 19, "Joueur": "Ayoub El Kaabi",     "Poste": "Attaquant", "Note": 8.4, "Forme": 93, "Fatigue": 25, "Buts": 13, "Passes_D": 2,  "Distance_km": 10.8, "Vitesse_max": 32.8, "Passes_reussies": 78, "Duels_gagnes": 75, "Statut": "Remplaçant"},
        {"Num": 21, "Joueur": "Soufiane Rahimi",    "Poste": "Attaquant", "Note": 8.5, "Forme": 96, "Fatigue": 19, "Buts": 9,  "Passes_D": 6,  "Distance_km": 11.6, "Vitesse_max": 34.2, "Passes_reussies": 82, "Duels_gagnes": 69, "Statut": "Remplaçant"},
    ]
    return pd.DataFrame(data)

df = charger_effectif()

# -------------------------------------------------------------------------
# 4. BARRE LATÉRALE (CONTRÔLES DU COACH)
# -------------------------------------------------------------------------
with st.sidebar:
    st.markdown("## 🎛️ Panneau Tactique")
    st.caption("Paramètres de simulation et filtres d'effectif")
    st.divider()

    formation = st.selectbox(
        "📐 Système de Jeu",
        ["4-3-3 Offensif", "4-2-3-1 Équilibré", "3-5-2 Pressing Haut"],
        index=0
    )

    intensite = st.select_slider(
        "⚡ Intensité du Pressing",
        options=["Bloc Bas", "Médian", "Haut", "Gegenpressing"],
        value="Haut"
    )

    seuil_fatigue = st.slider(
        "🩺 Seuil d'Alerte Fatigue (%)",
        min_value=40,
        max_value=85,
        value=60,
        step=5
    )

    filtre_poste = st.multiselect(
        "🏃 Filtrer par Poste",
        options=["Gardien", "Défenseur", "Milieu", "Attaquant"],
        default=["Gardien", "Défenseur", "Milieu", "Attaquant"]
    )

    st.divider()
    st.info("💡 **Conseil IA :** Privilégiez les joueurs avec une forme > 85% et une fatigue < 50% pour maintenir un pressing haut.")

df_filtre = df[df["
