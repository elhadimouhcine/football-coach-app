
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

    /* Fond général */
    .stApp {
        background: radial-gradient(circle at top right, #0f172a, #090d16);
        color: #f8fafc;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #0b1120;
        border-right: 1px solid #1e293b;
    }

    /* En-tête principal */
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

    /* Cartes KPI */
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

    /* Alertes Tactiques */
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

    /* Onglets (Tabs) */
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

df_filtre = df[df["Poste"].isin(filtre_poste)]

# -------------------------------------------------------------------------
# 5. EN-TÊTE PRINCIPAL
# -------------------------------------------------------------------------
st.markdown(f"""
<div class="hero-header">
    <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap;">
        <div>
            <h1 class="hero-title">⚽ TACTICORE PRO — ANALYTICS & DÉCISION</h1>
            <p class="hero-subtitle">Plateforme intelligente d'analyse de performance, gestion physique et optimisation tactique • Système actif : <b>{formation}</b> | Pressing : <b>{intensite}</b></p>
        </div>
        <div style="background:rgba(16,185,129,0.15); border:1px solid #10b981; padding:8px 16px; border-radius:999px; color:#34d399; font-weight:700; font-size:0.85rem;">
            ● SYSTÈME OPÉRATIONNEL
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# -------------------------------------------------------------------------
# 6. INDICATEURS CLÉS (KPIs)
# -------------------------------------------------------------------------
note_moy = df_filtre["Note"].mean()
forme_moy = df_filtre["Forme"].mean()
fatigue_moy = df_filtre["Fatigue"].mean()
total_buts = df_filtre["Buts"].sum()

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Note Moyenne Équipe</div>
        <div class="kpi-value">{note_moy:.2f} <span style="font-size:1rem;color:#64748b;">/10</span></div>
        <div class="kpi-delta">▲ +0.35 vs dernier match</div>
    </div>""", unsafe_allow_html=True)

with c2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Indice de Forme</div>
        <div class="kpi-value">{forme_moy:.0f}%</div>
        <div class="kpi-delta">▲ Condition optimale</div>
    </div>""", unsafe_allow_html=True)

with c3:
    couleur_fat = "#ef4444" if fatigue_moy > seuil_fatigue else "#38bdf8"
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Charge & Fatigue Moy.</div>
        <div class="kpi-value" style="color:{couleur_fat};">{fatigue_moy:.0f}%</div>
        <div class="kpi-delta" style="color:#94a3b8;">Seuil critique : {seuil_fatigue}%</div>
    </div>""", unsafe_allow_html=True)

with c4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-label">Efficacité Offensive</div>
        <div class="kpi-value">{total_buts} <span style="font-size:1rem;color:#64748b;">Buts</span></div>
        <div class="kpi-delta">▲ {df_filtre['Passes_D'].sum()} Passes décisives</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# -------------------------------------------------------------------------
# 7. ONGLETS PRINCIPAUX
# -------------------------------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs([
    "🏟️ Tableau Tactique (Terrain)",
    "📊 Comparateur & Radar",
    "🩺 Santé & Recommandations IA",
    "📋 Base Effectif & Export"
])

