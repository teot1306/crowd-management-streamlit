import streamlit as st
import firebase_admin
from firebase_admin import credentials, db
import pandas as pd
import time
import folium
from streamlit_folium import st_folium

# ---------- Firebase Initialization ----------
if not firebase_admin._apps:
    cred = credentials.Certificate("firebase_key.json")
    firebase_admin.initialize_app(cred, {
        "databaseURL": "https://YOUR_PROJECT_ID.firebaseio.com/"
    })

ref = db.reference("locations")

st.set_page_config(page_title="CrowdSense Live Tracker", layout="wide")

st.title("📡 CrowdSense – Real-Time Crowd Tracking")
st.write("Live monitoring of crowd movement")

# ---------- Fetch Live Data ----------
def get_live_data():
    data = ref.get()
    if not data:
        return pd.DataFrame(columns=["lat", "lon"])
    
    rows = []
    for user, info in data.items():
        rows.append({
            "lat": info["lat"],
            "lon": info["lon"]
        })
    return pd.DataFrame(rows)

# ---------- Auto Refresh ----------
refresh = st.checkbox("🔄 Auto Refresh (Every 5 sec)", True)

df = get_live_data()

# ---------- Crowd Detection ----------
crowd_threshold = 5

if len(df) >= crowd_threshold:
    st.error("🚨 CROWD ALERT! High crowd density detected!")
else:
    st.success("✅ Crowd level is normal")

# ---------- Map ----------
if not df.empty:
    center_lat = df["lat"].mean()
    center_lon = df["lon"].mean()

    m = folium.Map(location=[center_lat, center_lon], zoom_start=15)

    for _, row in df.iterrows():
        folium.CircleMarker(
            location=[row["lat"], row["lon"]],
            radius=8,
            color="red",
            fill=True
        ).add_to(m)

    st_folium(m, width=1200, height=500)
else:
    st.warning("No live data available")

# ---------- Auto Reload ----------
if refresh:
    time.sleep(5)
    st.rerun()