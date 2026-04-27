import streamlit as st
import requests

# FastAPI URL
API_URL = "http://127.0.0.1:8000/predict"

st.set_page_config(page_title="Heart Disease Predictor", layout="centered")

st.title("❤️ Heart Disease Risk Prediction")
st.markdown("Enter patient details to predict heart disease risk.")

# ----------- INPUT SECTION -----------

def binary_input(label):
    return st.selectbox(label, [0, 1])

col1, col2 = st.columns(2)

with col1:
    Chest_Pain = binary_input("Chest Pain")
    Shortness_of_Breath = binary_input("Shortness of Breath")
    Fatigue = binary_input("Fatigue")
    Palpitations = binary_input("Palpitations")
    Dizziness = binary_input("Dizziness")
    Swelling = binary_input("Swelling")
    Pain_Arms_Jaw_Back = binary_input("Pain Arms/Jaw/Back")
    Cold_Sweats_Nausea = binary_input("Cold Sweats/Nausea")

with col2:
    High_BP = binary_input("High BP")
    High_Cholesterol = binary_input("High Cholesterol")
    Diabetes = binary_input("Diabetes")
    Smoking = binary_input("Smoking")
    Obesity = binary_input("Obesity")
    Sedentary_Lifestyle = binary_input("Sedentary Lifestyle")
    Family_History = binary_input("Family History")
    Chronic_Stress = binary_input("Chronic Stress")

Gender = st.selectbox("Gender (0=Female, 1=Male)", [0, 1])
Age = st.slider("Age", 1, 120, 30)

# ----------- PREDICT BUTTON -----------

if st.button("Predict"):
    input_data = {
        "Chest_Pain": Chest_Pain,
        "Shortness_of_Breath": Shortness_of_Breath,
        "Fatigue": Fatigue,
        "Palpitations": Palpitations,
        "Dizziness": Dizziness,
        "Swelling": Swelling,
        "Pain_Arms_Jaw_Back": Pain_Arms_Jaw_Back,
        "Cold_Sweats_Nausea": Cold_Sweats_Nausea,
        "High_BP": High_BP,
        "High_Cholesterol": High_Cholesterol,
        "Diabetes": Diabetes,
        "Smoking": Smoking,
        "Obesity": Obesity,
        "Sedentary_Lifestyle": Sedentary_Lifestyle,
        "Family_History": Family_History,
        "Chronic_Stress": Chronic_Stress,
        "Gender": Gender,
        "Age": Age
    }

    try:
        response = requests.post(API_URL, json=input_data)

        if response.status_code == 200:
            result = response.json()

            if "error" in result:
                st.error(result["error"])
            else:
                prediction = result["prediction"]
                probability = float(result["probability"])
                risk = result["risk"]

                st.subheader("Result")

                st.write(f"Prediction: {prediction}")
                st.write(f"Probability: {probability:.4f}")

                if risk == "High Risk":
                    st.error(f"Risk Level: {risk}")
                else:
                    st.success(f"Risk Level: {risk}")

        else:
            st.error(f"API Error: {response.status_code}")

    except Exception as e:
        st.error(f"Connection Error: {e}")