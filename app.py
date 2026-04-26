import streamlit as st
import pandas as pd
from modules.home import show_home
from modules.live_matches import show_live_matches
from modules.sql_queries import show_sql_queries
from modules.crud_operations import show_crud
from modules.top_stats import show_top_stats

# --- 1. PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Cricbuzz LiveStats Dashboard",
    page_icon="🏏",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- 2. ADVANCED NEON PURPLE THEME (CSS) ---
st.markdown("""
    <style>
    .stApp {
        background-color: #050505;
        color: #FFFFFF;
    }
    
    h1, h2, h3 {
        color: #A020F0 !important;
        text-shadow: 0 0 10px rgba(160, 32, 240, 0.5);
    }

    [data-testid="stSidebar"] {
        background-color: #0f0f0f;
        border-right: 1px solid #333;
    }

    div[data-testid="stMetricValue"] {
        background: linear-gradient(145deg, #111111, #1a1a1a);
        padding: 20px;
        border-radius: 15px;
        border: 1px solid #A020F0;
        color: #A020F0 !important;
    }

    .stButton>button {
        width: 100%;
        background-color: #6A0DAD;
        color: white;
        border-radius: 10px;
        border: none;
        font-weight: bold;
    }
    .stButton>button:hover {
        background-color: #A020F0;
        box-shadow: 0 0 15px #A020F0;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 3. SIDEBAR NAVIGATION ---
with st.sidebar:
    st.title("💜 Navigation")
    st.markdown("---")
    
    page = st.radio(
        "Explore Dashboard:",
        ["🏠 Home", "🏏 Live Matches", "🔍 SQL Analytics", "🛠️ CRUD Operations", "📊 Top Stats"],
        index=0
    )
    
    st.markdown("---")
    st.info("**Project:** Cricbuzz Analytics\n**Role:** Data / ML Intern")

# --- 4. ROUTING LOGIC ---
if "Home" in page:
    show_home()
elif "Live" in page:
    show_live_matches()
elif "SQL" in page:
    show_sql_queries()
elif "CRUD" in page:
    show_crud()
elif "Stats" in page:
    show_top_stats()

# --- 5. FOOTER ---
st.markdown("---")
st.markdown(
    "<p style='text-align: center; color: #555;'>Cricbuzz LiveStats Dashboard | Data Analytics Project | 2026</p>", 
    unsafe_allow_html=True
)