# --- TAB 1 : TERRAIN VIRTUEL ---
with tab1:
    col_pitch, col_info = st.columns([2, 1])

    with col_pitch:
        st.subheader(f"Disposition sur le Terrain — {formation}")

        # Coordonnées selon la formation
        if formation == "4-3-3 Offensif":
            coords = [
                (5, 50, "1. Bounou", 8.4),
                (25, 15, "3. Mazraoui", 8.0), (22, 38, "6. Saïss", 7.6), (22, 62, "5. Aguerd", 7.9), (25, 85, "2. Hakimi", 8.7),
                (48, 30, "8. Ounahi", 8.1), (44, 50, "4. Amrabat", 8.3), (52, 70, "10. B. Díaz", 8.8),
                (78, 18, "11. Abde", 7.8), (84, 50, "9. En-Nesyri", 8.0), (78, 82, "7. Ziyech", 8.2)
            ]
        elif formation == "4-2-3-1 Équilibré":
            coords = [
                (5, 50, "1. Bounou", 8.4),
                (25, 15, "3. Mazraoui", 8.0), (22, 38, "6. Saïss", 7.6), (22, 62, "5. Aguerd", 7.9), (25, 85, "2. Hakimi", 8.7),
                (44, 36, "4. Amrabat", 8.3), (44, 64, "8. Ounahi", 8.1),
                (66, 20, "11. Abde", 7.8), (68, 50, "10. B. Díaz", 8.8), (66, 80, "7. Ziyech", 8.2),
                (86, 50, "9. En-Nesyri", 8.0)
            ]
        else:  # 3-5-2 Pressing Haut
            coords = [
                (5, 50, "1. Bounou", 8.4),
                (24, 25, "15. Chadi Riad", 7.7), (22, 50, "5. Aguerd", 7.9), (24, 75, "6. Saïss", 7.6),
                (50, 12, "3. Mazraoui", 8.0), (46, 34, "4. Amrabat", 8.3), (48, 50, "8. Ounahi", 8.1), (54, 66, "10. B. Díaz", 8.8), (50, 88, "2. Hakimi", 8.7),
                (82, 36, "21. Rahimi", 8.5), (84, 64, "19. El Kaabi", 8.4)
            ]

        fig_pitch = go.Figure()

        # Pelouse & lignes du terrain
        fig_pitch.add_shape(type="rect", x0=0, y0=0, x1=100, y1=100, fillcolor="#065f46", line=dict(color="#34d399", width=2))
        fig_pitch.add_shape(type="line", x0=50, y0=0, x1=50, y1=100, line=dict(color="rgba(255,255,255,0.45)", width=2))
        fig_pitch.add_shape(type="circle", x0=40, y0=40, x1=60, y1=60, line=dict(color="rgba(255,255,255,0.45)", width=2))
        fig_pitch.add_shape(type="rect", x0=0, y0=22, x1=16, y1=78, line=dict(color="rgba(255,255,255,0.45)", width=2))
        fig_pitch.add_shape(type="rect", x0=84, y0=22, x1=100, y1=78, line=dict(color="rgba(255,255,255,0.45)", width=2))

        xs = [c[0] for c in coords]
        ys = [c[1] for c in coords]
        labels = [c[2] for c in coords]
        notes = [c[3] for c in coords]

        fig_pitch.add_trace(go.Scatter(
            x=xs, y=ys,
            mode="markers+text",
            text=labels,
            textposition="top center",
            textfont=dict(color="#ffffff", size=12, family="Inter"),
            marker=dict(
                size=24,
                color=notes,
                colorscale="Viridis",
                line=dict(color="#ffffff", width=2),
                showscale=True,
                colorbar=dict(title="Note", tickfont=dict(color="white"), titlefont=dict(color="white"))
            ),
            hovertemplate="<b>%{text}</b><br>Note Match: %{marker.color}/10<extra></extra>"
        ))

        fig_pitch.update_layout(
            xaxis=dict(range=[-3, 103], visible=False),
            yaxis=dict(range=[-5, 108], visible=False),
            plot_bgcolor="#090d16",
            paper_bgcolor="rgba(0,0,0,0)",
            height=480,
            margin=dict(l=10, r=10, t=10, b=10)
        )
        st.plotly_chart(fig_pitch, use_container_width=True)

    with col_info:
        st.subheader("🎯 Analyse du Système")
        if formation == "4-3-3 Offensif":
            st.markdown("""
            <div class="alert-box alert-success">
                <b>Points Forts :</b> Largeur maximale sur les ailes (Hakimi / Abde) et supériorité numérique dans la demi-espace droit avec Brahim Díaz.
            </div>
            <div class="alert-box alert-warning">
                <b>Point de Vigilance :</b> Risque d'espaces dans le dos des latéraux en cas de perte de balle haute.
            </div>
            """, unsafe_allow_html=True)
        elif formation == "4-2-3-1 Équilibré":
            st.markdown("""
            <div class="alert-box alert-success">
                <b>Points Forts :</b> Double pivot solide (Amrabat - Ounahi) protégeant l'axe central tout en libérant le meneur de jeu n°10.
            </div>
            <div class="alert-box alert-warning">
                <b>Point de Vigilance :</b> L'attaquant de pointe peut se retrouver isolé si les ailiers ne rentrent pas.
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="alert-box alert-success">
                <b>Points Forts :</b> Densité maximale au milieu de terrain et duo d'attaque explosif (Rahimi - El Kaabi) idéal pour la transition rapide.
            </div>
            <div class="alert-box alert-warning">
                <b>Point de Vigilance :</b> Exige une endurance élevée des pistons sur les couloirs.
            </div>
            """, unsafe_allow_html=True)

        st.markdown("#### 🏆 Top 3 Performeurs Actuels")
        top3 = df.sort_values(by="Note", ascending=False).head(3)
        for _, row in top3.iterrows():
            st.markdown(f"**#{row['Num']} {row['Joueur']}** ({row['Poste']}) — Note : **{row['Note']}/10** | Forme : **{row['Forme']}%**")

