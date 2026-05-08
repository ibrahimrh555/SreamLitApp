import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ── Configuration de la page ──────────────────────────────────────────────────
st.set_page_config(
    page_title="Mon App Streamlit",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── CSS personnalisé ──────────────────────────────────────────────────────────
st.markdown("""
<style>
    .main-title {
        font-size: 2.5rem;
        font-weight: 800;
        color: #1a1a2e;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 12px;
        color: white;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.image("https://streamlit.io/images/brand/streamlit-logo-secondary-colormark-darktext.png", width=200)
    st.markdown("---")
    st.header("⚙️ Paramètres")

    n_points = st.slider("Nombre de points", min_value=50, max_value=500, value=200, step=50)
    chart_type = st.selectbox("Type de graphique", ["Ligne", "Barres", "Dispersion", "Aire"])
    show_table = st.checkbox("Afficher le tableau", value=False)

    st.markdown("---")
    st.info("📌 Application démo prête au déploiement sur Streamlit Cloud.")

# ── Génération de données ─────────────────────────────────────────────────────
np.random.seed(42)
dates = pd.date_range(start="2024-01-01", periods=n_points, freq="D")
df = pd.DataFrame({
    "Date": dates,
    "Ventes": np.cumsum(np.random.randn(n_points) * 10 + 5).clip(0),
    "Coûts": np.cumsum(np.random.randn(n_points) * 7 + 3).clip(0),
    "Bénéfice": np.random.randn(n_points) * 15 + 20,
})

# ── Titre principal ───────────────────────────────────────────────────────────
st.markdown('<p class="main-title">🚀 Tableau de Bord</p>', unsafe_allow_html=True)
st.caption("Application Streamlit simple — prête au déploiement")
st.markdown("---")

# ── Métriques ─────────────────────────────────────────────────────────────────
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("📈 Ventes totales", f"{df['Ventes'].sum():,.0f} €", delta=f"+{df['Ventes'].iloc[-1]:.1f}")
with col2:
    st.metric("💰 Coûts totaux", f"{df['Coûts'].sum():,.0f} €", delta=f"+{df['Coûts'].iloc[-1]:.1f}", delta_color="inverse")
with col3:
    st.metric("✅ Bénéfice moyen", f"{df['Bénéfice'].mean():,.1f} €")
with col4:
    st.metric("📅 Jours analysés", f"{n_points}")

st.markdown("---")

# ── Graphique principal ───────────────────────────────────────────────────────
st.subheader("📊 Évolution dans le temps")

if chart_type == "Ligne":
    fig = px.line(df, x="Date", y=["Ventes", "Coûts"], color_discrete_sequence=["#667eea", "#f093fb"])
elif chart_type == "Barres":
    fig = px.bar(df, x="Date", y="Ventes", color_discrete_sequence=["#667eea"])
elif chart_type == "Dispersion":
    fig = px.scatter(df, x="Ventes", y="Bénéfice", color="Coûts", color_continuous_scale="Viridis")
else:  # Aire
    fig = px.area(df, x="Date", y=["Ventes", "Coûts"], color_discrete_sequence=["#667eea", "#f093fb"])

fig.update_layout(
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
    font=dict(family="sans-serif"),
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
)
st.plotly_chart(fig, use_container_width=True)

# ── Tableau de données ────────────────────────────────────────────────────────
if show_table:
    st.subheader("📋 Données brutes")
    st.dataframe(df.style.highlight_max(axis=0, color="#d4f1c4"), use_container_width=True)

# ── Pied de page ──────────────────────────────────────────────────────────────
st.markdown("---")
st.caption("Fait avec ❤️ — Streamlit · Plotly · Pandas")