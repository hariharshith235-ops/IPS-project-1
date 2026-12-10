import pandas as pd
import streamlit as st

st.set_page_config(page_title="Hostel Water Trip Dashboard", layout="wide")
st.title("Hostel Sports Ground & Gym: Water Trip Dashboard")
st.caption("Based on Unit I Observation 10: students stop playing or exercising to find drinking water.")


def water_trip(D, S, F, L, W):
    """Final algorithm from Unit IV. Returns (message, minutes_away)."""
    if S <= 0 or D < 0 or F < 0 or L < 0 or W < 0:
        return "Invalid input.", None
    R = 2 * D / S + (W + 1) * F
    if R >= L:
        return "Will NOT return before the session ends.", R
    return "Will return before the session ends.", R


# ---------- 1. Trip estimator ----------
st.sidebar.header("Trip estimator")
D = st.sidebar.number_input("Distance to water point, one way (m)", min_value=0.0, value=240.0, step=10.0)
S = st.sidebar.number_input("Walking speed (m/min)", min_value=0.0, value=60.0, step=5.0)
F = st.sidebar.number_input("Minutes to fill one bottle", min_value=0.0, value=2.0, step=0.5)
L = st.sidebar.number_input("Minutes of session remaining", min_value=0.0, value=30.0, step=5.0)
W = st.sidebar.number_input("Students already waiting", min_value=0, value=0, step=1)

msg, minutes = water_trip(D, S, F, L, W)
c1, c2 = st.columns(2)
c1.metric("Time away (minutes)", "n/a" if minutes is None else f"{minutes:.1f}")
(c2.error if "NOT" in msg or "Invalid" in msg else c2.success)(msg)

st.divider()

# ---------- 2. Trip log ----------
st.subheader("Trip log")
st.write("Add trips you observe. The sample rows are made up; replace them with real data.")
sample = pd.DataFrame({
    "date": ["2026-11-06", "2026-11-09", "2026-11-11"],
    "place": ["Football turf", "Volleyball court", "Gym entrance"],
    "students_left": [4, 3, 2],
    "minutes_away": [10, 9, 7],
})
log = st.data_editor(sample, num_rows="dynamic", use_container_width=True)

if len(log) > 0:
    k1, k2, k3 = st.columns(3)
    k1.metric("Trips recorded", len(log))
    k2.metric("Average minutes away", f"{log['minutes_away'].mean():.1f}")
    k3.metric("Total student-minutes lost", int((log['students_left'] * log['minutes_away']).sum()))

    st.subheader("Minutes away by place")
    st.bar_chart(log.groupby("place")["minutes_away"].mean())
    st.subheader("Minutes away over time")
    st.line_chart(log.set_index("date")["minutes_away"])
