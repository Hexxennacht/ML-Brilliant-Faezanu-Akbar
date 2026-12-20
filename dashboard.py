import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

st.title("Hotel Booking Demand — Ringkasan EDA")
st.write("Fokus: perbandingan pembatalan (Q1) serta musiman & median ADR (Q2).")

q1 = pd.DataFrame({
    "hotel": ["City Hotel", "Resort Hotel"],
    "cancel_rate": [30.04, 23.48],
})
fig1, ax1 = plt.subplots()
ax1.bar(q1["hotel"], q1["cancel_rate"])
ax1.set_ylabel("Cancellation Rate (%)")
st.pyplot(fig1)

q2 = pd.DataFrame({
    "month": ["Jan", "Apr", "Jul", "Aug", "Nov"],
    "bookings": [4693, 7900, 10057, 11257, 4995],
    "median_adr": [70.0, 96.0, 128.7, 140.0, 71.33],
})
st.dataframe(q2, hide_index=True)
st.info("Insight: City Hotel lebih tinggi risikonya; puncak reservasi ada di Agustus.")