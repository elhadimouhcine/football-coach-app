# app.py
# -*- coding: utf-8 -*-
"""
نظام دعم قرار المدرب - تحليلات كرة القدم
تشغيل: streamlit run app.py
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ------------------------------------------------------------------
# إعدادات الصفحة
# ------------------------------------------------------------------
st.set_page_config(
    page_title="نظام دعم قرار المدرب",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ------------------------------------------------------------------
# تنسيق CSS (دعم RTL + مظهر عصري)
# ------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700&display=swap');

    html, body, [class*="css"], .stApp, .stMarkdown, p, label, h1, h2, h3, h4, h5, h6, span, div {
        font-family: 'Cairo', sans-serif;
    }
    .stApp { direction: rtl; text-align: right; }
    section[data-testid="stSidebar"] { direction: rtl; text-align: right; }
    section[data-testid="stSidebar"] * { text-align: right; }
    .block-container { padding-top: 1.5rem; }

    .main-title {
        background: linear-gradient(135deg, #0f5132 0%, #198754 60%, #20c997 100%);
        color: #fff; padding: 1.4rem 1.8rem; border-radius: 16px;
        margin-bottom: 1.2rem; box-shadow: 0 6px 18px rgba(25,135,84,.25);
    }
    .main-title h1 { margin: 0; font-size: 2rem; color: #fff; }
    .main-title p { margin: .3rem 0 0 0; opacity: .9; }

    .kpi-card {
        background: linear-gradient(145deg, #ffffff, #f1f8f4);
        border: 1px solid #d6eadf; border-radius: 14px;
        padding: 1rem 1.2rem; text-align: center;
        box-shadow: 0 3px 10px rgba(0,0,0,.06);
    }
    .kpi-card .label { color: #4b5d54; font-size: .95rem; font-weight: 600; }
    .kpi-card .value { color: #0f5132; font-size: 2rem; font-weight: 700; margin-top: .2rem; }

    .alert-card {
        border-radius: 12px; padding: .75rem 1rem; margin-bottom: .6rem;
        border-right: 6px solid; direction: rtl; text-align: right;
    }
    .alert-red    { background: #fdecea; border-color: #dc3545; color: #6b1a21; }
    .alert-orange { background: #fff4e5; border-color: #fd7e14; color: #6b3a07; }
    .alert-green  { background: #e8f6ee; border-color: #198754; color: #0f5132; }
    .tactic-card  { background: #eef4ff; border-color: #0d6efd; color: #0a2e6b; }

    .stTabs [data-baseweb="tab-list"] { gap: 6px; direction: rtl; }
    .stTabs [data-baseweb="tab"] {
        background: #f1f8f4; border-radius: 10px 10px 0 0; padding: 8px 18px; font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ------------------------------------------------------------------
# ثوابت
# ------------------------------------------------------------------
REQUIRED_COLS = [
    "Name", "Position", "Matches", "Minutes", "Goals", "Assists",
    "Pass_Accuracy", "Tackles_Won", "Sprints", "Fitness", "Rating",
]

POS_AR = {"GK": "حارس مرمى", "DEF": "مدافع", "MID": "لاعب وسط", "FWD": "مهاجم"}
FORMATION = {"GK": 1, "DEF": 4, "MID": 3, "FWD": 3}  # تشكيلة 4-3-3

# ------------------------------------------------------------------
# بيانات العينة
# ------------------------------------------------------------------
@st.cache_data
def load_sample_data() -> pd.DataFrame:
    data = [
        # Name,                Pos,   M,  Min,  G, A,  Pass, Tkl, Spr, Fit, Rate
        ("أحمد الشمري",        "GK",  26, 2340, 0, 0, 74.0,  1,  12, 94, 7.2),
        ("محمد البلوشي",       "GK",   8,  720, 0, 0, 70.5,  0,   5, 97, 6.6),
        ("خالد المنصوري",      "DEF", 27, 2430, 2, 3, 86.5, 68,  85, 78, 7.4),
        ("يوسف العتيبي",       "DEF", 25, 2250, 1, 2, 84.0, 74,  92, 91, 7.1),
        ("عمر الحربي",         "DEF", 24, 2160, 3, 4, 81.5, 55, 140, 88, 7.0),
        ("سعيد الدوسري",       "DEF", 22, 1980, 0, 1, 79.0, 61,  98, 72, 6.6),
        ("ماجد الزهراني",      "MID", 27, 2430, 5, 9, 89.0, 52, 120, 76, 7.9),
        ("فهد القحطاني",       "MID", 26, 2200, 4, 7, 87.5, 48, 135, 93, 7.6),
        ("سلمان الغامدي",      "MID", 23, 1890, 6, 5, 83.0, 40, 150, 90, 7.2),
        ("ناصر المطيري",       "MID", 20, 1500, 2, 3, 80.0, 45, 110, 95, 6.8),
        ("عبدالله السبيعي",    "FWD", 27, 2380, 17, 6, 76.0, 14, 170, 92, 8.3),
        ("تركي الشهري",        "FWD", 25, 2050, 11, 8, 78.5, 12, 185, 85, 7.7),
        ("بدر العنزي",         "FWD", 24, 1760,  8, 4, 74.5, 10, 160, 94, 7.1),
        ("راشد الرشيدي",       "FWD", 18, 1100,  4, 2, 72.0,  8, 140, 98, 6.5),
        ("زياد الحمدان",       "DEF", 15, 1210, 1, 0, 80.5, 38,  75, 96, 6.4),
    ]
    return pd.DataFrame(
        data,
        columns=["Name", "Position", "Matches", "Minutes", "Goals", "Assists",
                 "Pass_Accuracy", "Tackles_Won", "Sprints", "Fitness", "Rating"],
    )


def validate_and_clean(df: pd.DataFrame):
    """تحقق من الأعمدة وتنظيف البيانات."""
    df = df.copy()
    df.columns = [c.strip() for c in df.columns]
    # دعم اسم العمود "Fitness %" أو "Fitness_%"
    df = df.rename(columns={"Fitness %": "Fitness", "Fitness_%": "Fitness", "Fitness_Pct": "Fitness"})
    missing = [c for c in REQUIRED_COLS if c not in df.columns]
    if missing:
        return None, f"أعمدة ناقصة في الملف: {', '.join(missing)}"

    numeric = [c for c in REQUIRED_COLS if c not in ("Name", "Position")]
    for c in numeric:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df.dropna(subset=numeric + ["Name", "Position"]).reset_index(drop=True)
    df["Position"] = df["Position"].astype(str).str.strip().str.upper()

    # توحيد المراكز (يدعم الأسماء العربية أيضاً)
    ar_map = {"حارس مرمى": "GK", "حارس": "GK", "مدافع": "DEF",
              "لاعب وسط": "MID", "وسط": "MID", "مهاجم": "FWD"}
    df["Position"] = df["Position"].replace(ar_map)
    df = df[df["Position"].isin(POS_AR.keys())].reset_index(drop=True)

    if df.empty:
        return None, "لا توجد بيانات صالحة بعد التنظيف. تأكد من المراكز (GK/DEF/MID/FWD)."
    return df, None


# ------------------------------------------------------------------
# منطق القرار
# ------------------------------------------------------------------
def compute_readiness(df: pd.DataFrame, w_rating: float, w_fitness: float) -> pd.DataFrame:
    df = df.copy()
    rating_norm = df["Rating"] / 10 * 100
    total = (w_rating + w_fitness) or 1
    df["Readiness"] = (rating_norm * w_rating + df["Fitness"] * w_fitness) / total
    df["Readiness"] = df["Readiness"].round(1)
    df["Contributions"] = df["Goals"] + df["Assists"]
    df["Pos_AR"] = df["Position"].map(POS_AR)
    return df


def pick_starting_xi(df: pd.DataFrame, formation: dict) -> pd.DataFrame:
    parts = []
    for pos, n in formation.items():
        parts.append(df[df["Position"] == pos].nlargest(n, "Readiness"))
    return pd.concat(parts) if parts else df.head(0)


def build_alerts(df: pd.DataFrame, fit_threshold: float, minutes_threshold: float):
    alerts = []
    for _, p in df.iterrows():
        reasons, level = [], "orange"
        if p["Fitness"] < 70:
            reasons.append(f"لياقة منخفضة جداً ({p['Fitness']:.0f}%)")
            level = "red"
        elif p["Fitness"] < fit_threshold:
            reasons.append(f"لياقة دون الحد الآمن ({p['Fitness']:.0f}%)")
        if p["Minutes"] >= minutes_threshold:
            reasons.append(f"ضغط دقائق مرتفع ({int(p['Minutes'])} دقيقة)")
            if p["Fitness"] < fit_threshold:
                level = "red"
        if reasons:
            advice = "يُنصح بالراحة أو تدوير اللاعب." if level == "red" else "يُنصح بمراقبة الحمل التدريبي."
            alerts.append((level, p["Name"], p["Pos_AR"], " • ".join(reasons), advice))
    alerts.sort(key=lambda x: 0 if x[0] == "red" else 1)
    return alerts


def tactical_suggestions(df: pd.DataFrame):
    tips = []
    avg_pass = df["Pass_Accuracy"].mean()
    n_def_mid = max(len(df[df["Position"].isin(["DEF", "MID"])]), 1)
    tackles_pm = df[df["Position"].isin(["DEF", "MID"])]["Tackles_Won"].sum() / max(df["Matches"].mean(), 1) / n_def_mid
    goals_per_match = df["Goals"].sum() / max(df["Matches"].max(), 1)
    fwd = df[df["Position"] == "FWD"]
    fwd_goals = fwd["Goals"].sum()
    avg_fit = df["Fitness"].mean()
    avg_sprints = df["Sprints"].mean()
    defenders = df[df["Position"] == "DEF"]

    # دقة التمرير
    if avg_pass < 80:
        tips.append(("orange", "دقة التمرير منخفضة",
                     f"متوسط دقة التمرير {avg_pass:.1f}%. يُنصح بتمارين الاستحواذ والتمرير القصير تحت الضغط واللعب بثلاثي وسط أكثر هدوءاً في بناء الهجمة."))
    elif avg_pass >= 85:
        tips.append(("green", "بناء لعب ممتاز",
                     f"متوسط دقة التمرير {avg_pass:.1f}%. يمكن الاعتماد على الاستحواذ والضغط العالي لفرض أسلوب اللعب."))

    # الضعف الدفاعي
    if not defenders.empty:
        def_rating = defenders["Rating"].mean()
        def_fit = defenders["Fitness"].mean()
        if def_rating < 7.0 or def_fit < 82:
            tips.append(("red", "ضعف دفاعي محتمل",
                         f"متوسط تقييم المدافعين {def_rating:.1f} ولياقتهم {def_fit:.0f}%. يُقترح خط دفاع أعمق، ودعم الوسط بلاعب ارتكاز، وتقليل المخاطرة في الأطراف."))
        else:
            tips.append(("green", "خط دفاع مستقر",
                         f"متوسط تقييم المدافعين {def_rating:.1f} بلياقة {def_fit:.0f}%. يمكن اللعب بخط دفاع متقدم نسبياً."))

    # الفعالية الهجومية
    fwd_per_match = fwd_goals / max(fwd["Matches"].mean(), 1) if not fwd.empty else 0
    if goals_per_match < 1.2 or fwd_per_match < 0.45:
        tips.append(("orange", "حاجة لتحسين الفعالية الهجومية",
                     "معدل التسجيل أقل من المطلوب. ركّز على تدريبات إنهاء الهجمات، والتسديد من داخل المنطقة، وزيادة الحضور في الصندوق."))
    else:
        tips.append(("green", "فعالية هجومية عالية",
                     f"المهاجمون يسجلون بمعدل جيد ({fwd_per_match:.2f} هدف/مباراة لكل مهاجم). حافظ على الضغط العالي واللعب المباشر."))

    # اللياقة العامة
    if avg_fit < 85:
        tips.append(("red", "لياقة الفريق العامة منخفضة",
                     f"متوسط اللياقة {avg_fit:.0f}%. خفّف الحمل التدريبي وأضف جلسات استشفاء قبل المباراة القادمة."))

    # الجهد البدني
    if avg_sprints < 100:
        tips.append(("orange", "كثافة الركض متدنية",
                     "عدد الانطلاقات السريعة أقل من المعتاد؛ فكّر في رفع الإيقاع البدني وتمارين السرعة."))

    # القتال على الكرة
    if tackles_pm < 1.2:
        tips.append(("orange", "افتكاك الكرة محدود",
                     "نجاح الافتكاك لدى الدفاع والوسط ضعيف نسبياً؛ يُنصح بتعزيز الضغط الجماعي بعد فقدان الكرة."))

    return tips


def render_alert(level, title, body, extra=""):
    cls = {"red": "alert-red", "orange": "alert-orange", "green": "alert-green"}.get(level, "alert-green")
    icon = {"red": "🔴", "orange": "🟠", "green": "🟢"}.get(level, "🟢")
    extra_html = f"<div style='margin-top:.2rem;font-size:.9rem;opacity:.85'>{extra}</div>" if extra else ""
    st.markdown(
        f"<div class='alert-card {cls}'><b>{icon} {title}</b><br>{body}{extra_html}</div>",
        unsafe_allow_html=True,
    )


def kpi(col, label, value):
    col.markdown(
        f"<div class='kpi-card'><div class='label'>{label}</div><div class='value'>{value}</div></div>",
        unsafe_allow_html=True,
    )


# ------------------------------------------------------------------
# الشريط الجانبي
# ------------------------------------------------------------------
st.sidebar.markdown("## ⚙️ لوحة التحكم")

uploaded = st.sidebar.file_uploader("📂 رفع ملف بيانات الفريق (CSV)", type=["csv"])

template = load_sample_data().to_csv(index=False).encode("utf-8-sig")
st.sidebar.download_button(
    "⬇️ تحميل نموذج CSV", template, "team_template.csv", "text/csv",
    help="استخدم هذا الملف كقالب لبياناتك الخاصة",
)

df_raw = load_sample_data()
source_label = "بيانات تجريبية"
if uploaded is not None:
    try:
        try:
            raw = pd.read_csv(uploaded, encoding="utf-8-sig")
        except UnicodeDecodeError:
            uploaded.seek(0)
            raw = pd.read_csv(uploaded, encoding="cp1256")
        cleaned, err = validate_and_clean(raw)
        if err:
            st.sidebar.error(err)
            st.sidebar.info("تم استخدام البيانات التجريبية.")
        else:
            df_raw, source_label = cleaned, f"ملف مرفوع ({uploaded.name})"
            st.sidebar.success(f"تم تحميل {len(df_raw)} لاعب بنجاح ✅")
    except Exception as e:
        st.sidebar.error(f"تعذّرت قراءة الملف: {e}")
else:
    st.sidebar.caption("الأعمدة المطلوبة: " + ", ".join(REQUIRED_COLS))

st.sidebar.markdown("---")
st.sidebar.markdown("### 🎯 معايير القرار")
w_rating = st.sidebar.slider("وزن التقييم الفني", 0, 100, 60, 5, format="%d%%")
w_fitness = 100 - w_rating
st.sidebar.caption(f"وزن اللياقة البدنية: {w_fitness}%")
fit_threshold = st.sidebar.slider("حد اللياقة الآمن (%)", 60, 95, 80)
minutes_threshold = st.sidebar.slider("حد الدقائق المرتفعة", 1500, 3000, 2300, 50)

st.sidebar.markdown("---")
pos_filter = st.sidebar.multiselect(
    "🧩 تصفية حسب المركز",
    options=list(POS_AR.keys()),
    default=list(POS_AR.keys()),
    format_func=lambda x: POS_AR[x],
)

df_all = compute_readiness(df_raw, w_rating, w_fitness)
df = df_all[df_all["Position"].isin(pos_filter)] if pos_filter else df_all

# ------------------------------------------------------------------
# العنوان
# ------------------------------------------------------------------
st.markdown(
    f"""
    <div class='main-title'>
        <h1>⚽ نظام دعم قرار المدرب</h1>
        <p>تحليلات أداء الفريق وجاهزية اللاعبين • المصدر: {source_label}</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ------------------------------------------------------------------
