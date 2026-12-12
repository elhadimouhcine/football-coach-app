# app.py
# -*- coding: utf-8 -*-
import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# -------------------------------------------------------------------------
# 1. CONFIGURATION & STYLE ULTRA-CLEAN (MODERNE & INTUITIF)
# -------------------------------------------------------------------------
st.set_page_config(
    page_title="CoachVision Pro | Assistant Tactique",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    /* Fond sombre élégant */
    .stApp {
        background: linear-gradient(160deg, #090d16 0%, #111827 50%, #090d16 100%);
        color: #f8fafc;
    }

    /* Masquer les éléments superflus de Streamlit */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    /* Bannière d'accueil */
    .top-banner {
        background: linear-gradient(120deg, rgba(16, 185, 129, 0.18), rgba(59, 130, 246, 0.15));
        border: 1px solid rgba(16, 185, 129, 0.35);
        border-radius: 20px;
        padding: 22px 28px;
        margin-bottom: 22px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 12px;
    }
    .app-name {
        font-size: 1.75rem;
        font-weight: 800;
        color: #ffffff;
        letter-spacing: -0.02em;
        margin: 0;
    }
    .app-desc {
        color: #94a3b8;
        font-size: 0.92rem;
        margin: 4px 0 0 0;
    }
    .status-pill {
        background: rgba(16, 185, 129, 0.2);
        color: #34d399;
        border: 1px solid #10b981;
        padding: 6px 14px;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 700;
    }

    /* Cartes Statistiques Simples */
    .stat-box {
        background: rgba(30, 41, 59, 0.55);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 16px 20px;
        text-align: center;
    }
    .stat-title {
        color: #94a3b8;
        font-size: 0.8rem;
        font-weight: 600;
        text-transform: uppercase;
    }
    .stat-num {
        font-size: 1.7rem;
        font-weight: 800;
        color: #ffffff;
        margin-top: 4px;
    }

    /* Cartes Joueurs Cliquables/Visuelles */
    .player-card {
        background: rgba(15, 23, 42, 0.85);
        border: 1px solid rgba(148, 163, 184, 0.15);
        border-radius: 14px;
        padding: 12px 16px;
        margin-bottom: 10px;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    .badge-ok {
        background: rgba(16, 185, 129, 0.2);
        color: #34d399;
        padding: 4px 10px;
        border-radius: 8px;
        font-size: 0.78rem;
        font-weight: 700;
    }
    .badge-warn {
        background: rgba(239, 68, 68, 0.2);
        color: #f87171;
        padding: 4px 10px;
        border-radius: 8px;
        font-size: 0.78rem;
        font-weight: 700;
    }

    /* Boutons Radio Horizontaux Stylisés */
    div[role="radiogroup"] {
        background: rgba(15, 23, 42, 0.8);
        padding: 8px 14px;
        border-radius: 14px;
        border: 1px solid rgba(255, 255, 255, 0.08);
    }
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------------------------------
# 2. DONNÉES DE L'ÉQUIPE (CLAIRES & PRÊTES À L'EMPLOI)
# -------------------------------------------------------------------------
JOUEURS = [
    {"Num": 1,  "Nom": "Y. Bounou",     "Poste": "Gardien",   "Note": 8.5, "Forme": 95, "Buts": 0,  "Passes": 0},
    {"Num": 2,  "Nom": "A. Hakimi",     "Poste": "Défenseur", "Note": 8.8, "Forme": 92, "Buts": 4,  "Passes": 7},
    {"Num": 5,  "Nom": "N. Aguerd",     "Poste": "Défenseur", "Note": 8.0, "Forme": 88, "Buts": 2,  "Passes": 1},
    {"Num": 6,  "Nom": "R. Saïss",      "Poste": "Défenseur", "Note": 7.6, "Forme": 64, "Buts": 1,  "Passes": 0},
    {"Num": 3,  "Nom": "N. Mazraoui",   "Poste": "Défenseur", "Note": 8.1, "Forme": 89, "Buts": 1,  "Passes": 4},
    {"Num": 4,  "Nom": "S. Amrabat",    "Poste": "Milieu",    "Note": 8.4, "Forme": 91, "Buts": 0,  "Passes": 3},
    {"Num": 8,  "Nom": "A. Ounahi",     "Poste": "Milieu",    "Note": 8.2, "Forme": 87, "Buts": 3,  "Passes": 5},
    {"Num": 10, "Nom": "B. Díaz",       "Poste": "Milieu",    "Note": 8.9, "Forme": 96, "Buts": 7,  "Passes": 8},
    {"Num": 7,  "Nom": "H. Ziyech",     "Poste": "Attaquant", "Note": 8.2, "Forme": 72, "Buts": 6,  "Passes": 9},
    {"Num": 9,  "Nom": "Y. En-Nesyri",  "Poste": "Attaquant", "Note": 8.1, "Forme": 90, "Buts": 11, "Passes": 2},
    {"Num": 11, "Nom": "A. Ezzalzouli", "Poste": "Attaquant", "Note": 7.9, "Forme": 93, "Buts": 5,  "Passes": 4},
    {"Num": 15, "Nom": "Chadi Riad",    "Poste": "Défenseur", "Note": 7.8, "Forme": 94, "Buts": 1,  "Passes": 0},
    {"Num": 17, "Nom": "B. El Khannouss","Poste": "Milieu",   "Note": 8.2, "Forme": 95, "Buts": 3,  "Passes": 6},
    {"Num": 19, "Nom": "A. El Kaabi",   "Poste": "Attaquant", "Note": 8.5, "Forme": 94, "Buts": 13, "Passes": 2},
    {"Num": 21, "Nom": "S. Rahimi",     "Poste": "Attaquant", "Note": 8.6, "Forme": 97, "Buts": 9,  "Passes": 6},
]
df = pd.DataFrame(JOUEURS)

# -------------------------------------------------------------------------
# 3. EN-TÊTE SIMPLE & ÉLÉGANT
# -------------------------------------------------------------------------
st.markdown("""
<div class="top-banner">
    <div>
        <h1 class="app-name">⚽ CoachVision Pro</h1>
        <p class="app-desc">Préparez votre composition, vérifiez la forme des joueurs et optimisez votre tactique en 1 clic.</p>
    </div>
    <div class="status-pill">● PRÊT POUR LE MATCH</div>
</div>
""", unsafe_allow_html=True)

# -------------------------------------------------------------------------
# 4. CONTRÔLES RAPIDES EN HAUT (PLUS BESOIN DE MENU CACHÉ !)
# -------------------------------------------------------------------------
c_ctrl1, c_ctrl2 = st.columns([1.2, 1])

with c_ctrl1:
    formation = st.radio(
        "1️⃣ Choisissez votre Formation :",
        ["4-3-3 Attaque", "4-2-3-1 Équilibre", "3-5-2 Pressing"],
        horizontal=True
    )

with c_ctrl2:
    style_jeu = st.radio(
        "2️⃣ Style de Jeu :",
        ["⚡ Pressing Haut", "⚖️ Possession", "🛡️ Contre-Attaque"],
        horizontal=True
    )

st.markdown("<br>", unsafe_allow_html=True)

# -------------------------------------------------------------------------
# 5. ZONE PRINCIPALE : TERRAIN À GAUCHE | GESTION SIMPLE À DROITE
# -------------------------------------------------------------------------
col_terrain, col_droite = st.columns([1.6, 1])

with col_terrain:
    # Définition des 11 titulaires selon la formation
    if formation == "4-3-3 Attaque":
        onze = [
            (6, 50, "1. Bounou", 8.5),
            (26, 14, "3. Mazraoui", 8.1), (22, 38, "6. Saïss", 7.6), (22, 62, "5. Aguerd", 8.0), (26, 86, "2. Hakimi", 8.8),
            (48, 28, "8. Ounahi", 8.2), (43, 50, "4. Amrabat", 8.4), (52, 72, "10. B. Díaz", 8.9),
            (78, 16, "11. Abde", 7.9), (84, 50, "9. En-Nesyri", 8.1), (78, 84, "7. Ziyech", 8.2)
        ]
    elif formation == "4-2-3-1 Équilibre":
        onze = [
            (6, 50, "1. Bounou", 8.5),
            (26, 14, "3. Mazraoui", 8.1), (22, 38, "6. Saïss", 7.6), (22, 62, "5. Aguerd", 8.0), (26, 86, "2. Hakimi", 8.8),
            (44, 36, "4. Amrabat", 8.4), (44, 64, "8. Ounahi", 8.2),
            (66, 18, "11. Abde", 7.9), (68, 50, "10. B. Díaz", 8.9), (66, 82, "7. Ziyech", 8.2),
            (86, 50, "9. En-Nesyri", 8.1)
        ]
    else:
        onze = [
            (6, 50, "1. Bounou", 8.5),
            (24, 24, "15. Chadi Riad", 7.8), (22, 50, "5. Aguerd", 8.0), (24, 76, "6. Saïss", 7.6),
            (50, 12, "3. Mazraoui", 8.1), (46, 34, "4. Amrabat", 8.4), (48, 50, "8. Ounahi", 8.2), (54, 66, "10. B. Díaz", 8.9), (50, 88, "2. Hakimi", 8.8),
            (82, 36, "21. Rahimi", 8.6), (84, 64, "19. El Kaabi", 8.5)
        ]

    # Dessin du terrain épuré
    fig = go.Figure()
    fig.add_shape(type="rect", x0=0, y0=0, x1=100, y1=100, fillcolor="#064e3b", line=dict(color="#10b981", width=2.5))
    fig.add_shape(type="line", x0=50, y0=0, x1=50, y1=100, line=dict(color="rgba(255,255,255,0.4)", width=2))
    fig.add_shape(type="circle", x0=40, y0=40, x1=60, y1=60, line=dict(color="rgba(255,255,255,0.4)", width=2))
    fig.add_shape(type="rect", x0=0, y0=22, x1=15, y1=78, line=dict(color="rgba(255,255,255,0.4)", width=2))
    fig.add_shape(type="rect", x0=85, y0=22, x1=100, y1=78, line=dict(color="rgba(255,255,255,0.4)", width=2))

    fig.add_trace(go.Scatter(
        x=[p[0] for p in onze],
        y=[p[1] for p in onze],
        mode="markers+text",
        text=[p[2] for p in onze],
        textposition="top center",
        textfont=dict(color="#ffffff", size=12, family="Plus Jakarta Sans"),
        marker=dict(
            size=26,
            color="#10b981",
            line=dict(color="#ffffff", width=2.5)
        ),
        hovertemplate="<b>%{text}</b><br>Note : %{customdata}/10<extra></extra>",
        customdata=[p[3] for p in onze]
    ))

    fig.update_layout(
        xaxis=dict(range=[-2, 102], visible=False),
        yaxis=dict(range=[-4, 106], visible=False),
        plot_bgcolor="#090d16",
        paper_bgcolor="rgba(0,0,0,0)",
        height=490,
        margin=dict(l=5, r=5, t=5, b=5)
    )
    st.plotly_chart(fig, use_container_width=True)

with col_droite:
    # 3 Petits KPIs clairs
    k1, k2, k3 = st.columns(3)
    with k1:
        st.markdown(f'<div class="stat-box"><div class="stat-title">Note Moy.</div><div class="stat-num" style="color:#34d399;">8.3</div></div>', unsafe_allow_html=True)
    with k2:
        st.markdown(f'<div class="stat-box"><div class="stat-title">Forme</div><div class="stat-num" style="color:#38bdf8;">89%</div></div>', unsafe_allow_html=True)
    with k3:
        st.markdown(f'<div class="stat-box"><div class="stat-title">Buts</div><div class="stat-num">67</div></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("#### 🔄 Simulateur de Remplacement Rapide")

    s_col1, s_col2 = st.columns(2)
    with s_col1:
        sortant = st.selectbox("Joueur sortant", ["R. Saïss (Forme 64%)", "H. Ziyech (Forme 72%)", "Y. En-Nesyri (Forme 90%)"])
    with s_col2:
        entrant = st.selectbox("Remplaçant", ["Chadi Riad (Forme 94%)", "S. Rahimi (Forme 97%)", "A. El Kaabi (Forme 94%)"])

    if st.button("✅ Valider le Changement", use_container_width=True, type="primary"):
        st.success(f"Changement enregistré : **{entrant.split(' (')[0]}** remplace **{sortant.split(' (')[0]}** !")

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("#### 📋 État de Forme de l'Effectif")

    for _, j in df.head(6).iterrows():
        badge = f'<span class="badge-ok">Forme {j["Forme"]}%</span>' if j["Forme"] >= 80 else f'<span class="badge-warn">Fatigué ({j["Forme"]}%)</span>'
        st.markdown(f"""
        <div class="player-card">
            <div>
                <b style="color:#fff;">#{j['Num']} {j['Nom']}</b>
                <span style="color:#94a3b8; font-size:0.82rem;"> • {j['Poste']}</span>
            </div>
            <div>{badge}</div>
        </div>
        """, unsafe_allow_html=True)
