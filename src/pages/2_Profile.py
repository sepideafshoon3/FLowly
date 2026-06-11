import streamlit as st
from datetime import datetime
from db import update_user_profile, get_user_profile
from styles import get_custom_styles

# --- PAGE CONFIG ---
st.set_page_config(
    page_title="Flowly | Profile",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown(get_custom_styles(), unsafe_allow_html=True)

# ─────────────────────────────────────────────
# EXTRA PAGE-LEVEL STYLES
# ─────────────────────────────────────────────
st.markdown("""
<style>
/* ── Form section cards ── */
.form-section {
    background: white;
    border: 1px solid #FFD1DC;
    border-radius: 20px;
    padding: 28px 32px;
    box-shadow: 0px 4px 15px rgba(255, 133, 162, 0.08);
    margin-bottom: 20px;
}
.form-section-title {
    color: #D63384;
    font-size: 1.1em;
    font-weight: 700;
    margin-bottom: 18px;
    display: flex;
    align-items: center;
    gap: 8px;
}

/* ── Override Streamlit's default widget borders inside form ── */
div[data-testid="stForm"] {
    border: none !important;
    padding: 0 !important;
    background: transparent !important;
}

/* ── Number inputs ── */
div[data-testid="stNumberInput"] input {
    border: 1.5px solid #FFD1DC !important;
    border-radius: 10px !important;
    color: #D63384 !important;
    background: #FFFAFC !important;
}
div[data-testid="stNumberInput"] input:focus {
    border-color: #FF85A2 !important;
    box-shadow: 0 0 0 3px rgba(255, 133, 162, 0.15) !important;
}

/* ── Selectboxes ── */
div[data-testid="stSelectbox"] > div > div {
    border: 1.5px solid #FFD1DC !important;
    border-radius: 10px !important;
    background: #FFFAFC !important;
}

/* ── Multiselect ── */
div[data-testid="stMultiSelect"] > div {
    border: 1.5px solid #FFD1DC !important;
    border-radius: 10px !important;
    background: #FFFAFC !important;
}
div[data-testid="stMultiSelect"] span[data-baseweb="tag"] {
    background: linear-gradient(90deg, #FF85A2 0%, #FFB6C1 100%) !important;
    border-radius: 20px !important;
    color: white !important;
    font-size: 0.82em !important;
}

/* ── Labels ── */
div[data-testid="stForm"] label {
    color: #888 !important;
    font-size: 0.88em !important;
    font-weight: 500 !important;
}

/* ── Submit button ── */
div[data-testid="stForm"] button[kind="primaryFormSubmit"] {
    background: linear-gradient(90deg, #FF85A2 0%, #FFB6C1 100%) !important;
    border: none !important;
    border-radius: 14px !important;
    color: white !important;
    font-weight: 700 !important;
    font-size: 1em !important;
    padding: 14px !important;
    box-shadow: 0px 4px 15px rgba(255, 133, 162, 0.35) !important;
    transition: all 0.2s ease !important;
}
div[data-testid="stForm"] button[kind="primaryFormSubmit"]:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0px 6px 20px rgba(255, 133, 162, 0.5) !important;
}

/* ── Divider inside form ── */
div[data-testid="stForm"] hr {
    border-color: #FFE4EC !important;
    margin: 8px 0 20px 0 !important;
}

/* ── Cancel button ── */
button[kind="secondary"] {
    border: 1.5px solid #FFD1DC !important;
    border-radius: 10px !important;
    color: #D63384 !important;
    background: white !important;
}
button[kind="secondary"]:hover {
    background: #FFF0F3 !important;
    border-color: #FF85A2 !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
.page-hero {
    background: linear-gradient(90deg, #FF85A2 0%, #FFB6C1 100%);
    border-radius: 18px;
    padding: 22px 32px;
    color: white;
    font-size: 1.6em;
    font-weight: 800;
    margin-bottom: 24px;
    box-shadow: 0px 4px 15px rgba(255, 133, 162, 0.25);
}
.empty-state-card {
    background: #FFF0F3;
    border: 2px dashed #FFB6C1;
    border-radius: 22px;
    padding: 48px 32px;
    text-align: center;
    margin-top: 10px;
}
.empty-state-card h2 { color: #D63384; font-size: 1.4em; margin-bottom: 10px; }
.empty-state-card p  { color: #888; font-size: 0.96em; margin-bottom: 24px; }

.profile-display-card {
    background: white;
    border: 1px solid #FFD1DC;
    border-radius: 20px;
    padding: 28px 32px;
    box-shadow: 0px 4px 15px rgba(255, 133, 162, 0.12);
    margin-bottom: 18px;
}
.profile-display-card h3 {
    color: #D63384; margin-top: 0; margin-bottom: 18px; font-size: 1.2em;
}
.data-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 10px 0;
    border-bottom: 1px solid #FFE4EC;
}
.data-row:last-child { border-bottom: none; }
.data-label { color: #888; font-size: 0.9em; font-weight: 500; }
.data-value { color: #D63384; font-size: 1.05em; font-weight: 700; }

.section-card {
    background: white;
    border: 1px solid #FFD1DC;
    border-radius: 20px;
    padding: 28px 32px;
    box-shadow: 0px 4px 15px rgba(255, 133, 162, 0.12);
    margin-bottom: 18px;
}
.section-card h4 { color: #D63384; margin-top: 0; font-size: 1.1em; }

.info-banner {
    background-color: #FFF0F3;
    border: 1px solid #FFD1DC;
    border-radius: 14px;
    padding: 14px 20px;
    margin-bottom: 20px;
    color: #4A4A4A;
    font-size: 0.93rem;
}
.feedback-warn {
    background-color: #FFF0F3;
    border-left: 4px solid #FF85A2;
    padding: 10px 14px;
    border-radius: 8px;
    color: #D63384;
    font-size: 0.88rem;
    margin-top: 6px;
}
.feedback-ok {
    background-color: #F0FFF4;
    border-left: 4px solid #85FFAB;
    padding: 10px 14px;
    border-radius: 8px;
    color: #2E7D52;
    font-size: 0.88rem;
    margin-top: 6px;
}
.phase-row { font-size: 0.88rem; color: #555; margin: 7px 0; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# UTILITY FUNCTIONS — defined BEFORE use
# ─────────────────────────────────────────────
CURRENT_YEAR = datetime.now().year

def birth_year_to_age(birth_year: int) -> int:
    return CURRENT_YEAR - birth_year

def profile_is_empty(p: dict) -> bool:
    return not p or all(
        p.get(k) in (None, "", 0)
        for k in ("birth_year", "weight", "avg_cycle", "period_days")
    )

def format_contraceptive(val):
    return val if val else "Not specified"

def _safe_index(options: list, value) -> int:
    try:
        return options.index(value)
    except (ValueError, TypeError):
        return 0

def _parse_multiselect(stored: str) -> list:
    if not stored:
        return []
    return [s.strip() for s in stored.split(",") if s.strip()]


# ─────────────────────────────────────────────
# CONSTANTS
# ─────────────────────────────────────────────
CONTRACEPTIVE_OPTIONS = [
    "None", "Combined Pill", "Progestogen-only Pill",
    "Hormonal IUD (Mirena)", "Copper IUD", "Implant",
    "Patch", "Injection", "Condoms only", "Other",
]
CONDITION_OPTIONS = [
    "None", "PCOS", "Endometriosis", "Fibroids",
    "Thyroid disorder", "Diabetes", "Anaemia", "Adenomyosis", "Other"
]
SYMPTOM_OPTIONS = [
    "Cramps", "Bloating", "Headaches", "Mood swings", "Fatigue",
    "Breast tenderness", "Back pain", "Nausea", "Acne",
    "Insomnia", "Food cravings", "Spotting", "Clotting",
]
FLOW_OPTIONS     = ["Very Light", "Light", "Moderate", "Heavy", "Very Heavy", "Irregular"]
ACTIVITY_OPTIONS = ["Sedentary", "Lightly Active", "Moderately Active", "Very Active", "Athlete"]
STRESS_OPTIONS   = ["Very Low", "Low", "Moderate", "High", "Very High"]


# ─────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────
if "show_profile_form" not in st.session_state:
    st.session_state.show_profile_form = False
if "profile_saved" not in st.session_state:
    st.session_state.profile_saved = False
if "live_avg_cycle" not in st.session_state:           # ← NEW
    st.session_state.live_avg_cycle = 28 


# ─────────────────────────────────────────────
# LOAD PROFILE
# ─────────────────────────────────────────────
current = get_user_profile()
is_empty = profile_is_empty(current)


# ─────────────────────────────────────────────
# PAGE HERO
# ─────────────────────────────────────────────
st.markdown('<div class="page-hero">🌸 &nbsp; Your Profile</div>', unsafe_allow_html=True)

# Info banner
st.markdown("""
<div class="info-banner">
💡 <strong>Why does this matter?</strong> Your details help Luna detect patterns like PCOS,
predict your next period more accurately, and personalise cycle-phase insights.
Everything stays 100% local on your device.
</div>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
# STATE 1 — EMPTY STATE
# ─────────────────────────────────────────────
if is_empty and not st.session_state.show_profile_form:
    st.markdown("""
    <div class="empty-state-card">
        <h2>👋 Welcome to Flowly!</h2>
        <p>You haven't added your profile yet.<br>
        Adding your details helps Luna give you smarter, more personalised insights.</p>
    </div>
    """, unsafe_allow_html=True)

    col_btn = st.columns([1, 2, 1])[1]
    with col_btn:
        if st.button("✨ Add My Info", use_container_width=True, type="primary"):
            st.session_state.show_profile_form = True
            st.rerun()


# ─────────────────────────────────────────────
# STATE 2 — FORM STATE
# ─────────────────────────────────────────────
elif st.session_state.show_profile_form or (not is_empty and st.session_state.show_profile_form):

    # Cancel button when editing existing profile
    if not is_empty:
        col_h, col_btn = st.columns([4, 1])
        with col_btn:
            if st.button("✕ Cancel", use_container_width=True):
                st.session_state.show_profile_form = False
                st.rerun()

    with st.form("profile_form", clear_on_submit=False):

        # ── SECTION 1 · Personal Information ──────────────────────────────
        st.markdown("""
        <div class="form-section">
            <div class="form-section-title">👤 Personal Information</div>
        </div>
        """, unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)

        with col1:
            birth_year = st.number_input(
                "🎂 Year of Birth",
                min_value=1850,
                max_value=CURRENT_YEAR - 5,
                value=int(current.get("birth_year") or 2000),
                step=1,
            )
            age_display = birth_year_to_age(birth_year)
            st.markdown(
                f'<div class="feedback-ok">📅 That makes you <strong>{age_display}</strong> years old</div>',
                unsafe_allow_html=True,
            )

        with col2:
            weight = st.number_input(
                "⚖️ Weight (kg)",
                min_value=0.0,
                max_value=300.0,
                value=float(current.get("weight") or 60.0),
                step=0.5,
            )

        with col3:
            height = st.number_input(
                "📏 Height (cm) — optional",
                min_value=0.0,
                max_value=250.0,
                value=float(current.get("height") or 165.0),
                step=0.5,
            )

        st.divider()

        # ── SECTION 2 · Cycle Details ──────────────────────────────────────
        st.markdown("""
        <div class="form-section">
            <div class="form-section-title">🌙 Cycle Details</div>
        </div>
        """, unsafe_allow_html=True)

        col4, col5, col6 = st.columns(3)

        with col4:
            avg_cycle = st.number_input(
                "🔁 Average Cycle Length (days)",
                min_value=0,
                max_value=1000,
                value=int(current.get("avg_cycle") or 28),
                step=1,
                key="live_avg_cycle",        # ← key ties it to session_state

            )
            if avg_cycle < 21:
                st.markdown(
                    '<div class="feedback-warn">⚠️ Cycles shorter than 21 days may be worth discussing with a doctor.</div>',
                    unsafe_allow_html=True
                )
            elif avg_cycle > 35:
                st.markdown(
                    '<div class="feedback-warn">⚠️ Cycles longer than 35 days can indicate hormonal changes.</div>',
                    unsafe_allow_html=True
                )
            else:
                st.markdown(
                    '<div class="feedback-ok">✅ This is within the typical range.</div>',
                    unsafe_allow_html=True
                )

        with col5:
            period_days = st.number_input(
                "🩸 Average Period Length (days)",
                min_value=0,
                max_value=1000,
                value=int(current.get("period_days") or 5),
                step=1,
            )

        with col6:
            flow = st.selectbox(
                "🌊 Typical Flow",
                FLOW_OPTIONS,
                index=_safe_index(FLOW_OPTIONS, current.get("flow_intensity")),
            )

        symptoms = st.multiselect(
            "🤕 Common Symptoms",
            SYMPTOM_OPTIONS,
            default=_parse_multiselect(current.get("symptoms")),
        )

        st.divider()

        # ── SECTION 3 · Health Context ─────────────────────────────────────
        st.markdown("""
        <div class="form-section">
            <div class="form-section-title">🩺 Health Context</div>
        </div>
        """, unsafe_allow_html=True)

        col7, col8 = st.columns(2)

        with col7:
            contraceptive = st.selectbox(
                "💊 Contraception",
                CONTRACEPTIVE_OPTIONS,
                index=_safe_index(CONTRACEPTIVE_OPTIONS, current.get("contraceptive")),
            )

        with col8:
            conditions = st.multiselect(
                "🧬 Diagnosed Conditions",
                CONDITION_OPTIONS,
                default=_parse_multiselect(current.get("conditions")),
            )

        st.divider()

        # ── SECTION 4 · Lifestyle ──────────────────────────────────────────
        st.markdown("""
        <div class="form-section">
            <div class="form-section-title">🧘 Lifestyle</div>
        </div>
        """, unsafe_allow_html=True)

        col9, col10, col11 = st.columns(3)

        with col9:
            avg_sleep = st.number_input(
                "😴 Average Sleep (hours)",
                min_value=3.0,
                max_value=12.0,
                value=float(current.get("avg_sleep") or 7.0),
                step=0.5,
            )

        with col10:
            activity = st.selectbox(
                "🏃 Activity Level",
                ACTIVITY_OPTIONS,
                index=_safe_index(ACTIVITY_OPTIONS, current.get("activity_level")),
            )

        with col11:
            stress = st.selectbox(
                "😵 Stress Level",
                STRESS_OPTIONS,
                index=_safe_index(STRESS_OPTIONS, current.get("stress_level")),
            )

        st.divider()

        # ── SUBMIT ─────────────────────────────────────────────────────────
        submitted = st.form_submit_button(
            "💾 Save Profile",
            use_container_width=True,
            type="primary"
        )

        if submitted:
            update_user_profile(          # ← remove the # comments
                birth_year=birth_year,
                weight=weight,
                height=height,
                avg_cycle=avg_cycle,
                period_days=period_days,
                contraceptive=contraceptive,
                conditions=", ".join(conditions),
                flow_intensity=flow,
                symptoms=", ".join(symptoms),
                avg_sleep=avg_sleep,
                activity_level=activity,
                stress_level=stress,
            )
            st.session_state.profile_saved = True
            st.session_state.show_profile_form = False
            st.success("✅ Profile saved successfully!")
            st.balloons()
            st.rerun()



# ─────────────────────────────────────────────
# STATE 3 — DISPLAY PROFILE
# ─────────────────────────────────────────────
else:

    age = birth_year_to_age(current.get("birth_year", CURRENT_YEAR))

    st.markdown("### 👤 Personal Information")

    st.markdown(f"""
    <div class="profile-display-card">
        <div class="data-row">
            <div class="data-label">Age</div>
            <div class="data-value">{age}</div>
        </div>
        <div class="data-row">
            <div class="data-label">Weight</div>
            <div class="data-value">{current.get("weight","-")} kg</div>
        </div>
        <div class="data-row">
            <div class="data-label">Height</div>
            <div class="data-value">{current.get("height","-")} cm</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🌙 Cycle Details")

    st.markdown(f"""
    <div class="profile-display-card">
        <div class="data-row">
            <div class="data-label">Average Cycle</div>
            <div class="data-value">{current.get("avg_cycle","-")} days</div>
        </div>
        <div class="data-row">
            <div class="data-label">Period Length</div>
            <div class="data-value">{current.get("period_days","-")} days</div>
        </div>
        <div class="data-row">
            <div class="data-label">Typical Flow</div>
            <div class="data-value">{current.get("flow_intensity","-")}</div>
        </div>
        <div class="data-row">
            <div class="data-label">Symptoms</div>
            <div class="data-value">{current.get("symptoms","None")}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🩺 Health Context")

    st.markdown(f"""
    <div class="profile-display-card">
        <div class="data-row">
            <div class="data-label">Contraception</div>
            <div class="data-value">{format_contraceptive(current.get("contraceptive"))}</div>
        </div>
        <div class="data-row">
            <div class="data-label">Conditions</div>
            <div class="data-value">{current.get("conditions","None")}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🧘 Lifestyle")

    st.markdown(f"""
    <div class="profile-display-card">
    <div class="data-row">
            <div class="data-label">Sleep</div>
            <div class="data-value">{current.get("avg_sleep","-")} hrs</div>
        </div>
        <div class="data-row">
            <div class="data-label">Activity</div>
            <div class="data-value">{current.get("activity_level","-")}</div>
        </div>
        <div class="data-row">
            <div class="data-label">Stress</div>
            <div class="data-value">{current.get("stress_level","-")}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    col = st.columns([1,2,1])[1]
    with col:
        if st.button("✏️ Edit Profile", use_container_width=True):
            st.session_state.show_profile_form = True
            st.rerun()
