import streamlit as st
import requests

st.set_page_config(
    page_title="California House Price Prediction",
    page_icon="🏡",
    layout="centered"
)

st.title("🏡 California House Price Prediction")

st.write(
    "Enter the house details below to estimate its market value."
)

st.divider()

st.subheader("House Details")

medinc = st.number_input("Median Income", min_value=0.0, value=5.0)
houseage = st.number_input("House Age", min_value=1.0, value=25.0)
averooms = st.number_input("Average Rooms", min_value=0.1, value=5.0)
avebedrms = st.number_input("Average Bedrooms", min_value=0.1, value=1.0)
population = st.number_input("Population", min_value=1.0, value=1000.0)
aveoccup = st.number_input("Average Occupancy", min_value=0.1, value=3.0)
latitude = st.number_input("Latitude", value=34.05)
longitude = st.number_input("Longitude", value=-118.25)

if st.button("Predict House Price", use_container_width=True):

    data = {
        "MedInc": medinc,
        "HouseAge": houseage,
        "AveRooms": averooms,
        "AveBedrms": avebedrms,
        "Population": population,
        "AveOccup": aveoccup,
        "Latitude": latitude,
        "Longitude": longitude
    }

    try:
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json=data,
            timeout=30
        )

        response.raise_for_status()

        result = response.json()

        predicted_price = result["predicted_price"] * 100000

        st.success("Prediction Successful!")

        st.metric(
            "Estimated House Price",
            f"${predicted_price:,.2f}"
        )

    except requests.exceptions.RequestException as e:
        st.error(f"API connection failed: {e}")

st.divider()

st.caption("Machine Learning Project | Gradient Boosting Regressor")