import streamlit as st
import pickle
import pandas as pd

# Page Config
st.set_page_config(
    page_title="Heart Disease Predictor",
    page_icon="❤️",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: blue;
}

.title {
    text-align:center;
    font-size:42px;
    font-weight:bold;
    color:#e63946;
}

.subtitle {
    text-align:center;
    color:gray;
    font-size:18px;
    margin-bottom:20px;
}

.stButton>button {
    width:100%;
    background:linear-gradient(90deg,#ff416c,#ff4b2b);
    color:white;
    font-size:18px;
    border-radius:10px;
    height:50px;
    border:none;
}

.result-box {
    padding:20px;
    border-radius:15px;
    text-align:center;
    font-size:24px;
    font-weight:bold;
}
</style>
""", unsafe_allow_html=True)

# Load Model
model = pickle.load(open("model.pkl", "rb"))

# Header
st.markdown('<p class="title">❤️ Heart Disease Prediction System</p>',
            unsafe_allow_html=True)

st.markdown(
    '<p class="subtitle">AI-powered heart disease risk assessment</p>',
    unsafe_allow_html=True
)

st.divider()

# Input Layout
col1, col2, col3 = st.columns(3)

with col1:
    age = st.number_input("Age", 20, 100, 45)
    sex = st.selectbox("Gender", ["Female", "Male"])
    cp = st.selectbox("Chest Pain Type", [0,1,2,3])
    trestbps = st.number_input("Blood Pressure", 80, 250, 120)
    chol = st.number_input("Cholesterol", 100, 600, 200)

with col2:
    fbs = st.selectbox("Fasting Blood Sugar", [0,1])
    restecg = st.selectbox("Resting ECG", [0,1,2])
    thalach = st.number_input("Max Heart Rate", 50, 250, 150)
    exang = st.selectbox("Exercise Angina", [0,1])
    oldpeak = st.number_input("Old Peak", 0.0, 10.0, 1.0)

with col3:
    slope = st.selectbox("Slope", [0,1,2])
    ca = st.selectbox("Major Vessels", [0,1,2,3,4])
    thal = st.selectbox("Thal", [0,1,2,3])

    st.info("""
    ### Patient Info
    Fill all details accurately.
    The model will estimate
    heart disease risk.
    """)

sex = 1 if sex == "Male" else 0

# Prediction
if st.button("🔍 Predict Heart Disease Risk"):

    data = pd.DataFrame({
        "age":[age],
        "sex":[sex],
        "cp":[cp],
        "trestbps":[trestbps],
        "chol":[chol],
        "fbs":[fbs],
        "restecg":[restecg],
        "thalach":[thalach],
        "exang":[exang],
        "oldpeak":[oldpeak],
        "slope":[slope],
        "ca":[ca],
        "thal":[thal]
    })

    prediction = model.predict(data)

    st.divider()

    if prediction[0] == 1:
        st.markdown("""
        <div class="result-box"
             style="background:#ffe5e5;color:#d90429;">
             ⚠️ High Risk of Heart Disease
        </div>
        """, unsafe_allow_html=True)

        st.error("Please consult a healthcare professional.")

    else:
        st.markdown("""
        <div class="result-box"
             style="background:#e6ffed;color:#2d6a4f;">
             ✅ Low Risk of Heart Disease
        </div>
        """, unsafe_allow_html=True)

        st.success("Heart condition appears normal.")