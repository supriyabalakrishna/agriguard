import streamlit as st
import pandas as pd

st.set_page_config(page_title="SmartAgriGuard", layout="wide")

st.title("🌾 SmartAgriGuard")
st.subheader("AI-Based Pest & Disease Risk Prediction & Sustainable Advisory System")

# -------------------------------
# Session State for History
# -------------------------------
if "history" not in st.session_state:
    st.session_state.history = []

# -------------------------------
# Crop & Growth Stage Sensitivity
# -------------------------------
crop_sensitivity = {
    "Rice": 1.2,
    "Wheat": 1.0,
    "Cotton": 1.3,
    "Tomato": 1.4,
    "Maize": 1.1
}

growth_stage_factor = {
    "Seedling": 1.3,
    "Vegetative": 1.2,
    "Flowering": 1.4,
    "Maturity": 1.0
}

# -------------------------------
# Sidebar Inputs
# -------------------------------
st.sidebar.header("🌱 Input Parameters")

crop = st.sidebar.selectbox("Crop Type", list(crop_sensitivity.keys()))
growth_stage = st.sidebar.selectbox("Growth Stage", list(growth_stage_factor.keys()))
temperature = st.sidebar.slider("Temperature (°C)", 10, 45, 30)
humidity = st.sidebar.slider("Humidity (%)", 20, 100, 70)
rainfall = st.sidebar.selectbox("Rainfall", ["Low", "Medium", "High"])

# -------------------------------
# Risk Engine
# -------------------------------
def predict_risk(temp, hum, rain, crop_factor, stage_factor):
    score = 0
    explanation = {}

    explanation["Temperature"] = 2 if 25 <= temp <= 35 else 1 if temp > 35 else 0
    explanation["Humidity"] = 2 if hum > 70 else 1 if hum > 50 else 0
    explanation["Rainfall"] = 2 if rain == "High" else 1 if rain == "Medium" else 0

    score = sum(explanation.values())
    score *= crop_factor * stage_factor

    if score >= 7:
        level = "High"
    elif score >= 4:
        level = "Medium"
    else:
        level = "Low"

    confidence = min(int((score / 9) * 100), 95)
    return level, confidence, explanation, score

# -------------------------------
# Advisory + Sustainability
# -------------------------------
def advisory_and_sustainability(level):
    if level == "High":
        return (
            ["Increase monitoring frequency",
             "Improve drainage and aeration",
             "Use integrated pest management (IPM)",
             "Consult experts if symptoms appear"],
            85
        )
    elif level == "Medium":
        return (
            ["Monitor crops weekly",
             "Maintain field hygiene",
             "Use biological pest control if needed"],
            75
        )
    else:
        return (
            ["Continue standard sustainable practices",
             "Periodic inspection recommended"],
            65
        )

# -------------------------------
# Prediction
# -------------------------------
if st.button("🔍 Predict Risk"):
    level, confidence, explanation, score = predict_risk(
        temperature,
        humidity,
        rainfall,
        crop_sensitivity[crop],
        growth_stage_factor[growth_stage]
    )

    tips, sustainability_score = advisory_and_sustainability(level)

    # Save history
    st.session_state.history.append({
        "Crop": crop,
        "Stage": growth_stage,
        "Temp": temperature,
        "Humidity": humidity,
        "Rainfall": rainfall,
        "Risk": level,
        "Confidence": confidence
    })

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📊 Prediction Result")
        if level == "High":
            st.error(f"⚠️ Risk Level: {level}")
        elif level == "Medium":
            st.warning(f"⚠️ Risk Level: {level}")
        else:
            st.success(f"✅ Risk Level: {level}")

        st.metric("Prediction Confidence", f"{confidence}%")
        st.metric("Sustainability Score", f"{sustainability_score}/100")

    with col2:
        st.subheader("🧠 Explainable AI (Feature Contribution)")
        df_exp = pd.DataFrame.from_dict(explanation, orient="index", columns=["Impact"])
        st.bar_chart(df_exp)

    st.subheader("🌱 Sustainable Preventive Actions")
    for t in tips:
        st.write("✔️", t)

    st.info(
        "Disclaimer: This system provides advisory insights only. "
        "It does not replace professional agricultural consultation."
    )

# -------------------------------
# History Section
# -------------------------------
if st.session_state.history:
    st.subheader("📜 Prediction History")
    st.dataframe(pd.DataFrame(st.session_state.history))