# مؤشرات الفريق
# ------------------------------------------------------------------
k1, k2, k3, k4 = st.columns(4)
kpi(k1, "⭐ متوسط تقييم الفريق", f"{df_all['Rating'].mean():.2f} / 10")
kpi(k2, "🥅 إجمالي الأهداف", f"{int(df_all['Goals'].sum())}")
kpi(k3, "🎯 متوسط دقة التمرير", f"{df_all['Pass_Accuracy'].mean():.1f}%")
kpi(k4, "💪 متوسط اللياقة", f"{df_all['Fitness'].mean():.1f}%")
st.markdown("<br>", unsafe_allow_html=True)

# ------------------------------------------------------------------
# التبويبات
# ------------------------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs(
    ["🧠 محرك قرار المدرب", "📊 الرسوم التفاعلية", "🆚 مقارنة لاعبين", "📋 بيانات اللاعبين"]
)

# ---------------- التبويب 1: محرك القرار ----------------
with tab1:
    st.subheader("🏟️ التشكيلة الأساسية المقترحة (4-3-3)")
    st.caption(f"مبنية على مؤشر الجاهزية = التقييم الفني ({w_rating}%) + اللياقة ({w_fitness}%)")

    xi = pick_starting_xi(df_all, FORMATION)
    order = {"GK": 0, "DEF": 1, "MID": 2, "FWD": 3}
    xi = xi.sort_values(by="Position", key=lambda s: s.map(order))

    c_left, c_right = st.columns([3, 2])

    with c_left:
        # ملعب مبسّط
        pitch = go.Figure()
        pitch.add_shape(type="rect", x0=0, y0=0, x1=100, y1=100,
                        line=dict(color="white", width=2), fillcolor="#2e8b57", layer="below")
        pitch.add_shape(type="line", x0=0, y0=50, x1=100, y1=50, line=dict(color="white", width=1.5))
        pitch.add_shape(type="circle", x0=40, y0=40, x1=60, y1=60, line=dict(color="white", width=1.5))
        for (x0, x1) in [(25, 75)]:
            pitch.add_shape(type="rect", x0=x0, y0=0, x1=x1, y1=16, line=dict(color="white", width=1.5))
            pitch.add_shape(type="rect", x0=x0, y0=84, x1=x1, y1=100, line=dict(color="white", width=1.5))

        y_levels = {"GK": 8, "DEF": 28, "MID": 55, "FWD": 80}
        xs, ys, texts, hover, colors = [], [], [], [], []
        color_map = {"GK": "#ffc107", "DEF": "#0d6efd", "MID": "#6f42c1", "FWD": "#dc3545"}
        for pos in ["GK", "DEF", "MID", "FWD"]:
            grp = xi[xi["Position"] == pos].reset_index(drop=True)
            n = len(grp)
            for i, (_, p) in enumerate(grp.iterrows()):
                xs.append((i + 1) * 100 / (n + 1))
                ys.append(y_levels[pos])
                texts.append(p["Name"].split(" ")[0])
                hover.append(f"<b>{p['Name']}</b><br>{p['Pos_AR']}<br>الجاهزية: {p['Readiness']}<br>"
                             f"التقييم: {p['Rating']}<br>اللياقة: {p['Fitness']:.0f}%")
                colors.append(color_map[pos])
        pitch.add_trace(go.Scatter(
            x=xs, y=ys, mode="markers+text", text=texts, textposition="bottom center",
            textfont=dict(color="white", size=12, family="Cairo"),
            marker=dict(size=30, color=colors, line=dict(color="white", width=2)),
            hovertext=hover, hoverinfo="text", showlegend=False,
        ))
        pitch.update_xaxes(visible=False, range=[-2, 102], fixedrange=True)
        pitch.update_yaxes(visible=False, range=[-2, 102], fixedrange=True)
        pitch.update_layout(height=520, margin=dict(l=0, r=0, t=10, b=0),
                            plot_bgcolor="#2e8b57", paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(pitch, use_container_width=True)

    with c_right:
        show = xi[["Name", "Pos_AR", "Rating", "Fitness", "Readiness"]].rename(columns={
            "Name": "اللاعب", "Pos_AR": "المركز", "Rating": "التقييم",
            "Fitness": "اللياقة %", "Readiness": "الجاهزية",
        })
        st.dataframe(
            show, hide_index=True, use_container_width=True, height=440,
            column_config={
                "الجاهزية": st.column_config.ProgressColumn("الجاهزية", min_value=0, max_value=100, format="%.1f"),
            },
        )
        # بدلاء مقترحون
        bench = df_all[~df_all["Name"].isin(xi["Name"])].nlargest(3, "Readiness")
        st.markdown("**🪑 أفضل البدلاء:** " + "، ".join(bench["Name"].tolist()))

    st.markdown("---")
    col_a, col_b = st.columns(2)

    with col_a:
        st.subheader("🚨 تنبيهات الإصابة والإرهاق")
        alerts = build_alerts(df_all, fit_threshold, minutes_threshold)
        if alerts:
            for level, name, pos, reasons, advice in alerts:
                render_alert(level, f"{name} ({pos})", reasons, advice)
        else:
            render_alert("green", "لا توجد تنبيهات", "جميع اللاعبين ضمن الحدود الآمنة.")

    with col_b:
        st.subheader("🧩 التوصيات التكتيكية")
        for level, title, body in tactical_suggestions(df_all):
            render_alert(level, title, body)

# ---------------- التبويب 2: الرسوم ----------------
with tab2:
    if df.empty:
        st.warning("لا توجد بيانات بعد تطبيق التصفية.")
    else:
        st.subheader("اللياقة البدنية مقابل التقييم الفني")
        fig_sc = px.scatter(
            df, x="Fitness", y="Rating", color="Pos_AR", size="Minutes",
            hover_name="Name", text="Name",
            hover_data={"Pos_AR": False, "Fitness": ":.0f", "Rating": ":.1f", "Minutes": True},
            labels={"Fitness": "اللياقة البدنية %", "Rating": "التقييم الفني", "Pos_AR": "المركز", "Minutes": "الدقائق"},
            color_discrete_sequence=px.colors.qualitative.Bold,
        )
        fig_sc.update_traces(textposition="top center", textfont_size=10)
        fig_sc.add_vline(x=fit_threshold, line_dash="dash", line_color="red",
                         annotation_text="حد اللياقة", annotation_position="top")
        fig_sc.add_hline(y=df["Rating"].mean(), line_dash="dot", line_color="gray",
                         annotation_text="متوسط التقييم")
        fig_sc.update_layout(height=520, font=dict(family="Cairo"), legend_title_text="المركز",
                             plot_bgcolor="#fafcfb")
        st.plotly_chart(fig_sc, use_container_width=True)
        st.caption("🟢 أعلى يمين الرسم = لاعبون بجاهزية فنية وبدنية عالية • حجم الفقاعة = الدقائق الملعوبة")

        st.markdown("---")
        st.subheader("أفضل المساهمين في الأهداف (أهداف + صناعة)")
        top_n = st.slider("عدد اللاعبين", 3, min(15, len(df)), min(8, len(df))) if len(df) > 3 else len(df)
        top = df.nlargest(top_n, "Contributions").sort_values("Contributions")
        fig_bar = go.Figure()
        fig_bar.add_bar(y=top["Name"], x=top["Goals"], name="أهداف", orientation="h", marker_color="#198754")
        fig_bar.add_bar(y=top["Name"], x=top["Assists"], name="تمريرات حاسمة", orientation="h", marker_color="#0d6efd")
        fig_bar.update_layout(
            barmode="stack", height=max(380, top_n * 45), font=dict(family="Cairo"),
            xaxis_title="المساهمات", yaxis_title="", legend_title_text="",
            plot_bgcolor="#fafcfb", margin=dict(l=10, r=10, t=20, b=10),
        )
        st.plotly_chart(fig_bar, use_container_width=True)

# ---------------- التبويب 3: مقارنة ----------------
with tab3:
    st.subheader("مقارنة مباشرة بين لاعبين")
    names = df_all["Name"].tolist()
    c1, c2 = st.columns(2)
    p1 = c1.selectbox("اللاعب الأول", names, index=0)
    p2 = c2.selectbox("اللاعب الثاني", names, index=min(6, len(names) - 1))

    metrics = {
        "Rating": "التقييم الفني",
        "Fitness": "اللياقة",
        "Pass_Accuracy": "دقة التمرير",
        "Contributions": "المساهمة التهديفية",
        "Sprints": "الانطلاقات",
    }

    # تطبيع كل مقياس إلى 0-100 نسبةً إلى أعلى قيمة في الفريق
    def normalized(player_name):
        row = df_all[df_all["Name"] == player_name].iloc[0]
        vals = []
        for k in metrics:
            mx = df_all[k].max() or 1
            vals.append(round(row[k] / mx * 100, 1))
        return vals, row

    v1, r1 = normalized(p1)
    v2, r2 = normalized(p2)
    cats = list(metrics.values())

    radar = go.Figure()
    for vals, nm, col in [(v1, p1, "#198754"), (v2, p2, "#dc3545")]:
        radar.add_trace(go.Scatterpolar(
            r=vals + [vals[0]], theta=cats + [cats[0]], fill="toself", name=nm,
            line=dict(color=col, width=3), opacity=0.55,
        ))
    radar.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 100], ticksuffix="%")),
        height=520, font=dict(family="Cairo", size=14),
        legend=dict(orientation="h", y=-0.1, x=0.5, xanchor="center"),
        margin=dict(t=30, b=30),
    )

    rc1, rc2 = st.columns([3, 2])
    rc1.plotly_chart(radar, use_container_width=True)

    with rc2:
        cmp_df = pd.DataFrame({
            "المقياس": ["المركز", "التقييم", "اللياقة %", "دقة التمرير %", "أهداف", "تمريرات حاسمة",
                        "الانطلاقات", "الدقائق", "الجاهزية"],
            p1: [r1["Pos_AR"], r1["Rating"], f"{r1['Fitness']:.0f}", f"{r1['Pass_Accuracy']:.1f}",
                 int(r1["Goals"]), int(r1["Assists"]), int(r1["Sprints"]), int(r1["Minutes"]), r1["Readiness"]],
            p2: [r2["Pos_AR"], r2["Rating"], f"{r2['Fitness']:.0f}", f"{r2['Pass_Accuracy']:.1f}",
                 int(r2["Goals"]), int(r2["Assists"]), int(r2["Sprints"]), int(r2["Minutes"]), r2["Readiness"]],
        }).astype(str)
        st.dataframe(cmp_df, hide_index=True, use_container_width=True, height=360)

        if p1 == p2:
            st.info("اختر لاعبين مختلفين للمقارنة.")
        else:
            better = p1 if r1["Readiness"] >= r2["Readiness"] else p2
            st.success(f"✅ الأفضل جاهزيةً حالياً: **{better}**")
    st.caption("القيم في الرادار منسوبة لأعلى قيمة في الفريق لكل مقياس (100% = الأفضل في الفريق).")

