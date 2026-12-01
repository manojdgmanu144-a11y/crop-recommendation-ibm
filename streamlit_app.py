import os
import requests
import streamlit as st

API_KEY = st.secrets.get("IBM_API_KEY", os.environ.get("IBM_API_KEY"))
DEPLOYMENT_URL = st.secrets.get("IBM_DEPLOYMENT_URL", os.environ.get("IBM_DEPLOYMENT_URL"))

FIELDS = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]


def get_token():
    r = requests.post(
        "https://iam.cloud.ibm.com/identity/token",
        data={"apikey": API_KEY,
              "grant_type": "urn:ibm:params:oauth:grant-type:apikey"},
    )
    r.raise_for_status()
    return r.json()["access_token"]


def predict(values):
    payload = {"input_data": [{"fields": FIELDS, "values": [values]}]}
    r = requests.post(
        DEPLOYMENT_URL,
        json=payload,
        headers={"Authorization": f"Bearer {get_token()}"},
    )
    r.raise_for_status()
    return r.json()


st.set_page_config(page_title="Crop Recommendation", page_icon="🌾")
st.title("🌾 Crop Recommendation")
st.write("Enter soil and weather details to get the best crop to grow.")

col1, col2 = st.columns(2)
with col1:
    n = st.number_input("Nitrogen (N)", 0.0, 200.0, 90.0)
    p = st.number_input("Phosphorus (P)", 0.0, 200.0, 42.0)
    k = st.number_input("Potassium (K)", 0.0, 250.0, 43.0)
    ph = st.number_input("Soil pH", 0.0, 14.0, 6.5)
with col2:
    temp = st.number_input("Temperature (°C)", 0.0, 60.0, 20.8)
    hum = st.number_input("Humidity (%)", 0.0, 100.0, 82.0)
    rain = st.number_input("Rainfall (mm)", 0.0, 400.0, 202.9)

if st.button("Recommend crop"):
    try:
        result = predict([n, p, k, temp, hum, ph, rain])
        row = result["predictions"][0]["values"][0]
        crop = row[0]
        confidence = max(row[1])
        st.success(f"Recommended crop: **{crop}** ({confidence:.0%} confidence)")
    except Exception as e:
        st.error(f"Something went wrong: {e}")
