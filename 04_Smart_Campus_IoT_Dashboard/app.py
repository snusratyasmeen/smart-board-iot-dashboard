import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Smart Campus IoT", page_icon="🏫")
st.title("🏫 Smart Campus IoT Dashboard")
st.write("Simulated sensor dashboard for a smart-campus concept.")

np.random.seed(7)
buildings = ["CSE Block", "ECE Block", "Library", "Admin Block"]
rows = []
for b in buildings:
    rows.append({
        "Building": b,
        "Temperature (°C)": round(np.random.uniform(23, 34), 1),
        "Humidity (%)": round(np.random.uniform(40, 75), 1),
        "Energy (kWh)": round(np.random.uniform(120, 450), 1),
        "Occupancy": int(np.random.uniform(20, 180))
    })
df = pd.DataFrame(rows)

st.dataframe(df, use_container_width=True)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Avg Temperature", f"{df['Temperature (°C)'].mean():.1f} °C")
c2.metric("Avg Humidity", f"{df['Humidity (%)'].mean():.1f}%")
c3.metric("Total Energy", f"{df['Energy (kWh)'].sum():.0f} kWh")
c4.metric("Total Occupancy", f"{df['Occupancy'].sum()}")

st.subheader("Energy Consumption")
st.bar_chart(df.set_index("Building")["Energy (kWh)"])

st.subheader("Alerts")
for _, r in df.iterrows():
    if r["Temperature (°C)"] > 30 or r["Occupancy"] > 150:
        st.warning(f"{r['Building']}: check temperature/occupancy.")
    else:
        st.success(f"{r['Building']}: normal.")
