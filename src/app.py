import streamlit as st
from datetime import datetime, timedelta
import pandas as pd

from db import get_history, get_user_profile
from llm import get_cycle_insights
from styles import get_custom_styles

# --- UI CONFIGURATION ---
st.set_page_config(
    page_title="Flowly",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown(get_custom_styles(), unsafe_allow_html=True)

# --- SESSION STATE INIT ---
if "insights" not in st.session_state:
    st.session_state.insights = None

# --- MAIN CONTENT ---
st.title("Flowly Dashboard ✨")

history = get_history()
profile = get_user_profile()

# --- EMPTY STATE ---
if not history:
    st.markdown("""
        <div style="background-color: #FFF0F3; padding: 25px; 
             border-radius: 20px; border: 1px solid #FFD1DC;">
            <h2 style="color: #D63384; margin-top: 0;">Welcome, Goddess! 🌸</h2>
            <p style="color: #4A4A4A; font-size: 1.1rem;">
                Navigate to the <b>Calendar</b> page and log your most recent period.
            </p>
            <p style="font-style: italic; color: #888;">
                Note: Gemma 3 needs at least one entry to begin predicting.
            </p>
        </div>
    """, unsafe_allow_html=True)
    st.image(
        "https://img.freepik.com/free-vector/wellness-woman-concept-illustration_114360-12053.jpg",
        width=500
    )

else:
    col1, col2 = st.columns([2, 1])

    with col1:
        st.subheader("Current Cycle Status")

        if st.button("✨ Sync with Gemma AI"):
            with st.spinner("Analyzing your rhythm..."):
                # ✅ Store in session state so col2 can access it
                st.session_state.insights = get_cycle_insights(profile, history)

        # ✅ Display insights if they exist (persists after button click)
        if st.session_state.insights:
            insights = st.session_state.insights

            st.markdown(f"""
                <div style="background: white; padding: 20px; border-radius: 15px; 
                     box-shadow: 0 4px 10px rgba(0,0,0,0.05); 
                     border-left: 5px solid #FF85A2;">
                    <h4 style="margin:0; color: #888; 
                         text-transform: uppercase; font-size: 0.8rem;">
                         Current Phase
                    </h4>
                    <h1 style="margin:0; color: #D63384;">
                        {insights.get('phase', 'Analyzing...')}
                    </h1>
                </div>
            """, unsafe_allow_html=True)

            st.write("")
            st.info(f"**The Vibe:** {insights.get('vibe_message')}")

            with st.expander("🩺 View Health Analysis"):
                st.write(insights.get('health_check'))
                st.caption(f"⚠️ {insights.get('safety_disclaimer')}")

        # ✅ Recent logs table
        st.write("### Recent Logs")
        df = pd.DataFrame(history).tail(3)
        if not df.empty:
            # Guard: only show columns that actually exist
            available_cols = [c for c in ['date', 'flow', 'moods'] if c in df.columns]
            st.table(df[available_cols])

    with col2:
        st.markdown("### Understanding Your Cycle")
        st.caption("Each phase has unique hormonal changes.")

        # ✅ FIXED: Calculate actual next period prediction
        last_date_str = history[-1]['date']
        avg_cycle = profile.get('avg_cycle', 28)

        # Use AI prediction if available, else calculate manually
        if st.session_state.insights:
            next_period = st.session_state.insights.get('next_period', 'Need more data')
        else:
            try:
                last_date = datetime.strptime(last_date_str, "%Y-%m-%d")
                next_period = (last_date + timedelta(days=avg_cycle)).strftime("%Y-%m-%d")
            except ValueError:
                next_period = "Invalid date format"

        st.markdown(f"""
            <div style="text-align: center; background-color: #fce4ec; 
                padding: 20px; border-radius: 20px;">
                <p style="margin:0; color: #D63384;">Next Period Prediction</p>
                <h2 style="margin:0;">{next_period}</h2>
                <small>Based on your {avg_cycle} day cycle</small>
            </div>
        """, unsafe_allow_html=True)

# --- SIDEBAR FOOTER ---
st.sidebar.markdown("---")
st.sidebar.caption("Powered by Gemma 3 1b & Ollama")
st.sidebar.caption("Privacy First: Your data stays local.")
