# 🏭 Production Bottleneck Analyzer (Gradient Boosting)

## Overview
This project predicts workflow delays in software production pipelines using Gradient Boosting.

It helps identify bottlenecks (problem areas) in development, testing, and deployment stages.

---

## Features
- Detects production delay risks
- Identifies bottlenecks in workflow
- Uses Gradient Boosting (ML)
- Interactive UI using Streamlit

---

## Input Features
- Developer Count
- Lines of Code
- Bug Count
- Build Time
- Test Pass Rate
- Deployment Failure

---

## Model
- Algorithm: Gradient Boosting Classifier
- Goal: Predict Delay (0 = No, 1 = Yes)

---

## How to Run

### 1. Install dependencies
pip install -r requirements.txt

### 2. Train model
cd model
python train.py

### 3. Run app
cd ..
streamlit run app.py

---

## Output
- ✅ Workflow Running Smoothly
- ⚠️ Bottleneck Detected (Delay Risk HIGH)

---

## Future Improvements
- Real-time CI/CD integration
- Dashboard visualization
- Feature importance graphs

---
