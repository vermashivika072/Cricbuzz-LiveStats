import streamlit as st

def show_home():
    st.markdown("<h1 style='text-align: center;'>🏏 Cricbuzz Analytics Dashboard</h1>", unsafe_allow_html=True)
    
    st.markdown("""
        <div style='background-color: #111; padding: 20px; border-radius: 15px; border-left: 5px solid #A020F0; margin-bottom: 20px;'>
            <h3>Welcome to the Next-Gen Cricket Insights Platform</h3>
            <p style='color: #888;'>Explore live scores, manage player registries, and run complex SQL analytics with ease.</p>
        </div>
    """, unsafe_allow_html=True)

    # Statistical Row
    c1, c2, c3 = st.columns(3)
    c1.metric(label="Live Match Feed", value="Active", delta="Ready")
    c2.metric(label="Database Players", value="150+", delta="Updated")
    c3.metric(label="Server Status", value="99.9%", delta="Online")