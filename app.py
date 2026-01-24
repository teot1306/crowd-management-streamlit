import streamlit as st
import pandas as pd
import random
import time

st.set_page_config(page_title="CrowdSense", layout="wide")

st.title("🚨 CrowdSense – Smart Crowd Monitoring & Alert System")

# ---------------- SIDEBAR CONTROLS ----------------
st.sidebar.header("Control Panel")

crowd_size = st.sidebar.slider("Simulated Crowd Count", 5, 100, 30)
warning_limit = st.sidebar.number_input("Warning Threshold", value=40)
danger_limit = st.sidebar.number_input("Danger Threshold", value=70)
refresh_rate = st.sidebar.slider("Refresh Rate (seconds)", 1, 5, 2)

# ---------------- STATUS DISPLAY ----------------
st.subheader("📊 Crowd Status")

status_placeholder = st.empty()
map_placeholder = st.empty()
sound_placeholder = st.empty()

# Base location
base_lat = 17.3850
base_lon = 78.4867

# ---------------- MAIN LOOP ----------------
for _ in range(1000):

    data = []

    for i in range(crowd_size):
        lat = base_lat + random.uniform(-0.01, 0.01)
        lon = base_lon + random.uniform(-0.01, 0.01)
        data.append([lat, lon])

    df = pd.DataFrame(data, columns=["lat", "lon"])

    # -------- STATUS LOGIC --------
    if crowd_size >= danger_limit:
        status = "🚨 DANGER: Police Alert Triggered!"
        color = "red"
        sound = True
    elif crowd_size >= warning_limit:
        status = "⚠️ WARNING: Crowd Exceeding Limit"
        color = "orange"
        sound = False
    else:
        status = "✅ NORMAL: Crowd Under Control"
        color = "green"
        sound = False

    # -------- DISPLAY STATUS --------
    with status_placeholder:
        st.markdown(
            f"""
            <h2 style="color:{color}; text-align:center;">
            {status}
            </h2>
            <h4 style="text-align:center;">
            Current Crowd Count: {crowd_size}
            </h4>
            """,
            unsafe_allow_html=True
        )

    # -------- MAP DISPLAY --------
    with map_placeholder:
        st.map(df, zoom=14)

    # -------- SOUND ALERT --------
    if sound:
        with sound_placeholder:
            st.audio(
                "https://www.soundjay.com/buttons/sounds/beep-07.mp3",
                autoplay=True
            )

    time.sleep(refresh_rate)