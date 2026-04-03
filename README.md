# 🌊 Sustainable Pluvial Flood Susceptibility Assessment and Decision Support

## 📌 Overview
This project presents a **Hybrid GeoAI and Generative AI Framework** for predicting pluvial flood susceptibility and providing sustainability-oriented decision support.

It combines:
- 🌍 **GeoAI (Machine Learning)** for flood risk prediction  
- 🤖 **Generative AI Logic** for adaptive mitigation strategies  

The system moves beyond traditional flood mapping by integrating **prediction + actionable insights**.

---

## 🎯 Objectives
- Predict flood susceptibility levels using geospatial features  
- Analyze environmental factors influencing flood risk  
- Generate sustainable and adaptive decision strategies  
- Provide an interactive dashboard for real-time analysis  

---

## 🧠 Methodology

### 🔹 1. Data Processing
- Removal of unnecessary columns (X, Y)
- Cleaning column names
- Label encoding of target variable

### 🔹 2. GeoAI Model
- Algorithm: **Random Forest Classifier**
- Handles nonlinear environmental relationships
- Trained using stratified sampling

### 🔹 3. Risk Classification
Output categories:
- No Flood
- Low
- Moderate
- High
- Very High

### 🔹 4. Generative Decision Module
Transforms predictions into:
- Infrastructure recommendations  
- Environmental mitigation strategies  
- Sustainability-based planning actions  

---

## 📊 Features Used
- Rainfall  
- Slope  
- Drainage  
- Topographic Wetness Index (TWI)  
- Flow Accumulation (FA)  
- Aspect  
- Curvature  

---

## 🖥️ Application Interface

Built using **Streamlit**, the app allows users to:
- Input environmental parameters  
- Predict flood risk instantly  
- View recommended actions  
- Analyze sustainability score  