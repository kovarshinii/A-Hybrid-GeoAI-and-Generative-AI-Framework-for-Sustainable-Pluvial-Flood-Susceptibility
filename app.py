import streamlit as st
import pandas as pd

from src.data_loader import load_data
from src.preprocessing import clean_data, encode_target, split_data, clean_column_names
from src.model import train_model
from src.decision_module import generate_decision, sustainability_score

# PAGE CONFIG
st.set_page_config(page_title="Flood AI System", layout="wide")

# TITLE
st.markdown("<h1 style='text-align:center;'>🌊 Flood Susceptibility System</h1>", unsafe_allow_html=True)

# LOAD DATA
df = load_data("data/Pluvial_Flood_Dataset.xlsx")
df = clean_column_names(df)
df = clean_data(df)
df, le = encode_target(df)

# TRAIN MODEL
X_train, X_test, y_train, y_test = split_data(df)
model = train_model(X_train, y_train)

# SIDEBAR INPUT
st.sidebar.header("📥 Input Parameters")

rainfall = st.sidebar.slider("Rainfall", 0, 500, 100)
slope = st.sidebar.slider("Slope", 0, 90, 30)
drainage = st.sidebar.slider("Drainage", 0, 500, 100)
twi = st.sidebar.slider("TWI", 0, 50, 10)
fa = st.sidebar.slider("Flow Accumulation", 0, 1000, 200)
aspect = st.sidebar.slider("Aspect", 0, 360, 180)
curvature = st.sidebar.slider("Curvature", -10, 10, 0)

# INPUT DATA
input_data = pd.DataFrame([{
    "Rainfall": rainfall,
    "Slope": slope,
    "Drainage": drainage,
    "TWI": twi,
    "FA": fa,
    "Aspect": aspect,
    "Curvature": curvature
}])

# FIX COLUMN NAMES
input_data.columns = input_data.columns.str.strip()

# MATCH TRAINING FEATURES
input_data = input_data.reindex(columns=X_train.columns, fill_value=0)

# PREDICT
prediction = model.predict(input_data)[0]

mapping = dict(zip(le.transform(le.classes_), le.classes_))
risk = mapping[prediction]

# DISPLAY
col1, col2 = st.columns(2)

with col1:
    st.subheader("📊 Prediction")

    if risk == "Very_High":
        st.error(f"🚨 {risk}")
    elif risk == "High":
        st.warning(f"⚠️ {risk}")
    elif risk == "Moderate":
        st.info(f"ℹ️ {risk}")
    else:
        st.success(f"✅ {risk}")

with col2:
    st.subheader("📥 Input Data")
    st.write(input_data)

# DECISION
profile = {
    "Risk_Level": risk,
    "Rainfall": rainfall,
    "Slope": slope,
    "Drainage": drainage,
    "TWI": twi,
    "FA": fa,
    "Aspect": aspect,
    "Curvature": curvature
}

actions = generate_decision(profile, df)
score = sustainability_score(profile, df)

# ACTIONS
st.subheader("📋 Recommended Actions")
for act in actions:
    st.write(act)

# SCORE
st.subheader("🌱 Sustainability Score")
st.progress(min(score/6, 1.0))
st.write(f"{score} / 6")

# FOOTER
st.markdown("---")
st.markdown("🚀 GeoAI + Generative AI Project")