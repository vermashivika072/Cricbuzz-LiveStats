import streamlit as st
import pandas as pd
from utils.db_connection import create_connection

def show_sql_queries():
    st.title("🔍 SQL-Based Analytics")
    st.write("Execute pre-defined queries to derive deep sports insights.")

    conn = create_connection()
    questions = {
        "Q1: All Indian Players": "SELECT name, role, team FROM players WHERE team = 'India'",
        "Q2: Top 5 Run Scorers": "SELECT name, team, runs FROM players ORDER BY runs DESC LIMIT 5",
        "Q3: Count players by role": "SELECT role, COUNT(*) as Total FROM players GROUP BY role",
        "Q4: Average runs per team": "SELECT team, AVG(runs) as Average_Runs FROM players GROUP BY team",
        "Q17: Player Performance Score": "SELECT name, (runs * 0.01 + wickets * 2) as score FROM players ORDER BY score DESC",
        "Q25: Full Database Summary": "SELECT COUNT(*) as Total_Players, SUM(runs) as Total_Runs FROM players"
    }

    selected_q = st.selectbox("Choose a Practice Question:", list(questions.keys()))
    if selected_q:
        query = questions[selected_q]
        try:
            df_result = pd.read_sql_query(query, conn)
            st.dataframe(df_result, use_container_width=True)
        except Exception as e:
            st.error(f"SQL Error: {e}")
    conn.close()