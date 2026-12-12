# app.py
# -*- coding: utf-8 -*-
import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# -------------------------------------------------------------------------
# 1. CONFIGURATION & STYLE ULTRA-CLEAN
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

    html, body, [class*="css"] { font-family: 'Plus Jakarta Sans', sans-serif; }
    .stApp { background: linear-gradient(160deg, #090d16 0%, #111827 50%, #090d16 100%); color: #f8fafc; }
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    .top-banner {
        background: linear-gradient(120deg, rgba(16, 185, 129, 0.18), rgba(59, 130, 246, 0.15));
        border: 1px solid rgba(16, 185, 129, 0.35);
        border-radius: 20px; padding: 22px 28px; margin-bottom: 22px;
        display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px;
    }
    .app-name { font-size: 1.75rem; font-weight: 800; color: #ffffff; letter-spacing: -0.02em; margin: 0; }
    .app-desc { color: #94a3b8; font-size: 0.92rem; margin: 4px 0 0 0; }
    .status-pill {
        background: rgba(16, 185, 129, 0.2); color: #34d399;
        border: 1px solid #10b981; padding: 6px 14px; border-radius: 999px; font-size: 0.8rem; font-weight: 700;
    }

    .stat-box {
        background: rgba(30, 41, 59, 0.55); border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px; padding: 16px 20px; text-align: center;
    }
    .stat-title { color: #94a3b8; font-size: 0.8rem; font-weight: 600; text-transform: uppercase; }
    .stat-num { font-size: 1.7rem; font-weight: 800; color: #ffffff; margin-top: 4px; }

    .player-card {
        background: rgba(15, 23, 42, 0.85); border: 1px solid rgba(148, 163, 184, 0.15);
        border-radius: 14px; padding: 12px 16px; margin-bottom: 10px;
        display: flex; justify-content: space-between; align-items: center;
    }
    .badge-ok { background: rgba(16, 185, 129, 0.2); color: #34d399; padding: 4px 10px; border-radius: 8px; font-size: 0.78rem; font-weight: 700; }
    .badge-warn { background: rgba(239, 68, 68, 0.2); color: #f87171; padding: 4px 10px; border-radius: 8px; font-size: 0.78rem; font-weight: 700; }

    div[role="radiogroup"] {
        background: rgba(15, 23, 42, 0.8); padding: 8px 14px; border-radius: 14px; border: 1px solid rgba(255, 255, 255, 0.08);
    }
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------------------------------
# 2. DONNÉES PAR DÉFAUT & INITIALISATION DE SESSION
# -------------------------------------------------------------------------
DONNEES_DEFAUT = [
    {"Num": 1,  "Nom": "Y. Bounou",      "Poste": "Gardien",   "Note": 8.5, "Forme": 95, "Buts": 0,  "Passes": 0, "Titulaire": True},
    {"Num": 2,  "Nom": "A. Hakimi",      "Poste": "Défenseur", "Note": 8.8, "Forme": 92, "Buts": 4,  "Passes": 7, "Titulaire": True},
    {"Num": 5,  "Nom": "N. Aguerd",      "Poste": "Défenseur", "Note": 8.0, "Forme": 88, "Buts": 2,  "Passes": 1, "Titulaire": True},
    {"Num": 6,  "Nom": "R. Saïss",       "Poste": "Défenseur", "Note": 7.6, "Forme": 64, "Buts": 1,  "Passes": 0, "Titulaire": True},
    {"Num": 3,  "Nom": "N. Mazraoui",    "Poste": "Défenseur", "Note": 8.1, "Forme": 89, "Buts": 1,  "Passes": 4, "Titulaire": True},
    {"Num": 4,  "Nom": "S. Amrabat",     "Poste": "Milieu",    "Note": 8.4, "Forme": 91, "Buts": 0,  "Passes": 3, "Titulaire": True},
    {"Num": 8,  "Nom": "A. Ounahi",      "Poste": "Milieu",    "Note": 8.2, "Forme": 87, "Buts": 3,  "Passes": 5, "Titulaire": True},
    {"Num": 10, "Nom": "B. Díaz",        "Poste": "Milieu",    "Note": 8.9, "Forme": 96, "Buts": 7,  "Passes": 8, "Titulaire": True},
    {"Num": 7,  "Nom": "H. Ziyech",      "Poste": "Attaquant", "Note": 8.2, "Forme": 72, "Buts": 6,  "Passes": 9, "Titulaire": True},
    {"Num": 9,  "Nom": "Y. En-Nesyri",   "Poste": "Attaquant", "Note": 8.1, "Forme": 90, "Buts": 11, "Passes": 2, "Titulaire": True},
    {"Num": 11, "Nom": "A. Ezzalzouli",  "Poste": "Attaquant", "Note": 7.9, "Forme": 93, "Buts": 5,  "Passes": 4, "Titulaire": True},
    {"Num": 15, "Nom": "Chadi Riad",     "Poste": "Défenseur", "Note": 7.8, "Forme": 94, "Buts": 1,  "Passes": 0, "Titulaire": False},
    {"Num": 17, "Nom": "B. El Khannouss","Poste": "Milieu",    "Note": 8.2, "Forme": 95, "Buts": 3,  "Passes": 6, "Titulaire": False},
    {"Num": 19, "Nom": "A. El Kaabi",    "Poste": "Attaquant", "Note": 8.5, "Forme": 94, "Buts": 13, "Passes": 2, "Titulaire": False},
    {"Num": 21, "Nom": "S. Rahimi",      "Poste": "Attaquant", "Note": 8.6, "Forme": 97, "Buts": 9,  "Passes": 6, "Titulaire": False},
]

if "df_equipe" not in st.session_state:
    st.session_state.df_equipe = pd.DataFrame(DONNEES_DEFAUT)

# -------------------------------------------------------------------------
# 3. EN-TÊTE SIMPLE & ÉLÉGANT
# -------------------------------------------------------------------------
st.markdown("""
<div class="top-banner">
    <div>
        <h1 class="app-name">⚽ CoachVision Pro</h1>
        <p class="app-desc">Importez vos données réelles, modifiez l'effectif en direct et pilotez votre tactique sur le terrain.</p>
    </div>
    <div class="status-pill">● DONNÉES DYNAMIQUES ACTIVES</div>
</div>
""", unsafe_allow_html=True)

# -------------------------------------------------------------------------
# 4. SOURCE DE DONNÉES (IMPORT CSV / ÉDITION EN DIRECT)
# -------------------------------------------------------------------------
with st.expander("📂 Source des Données (Importer un fichier CSV ou Modifier en direct)", expanded=False):
    c_up1, c_up2 = st.columns([2, 1])
    with c_up1:
        fichier_csv = st.file_uploader(
            "Importer vos statistiques de joueurs (Format CSV)",
            type=["csv"],
            help="Le fichier doit contenir les colonnes : Num, Nom, Poste, Note, Forme, Buts, Passes, Titulaire"
        )
        if fichier_csv is not None:
            try:
                nouveau_df = pd.read_csv(fichier_csv)
                colonnes_req = {"Num", "Nom", "Poste", "Note", "Forme", "Buts", "Passes", "Titulaire"}
                if colonnes_req.issubset(set(nouveau_df.columns)):
                    st.session_state.df_equipe = nouveau_df
                    st.success("✅ Fichier chargé avec succès ! Le terrain et les statistiques ont été mis à jour.")
                else:
                    st.error(f"Colonnes manquantes. Votre CSV doit contenir : {', '.join(colonnes_req)}")
            except Exception as e:
                st.error(f"Erreur de lecture du fichier : {e}")

    with c_up2:
        st.markdown("**Besoin d'un modèle CSV ?**")
        modele_csv = pd.DataFrame(DONNEES_DEFAUT).to_csv(index=False).encode("utf-8-sig")
        st.download_button(
            label="📥 Télécharger le modèle CSV",
            data=modele_csv,
            file_name="modele_effectif_football.csv",
            mime="text/csv",
            use_container_width=True
        )
        if st.button("🔄 Réinitialiser les données par défaut", use_container_width=True):
            st.session_state.df_equipe = pd.DataFrame(DONNEES_DEFAUT)
            st.rerun()

    st.markdown("#### ✏️ Éditeur Rapide (Cliquez dans une cellule pour modifier)")
    df_edite = st.data_editor(
        st.session_state.df_equipe,
        num_rows="dynamic",
        use_container_width=True,
        key="editeur_effectif"
    )
    st.session_state.df_equipe = df_edite

df = st.session_state.df_equipe

# -------------------------------------------------------------------------
# 5. CONTRÔLES RAPIDES EN HAUT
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
# 6. ZONE PRINCIPALE : TERRAIN À GAUCHE | GESTION SIMPLE À DROITE
# -------------------------------------------------------------------------
col_terrain, col_droite = st.columns([1.6, 1])

with col_terrain:
    # Sélection automatique des 11 titulaires depuis la table dynamique
    titulaires_df = df[df["Titulaire"] == True].head(11)
    if len(titulaires_df) < 11:
        titulaires_df = df.head(11)

    if formation == "4-3-3 Attaque":
        positions = [(6, 50), (26, 14), (22, 38), (22, 62), (26, 86), (48, 28), (43, 50), (52, 72), (78, 16), (84, 50), (78, 84)]
    elif formation == "4-2-3-1 Équilibre":
        positions = [(6, 50), (26, 14), (22, 38), (22, 62), (26, 86), (44, 36), (44, 64), (66, 18), (68, 50), (66, 82), (86, 50)]
    else:
        positions = [(6, 50), (24, 24), (22, 50), (24, 76), (50, 12), (46, 34), (48, 50), (54, 66), (50, 88), (82, 36), (84, 64)]

    fig = go.Figure()
    fig.add_shape(type="rect", x0=0, y0=0, x1=100, y1=100, fillcolor="#064e3b", line=dict(color="#10b981", width=2.5))
    fig.add_shape(type="line", x0=50, y0=0, x1=50, y1=100, line=dict(color="rgba(255,255,255,0.4)", width=2))
    fig.add_shape(type="circle", x0=40, y0=40, x1=60, y1=60, line=dict(color="rgba(255,255,255,0.4)", width=2))
    fig.add_shape(type="rect", x0=0, y0=22, x1=15, y1=78, line=dict(color="rgba(255,255,255,0.4)", width=2))
    fig.add_shape(type="rect", x0=85, y0=22, x1=100, y1=78, line=dict(color="rgba(255,255,255,0.4)", width=2))

    nb_joueurs = min(len(titulaires_df), len(positions))
    xs = [positions[i][0] for i in range(nb_joueurs)]
    ys = [positions[i][1] for i in range(nb_joueurs)]
    noms = [f"{int(titulaires_df.iloc[i]['Num'])}. {titulaires_df.iloc[i]['Nom']}" for i in range(nb_joueurs)]
    notes = [titulaires_df.iloc[i]['Note'] for i in range(nb_joueurs)]
    formes = [titulaires_df.iloc[i]['Forme'] for i in range(nb_joueurs)]
    couleurs = ["#10b981" if f >= 80 else "#ef4444" for f in formes]

    fig.add_trace(go.Scatter(
        x=xs, y=ys,
        mode="markers+text",
        text=noms,
        textposition="top center",
        textfont=dict(color="#ffffff", size=12, family="Plus Jakarta Sans"),
        marker=dict(size=26, color=couleurs, line=dict(color="#ffffff", width=2.5)),
        hovertemplate="<b>%{text}</b><br>Note : %{customdata[0]}/10<br>Forme : %{customdata[1]}%<extra></extra>",
        customdata=list(zip(notes, formes))
    ))

    fig.update_layout(
        xaxis=dict(range=[-2, 102], visible=False),
        yaxis=dict(range=[-4, 106], visible=False),
        plot_bgcolor="#090d16",
        paper_bgcolor="rgba(0,0,0,0)",
        height=500,
        margin=dict(l=5, r=5, t=5, b=5)
    )
    st.plotly_chart(fig, use_container_width=True)

with col_droite:
    # KPIs dynamiques calculés depuis les vraies données
    note_moy = df["Note"].mean()
    forme_moy = df["Forme"].mean()
    total_buts = int(df["Buts"].sum())

    k1, k2, k3 = st.columns(3)
    with k1:
        st.markdown(f'<div class="stat-box"><div class="stat-title">Note Moy.</div><div class="stat-num" style="color:#34d399;">{note_moy:.1f}</div></div>', unsafe_allow_html=True)
    with k2:
        st.markdown(f'<div class="stat-box"><div class="stat-title">Forme</div><div class="stat-num" style="color:#38bdf8;">{forme_moy:.0f}%</div></div>', unsafe_allow_html=True)
    with k3:
        st.markdown(f'<div class="stat-box"><div class="stat-title">Buts</div><div class="stat-num">{total_buts}</div></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("#### 🔄 Remplacement en Direct sur le Terrain")

    liste_titulaires = df[df["Titulaire"] == True]["Nom"].tolist()
    liste_remplacants = df[df["Titulaire"] == False]["Nom"].tolist()

    if liste_titulaires and liste_remplacants:
        s_col1, s_col2 = st.columns(2)
        with s_col1:
            sortant = st.selectbox("Joueur sortant", liste_titulaires)
        with s_col2:
            entrant = st.selectbox("Remplaçant", liste_remplacants)

        if st.button("✅ Valider le Changement", use_container_width=True, type="primary"):
            st.session_state.df_equipe.loc[st.session_state.df_equipe["Nom"] == sortant, "Titulaire"] = False
            st.session_state.df_equipe.loc[st.session_state.df_equipe["Nom"] == entrant, "Titulaire"] = True
            st.rerun()
    else:
        st.info("Ajoutez des titulaires et remplaçants dans l'éditeur ci-dessus.")

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("#### 📋 État de Forme des Titulaires")

    for _, j in titulaires_df.head(5).iterrows():
        badge = f'<span class="badge-ok">Forme {int(j["Forme"])}%</span>' if j["Forme"] >= 80 else f'<span class="badge-warn">Fatigué ({int(j["Forme"])}%)</span>'
        st.markdown(f"""
        <div class="player-card">
            <div>
                <b style="color:#fff;">#{int(j['Num'])} {j['Nom']}</b>
                <span style="color:#94a3b8; font-size:0.82rem;"> • {j['Poste']}</span>
            </div>
            <div>{badge}</div>
        </div>
        """, unsafe_allow_html=True)
