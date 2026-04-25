import streamlit as st
import numpy as np
import joblib

# Load model
model = joblib.load("model/model.pkl")

st.title("🏭 Production Bottleneck Analyzer")

st.write("Enter project workflow details:")

dev = st.number_input("Developer Count", min_value=1)
code = st.number_input("Lines of Code", min_value=0)
bug = st.number_input("Bug Count", min_value=0)
build = st.number_input("Build Time (minutes)", min_value=0)
test = st.number_input("Test Pass Rate (%)", min_value=0, max_value=100)
deploy = st.selectbox("Deployment Failure?", [0, 1])

if st.button("Analyze"):
    data = np.array([[dev, code, bug, build, test, deploy]])
    pred = model.predict(data)

    if pred[0] == 1:
        st.error("⚠️ Bottleneck Detected (Delay Risk HIGH)")
    else:
        st.success("✅ Workflow Running Smoothly")