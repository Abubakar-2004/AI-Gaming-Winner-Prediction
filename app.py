import streamlit as st
import pickle
import numpy as np

st.set_page_config(
    page_title="PUBG Winner Prediction AI",
    page_icon="🎮",
    layout="centered"
)

# Load model
with open("pubg_model.pkl", "rb") as f:
    model = pickle.load(f)

# CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
}
label, h1, h3, p {
    color: #f9fafb !important;
}
.glass {
    background: rgba(255,255,255,0.10);
    border-radius: 18px;
    padding: 25px;
    box-shadow: 0 10px 40px rgba(0,0,0,0.4);
}
.stButton > button {
    background: linear-gradient(135deg, #22c55e, #16a34a);
    color: white;
    font-size: 18px;
    border-radius: 14px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("<h1 style='text-align:center;'>🎮 PUBG Winner Prediction AI</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Predict your final placement using match statistics</p>", unsafe_allow_html=True)

# Input card
st.markdown("<div class='glass'>", unsafe_allow_html=True)
st.markdown("### 📄 Enter Player Match Stats")

kills = st.slider("Kills", 0, 30, 4)
walk_distance = st.slider("Walk Distance (meters)", 0, 5000, 1200)
boosts = st.slider("Boosts Used", 0, 10, 2)
weapons = st.slider("Weapons Acquired", 0, 15, 4)
damage = st.slider("Damage Dealt", 0, 3000, 450)
heals = st.slider("Heals Used", 0, 20, 3)

st.markdown("</div>", unsafe_allow_html=True)

# Predict
if st.button("🚀 Predict Winning Placement"):
    input_data = np.array([[kills, walk_distance, boosts, weapons, damage, heals]])
    prediction = model.predict(input_data)[0]

    st.markdown("<div class='glass'>", unsafe_allow_html=True)
    st.success(f"🏆 Predicted Winning Placement: **{prediction*100:.2f}%**")

    if prediction > 0.7:
        st.info("🔥 High chance of top placement!")
    elif prediction > 0.4:
        st.warning("⚔️ Mid-range performance expected.")
    else:
        st.error("☠️ Risk of early elimination.")

    st.markdown("</div>", unsafe_allow_html=True)


