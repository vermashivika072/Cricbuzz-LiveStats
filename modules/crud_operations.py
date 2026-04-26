import streamlit as st
import pandas as pd
from utils.db_connection import create_connection

def show_crud():
    st.markdown("<h2 style='text-align: center;'>🛠️ Player Database Management</h2>", unsafe_allow_html=True)
    conn = create_connection()
    
    # Do parts mein screen divide karein
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.subheader("➕ Add Player")
        with st.form("add_form", clear_on_submit=True):
            n = st.text_input("Name")
            t = st.selectbox("Team", ["India", "Australia", "England", "Pakistan", "NZ"])
            r = st.selectbox("Role", ["Batsman", "Bowler", "All-rounder"])
            run = st.number_input("Runs", min_value=0)
            wkt = st.number_input("Wickets", min_value=0)
            if st.form_submit_button("Save"):
                cursor = conn.cursor()
                cursor.execute("INSERT INTO players (name,team,role,runs,wickets) VALUES (?,?,?,?,?)",(n,t,r,run,wkt))
                conn.commit()
                st.success("Added!")
                st.rerun()

    with col2:
        st.subheader("📋 Current Registry")
        df = pd.read_sql_query("SELECT name, team, role, runs, wickets FROM players", conn)
        st.dataframe(df, use_container_width=True, height=450)
    conn.close()