# ---------------- التبويب 4: البيانات ----------------
with tab4:
    st.subheader("جدول بيانات اللاعبين")
    table = df_all.rename(columns={
        "Name": "الاسم", "Pos_AR": "المركز", "Matches": "المباريات", "Minutes": "الدقائق",
        "Goals": "الأهداف", "Assists": "التمريرات الحاسمة", "Pass_Accuracy": "دقة التمرير %",
        "Tackles_Won": "الافتكاكات", "Sprints": "الانطلاقات", "Fitness": "اللياقة %",
        "Rating": "التقييم", "Readiness": "الجاهزية",
    }).drop(columns=["Position", "Contributions"]).sort_values("الجاهزية", ascending=False)
    cols_order = ["الاسم", "المركز", "المباريات", "الدقائق", "الأهداف", "التمريرات الحاسمة",
                  "دقة التمرير %", "الافتكاكات", "الانطلاقات", "اللياقة %", "التقييم", "الجاهزية"]
    st.dataframe(
        table[cols_order], hide_index=True, use_container_width=True,
        column_config={
            "اللياقة %": st.column_config.ProgressColumn("اللياقة %", min_value=0, max_value=100, format="%.0f"),
            "الجاهزية": st.column_config.ProgressColumn("الجاهزية", min_value=0, max_value=100, format="%.1f"),
        },
    )
    st.download_button(
        "⬇️ تصدير التحليل (CSV)",
        table[cols_order].to_csv(index=False).encode("utf-8-sig"),
        "team_analysis.csv", "text/csv",
    )

st.markdown("---")
st.caption("⚽ نظام دعم قرار المدرب • صُمم لمساعدة الجهاز الفني على اتخاذ قرارات مبنية على البيانات")
