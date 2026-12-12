
import streamlit as st
from pathlib import Path

from utils.data_loader import load_data
from views.overall_analysis import show_overall_analysis
from views.startup_analysis import show_startup_analysis
from views.investor_analysis import show_investor_analysis


# PAGE CONFIGURATION

st.set_page_config(
    page_title="InVestro | Startup Analytics",
    page_icon="📊",
    layout="wide"
)


# LOAD DATA

df = load_data()


# LOAD CUSTOM CSS

css_path = Path("assets/style.css")

with open(css_path, "r", encoding="utf-8") as f:
    css = f.read()

st.markdown(
    f"<style>{css}</style>",
    unsafe_allow_html=True
)


# INVESTRO HEADER

st.markdown(
    """
    <div class="investro-topbar">
        <div class="investro-logo">IV</div>
        <div>
            <div class="investro-name">InVestro</div>
            <div class="investro-tagline">
                India's Startup Funding & Investment Analytics Platform
            </div>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


# SIDEBAR

st.sidebar.markdown("# InVestro")
st.sidebar.caption(
    "Explore India's startup funding ecosystem"
)

st.sidebar.divider()

options = st.sidebar.selectbox(
    "Select one",
    [
        "Overall Analysis",
        "Startup Analysis",
        "Investor Analysis"
    ]
)


# PAGE NAVIGATION

if options == "Overall Analysis":

    show_overall_analysis(df)

elif options == "Startup Analysis":

    show_startup_analysis(df)

else:

    show_investor_analysis(df)
