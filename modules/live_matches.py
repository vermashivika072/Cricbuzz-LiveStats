import streamlit as st
from utils.api_client import get_live_matches

def show_live_matches():
    st.title("⚡ Live Match Scorecards")
    st.write("Real-time data fetched from Cricbuzz API.")
    
    if st.button("Fetch Latest Scores"):
        with st.spinner("Connecting to Cricbuzz..."):
            data = get_live_matches()
            
            if data and 'typeMatches' in data:
                for match_type in data['typeMatches']:
                    st.subheader(f"Category: {match_type['matchType']}")
                    for series in match_type.get('seriesMatches', []):
                        if 'seriesAdWrapper' in series:
                            for match in series['seriesAdWrapper'].get('matches', []):
                                m_info = match['matchInfo']
                                with st.container():
                                    st.markdown(f"### {m_info['team1']['teamName']} vs {m_info['team2']['teamName']}")
                                    st.write(f"**Status:** {m_info['status']}")
                                    st.divider()
            else:
                st.error("No live matches found or API limit reached.")