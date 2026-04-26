import streamlit as st
import pandas as pd
from utils.db_connection import create_connection

def show_top_stats():
    st.title("📊 Top Statistics Visualizations")
    conn = create_connection()
    df = pd.read_sql_query("SELECT name, runs, wickets FROM players", conn)
    
    if not df.empty:
        st.subheader("Top Run Scorers")
        st.bar_chart(df.set_index('name')['runs'])
        
        st.subheader("Top Wicket Takers")
        st.bar_chart(df.set_index('name')['wickets'])
    else:
        st.info("No data available to visualize.")
    conn.close()