# --- TAB 2 : COMPARATEUR RADAR ---
with tab2:
    st.subheader("⚔️ Comparaison Face-à-Face (Radar Tactique)")
    c_sel1, c_sel2 = st.columns(2)
    with c_sel1:
        j1_nom = st.selectbox("Joueur A", df["Joueur"].tolist(), index=7)  # Brahim Díaz
    with c_sel2:
        j2_nom = st.selectbox("Joueur B", df["Joueur"].tolist(), index=15) # Soufiane Rahimi

    j1 = df[df["Joueur"] == j1_nom].iloc[0]
    j2 = df[df["Joueur"] == j2_nom].iloc[0]

    categories = ["Note (/100)", "Forme (%)", "Passes Réussies (%)", "Duels Gagnés (%)", "Vitesse Max (norm.)"]
    v1 = [j1["Note"]*10, j1["Forme"], j1["Passes_reussies"], j1["Duels_gagnes"], min(100, j1["Vitesse_max"]*2.7)]
    v2 = [j2["Note"]*10, j2["Forme"], j2["Passes_reussies"], j2["Duels_gagnes"], min(100, j2["Vitesse_max"]*2.7)]

    fig_radar = go.Figure()
    fig_radar.add_trace(go.Scatterpolar(
        r=v1 + [v1[0]], theta=categories + [categories[0]],
        fill="toself", name=j1_nom,
        line=dict(color="#10b981", width=3),
        fillcolor="rgba(16, 185, 129, 0.25)"
    ))
    fig_radar.add_trace(go.Scatterpolar(
        r=v2 + [v2[0]], theta=categories + [categories[0]],
        fill="toself", name=j2_nom,
        line=dict(color="#38bdf8", width=3),
        fillcolor="rgba(56, 189, 248, 0.25)"
    ))

    fig_radar.update_layout(
        polar=dict(
            bgcolor="rgba(15, 23, 42, 0.8)",
            radialaxis=dict(visible=True, range=[0, 100], gridcolor="#334155", tickfont=dict(color="#94a3b8")),
            angularaxis=dict(gridcolor="#334155", tickfont=dict(color="#f8fafc", size=12))
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#f8fafc"),
        height=450
    )
    st.plotly_chart(fig_radar, use_container_width=True)

# --- TAB 3 : SANTÉ & RECOMMANDATIONS IA ---
with tab3:
    col_alert, col_chart = st.columns([1, 1.3])

    with col_alert:
        st.subheader("🚨 Alertes Fatigue & Remplacements")
        joueurs_fatigues = df[df["Fatigue"] >= seuil_fatigue]

        if joueurs_fatigues.empty:
            st.markdown('<div class="alert-box alert-success">✅ Aucun joueur ne dépasse le seuil critique de fatigue.</div>', unsafe_allow_html=True)
        else:
            for _, row in joueurs_fatigues.iterrows():
                remplacant = df[(df["Poste"] == row["Poste"]) & (df["Statut"] == "Remplaçant")].sort_values(by="Forme", ascending=False)
                sugg = f"Suggestion : Faire entrer <b>{remplacant.iloc[0]['Joueur']}</b> (Forme {remplacant.iloc[0]['Forme']}%)" if not remplacant.empty else "Rotation recommandée"
                st.markdown(f"""
                <div class="alert-box alert-danger">
                    <b>⚠️ {row['Joueur']} ({row['Poste']})</b> — Fatigue à <b>{row['Fatigue']}%</b><br>
                    {sugg}
                </div>
                """, unsafe_allow_html=True)

    with col_chart:
        st.subheader("📈 Ratio Forme vs Fatigue par Joueur")
        fig_bar = px.bar(
            df_filtre.sort_values(by="Fatigue", ascending=False),
            x="Joueur",
            y=["Forme", "Fatigue"],
            barmode="group",
            color_discrete_map={"Forme": "#10b981", "Fatigue": "#ef4444"}
        )
        fig_bar.update_layout(
            plot_bgcolor="rgba(15, 23, 42, 0.6)",
            paper_bgcolor="rgba(0,0,0,0)",
            font=dict(color="#f8fafc"),
            xaxis_title="",
            yaxis_title="Pourcentage (%)",
            legend_title="Indicateur"
        )
        st.plotly_chart(fig_bar, use_container_width=True)

# --- TAB 4 : BASE EFFECTIF & EXPORT ---
with tab4:
    st.subheader("📋 Statistiques Complètes de l'Effectif")
    st.dataframe(
        df_filtre.style.background_gradient(subset=["Note", "Forme"], cmap="Greens")
                       .background_gradient(subset=["Fatigue"], cmap="Reds"),
        use_container_width=True,
        height=420
    )

    csv_data = df_filtre.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        label="📥 Télécharger le Rapport Tactique (CSV)",
        data=csv_data,
        file_name="rapport_tactique_football.csv",
        mime="text/csv"
    )
