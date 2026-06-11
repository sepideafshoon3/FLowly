import streamlit as st
from streamlit_calendar import calendar
from datetime import datetime, timedelta, date

from db import save_period_entry, get_history, delete_period_entry, get_user_profile
from styles import get_custom_styles

st.set_page_config(
    page_title="Flowly Calendar",
    page_icon="📅",
    layout="wide"
)

st.markdown(get_custom_styles(), unsafe_allow_html=True)

st.title("🌙 Flowly Cycle Calendar")


history = get_history()
profile = get_user_profile()

calendar_events = []

# Logged period days
for entry in history:
    calendar_events.append({
        "title": "🩸",
        "start": entry["date"],
        "end": entry["date"],
        "color": "#FF85A2",
        "allDay": True,
    })

# Predicted future periods
if history:

    avg_cycle = int(profile.get("avg_cycle", 28))
    period_days = int(profile.get("period_days", 5))

    last_period_date = max(
        datetime.strptime(h["date"], "%Y-%m-%d")
        for h in history
    )

    # Show next 6 predicted cycles
    for cycle_num in range(1, 7):

        predicted_start = (
            last_period_date +
            timedelta(days=avg_cycle * cycle_num)
        )

        for day in range(period_days):

            predicted_day = predicted_start + timedelta(days=day)

            calendar_events.append({
                "title": "🔮",
                "start": predicted_day.strftime("%Y-%m-%d"),
                "end": predicted_day.strftime("%Y-%m-%d"),
                "color": "#C8A2FF",
                "allDay": True,
            })

# --------------------------------------------------
# CALENDAR
# --------------------------------------------------
calendar_options = {
    "headerToolbar": {
        "left": "prev,next today",
        "center": "title",
        "right": "dayGridMonth"
    },
    "initialView": "dayGridMonth",
    "editable": False,
    "selectable": True,
}

state = calendar(
    events=calendar_events,
    options=calendar_options,
    key="period_calendar"
)

st.markdown("---")

# --------------------------------------------------
# DEFAULT DATES
# --------------------------------------------------
selected_start = None
selected_end = None

if state and state.get("dateClick"):
    clicked_date = datetime.strptime(
        state["dateClick"]["date"].split("T")[0],
        "%Y-%m-%d"
    ).date()

    selected_start = clicked_date
    selected_end = clicked_date

# fallback values
if selected_start is None:
    selected_start = date.today()

if selected_end is None:
    selected_end = selected_start

# --------------------------------------------------
# QUICK LOG ENTRY
# --------------------------------------------------
with st.expander("✨ Quick Log Entry", expanded=True):

    col1, col2 = st.columns(2)

    with col1:

        date_range = st.date_input(
            "Select Period",
            value=(selected_start, selected_end)
        )

        moods = st.multiselect(
            "Vibe Check",
            [
                "Happy",
                "Crampy",
                "Bloated",
                "Tired",
                "Anxious",
                "Irritable"
            ]
        )

    with col2:

        flow = st.select_slider(
            "Flow Intensity",
            options=[
                "Spotting",
                "Light",
                "Medium",
                "Heavy"
            ],
            value="Medium"
        )

        st.write("")

        if st.button("Save to My Journey"):

            if isinstance(date_range, tuple) and len(date_range) == 2:
                start_date, end_date = date_range
            else:
                start_date = date_range
                end_date = date_range

            current_date = start_date

            while current_date <= end_date:
                save_period_entry(
                    str(current_date),
                    flow,
                    moods
                )

                current_date += timedelta(days=1)

            st.success(
                f"Successfully logged from "
                f"{start_date} to {end_date}"
            )

            st.rerun()

# --------------------------------------------------
# HISTORY
# --------------------------------------------------
st.subheader("📖 Your History")

if not history:
    st.info(
        "No logs yet. Select a date or date range to begin."
    )

else:

    for entry in reversed(history):

        with st.container():

            c1, c2, c3, c4 = st.columns([2, 1, 2, 1])

            c1.markdown(
                f"**📅 {entry['date']}**"
            )

            c2.write(
                f"🩸 {entry['flow']}"
            )

            c3.write(
                f"✨ {', '.join(entry['moods']) if entry['moods'] else 'No mood set'}"
            )

            if c4.button(
                "🗑️",
                key=f"del_{entry['date']}"
            ):
                delete_period_entry(entry["date"])
                st.rerun()