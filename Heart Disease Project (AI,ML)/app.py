import streamlit as st
import streamlit.components.v1 as components 
from chat_ui import load_chatbot_ui

from heart.heart_ui import heart_ui
from diabetes.diabetes_ui import diabetes_ui
from recommendation_form import show_recommendation_form

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="VITAL SCOPE - Health Companion", layout="wide")

# ---------------- STYLING ----------------
st.markdown("""
<style>
.stApp {
    background-color: #D3D3D3;
    color: #000000;
}

.stSidebar {
    background-color: #E8E8E8 !important;
}

h1, h2, h3, h4 {
    color: #008B8B;
}

p {
    color: black;
}

.stButton>button {
    background-color: #00FFFF !important;
    color: black !important;
    border-radius: 5px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.image("images/image (5).png", width=180)
    st.markdown("---")

    selection = st.radio(
        "Choose a Section:",
        ["Home", "Heart Disease", "Diabetes", "Recommendations", "Developers"]
    )

# ---------------- HOME ----------------
if selection == "Home":

    col1, col2 = st.columns([1, 3])

    with col1:
        st.image("images/image (5).png", width=200)

    with col2:
        st.markdown("""
        <h1 style="color:#00AAAA;">VITAL SCOPE</h1>
        <h4>Your AI-Powered Health Companion</h4>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("""
    <h2>Welcome</h2>
    Your digital companion for early disease detection and a healthier life.
    """, unsafe_allow_html=True)

    st.image("images/image (4).png", caption="Healthy Heart, Active Life", width=500)

    st.success("Use the sidebar to explore features.")

# ---------------- HEART ----------------
elif selection == "Heart Disease":
    st.title("Heart Disease Prediction")
    heart_ui()

# ---------------- DIABETES ----------------
elif selection == "Diabetes":
    st.title("Diabetes Risk Detection")
    diabetes_ui()

# ---------------- RECOMMENDATIONS ----------------
elif selection == "Recommendations":
    st.title("AI Health Recommendations")
    show_recommendation_form()

# ---------------- DEVELOPERS ----------------
elif selection == "Developers":

    st.markdown('<h1 style="color:black;">Meet the Developer</h1>', unsafe_allow_html=True)

    st.markdown("""
    <p style="color:blue;">
    This project is fully developed independently using Artificial Intelligence.
    </p>

    <h3 style="color:#D90429;">Developer:</h3>

    <p style="color:black;">
    <b style="color:#FFD700;">Anosha Ali (FA22-BSE-075)</b><br><br>

    <b>Role:</b> Full Stack + AI Developer<br><br>

    <b>Work Done:</b><br>
    • Heart Disease Prediction Model<br>
    • Diabetes Detection Model<br>
    • Streamlit UI Design<br>
    • Recommendation System<br>
    • Chatbot Integration<br>
    • Complete System Development
    </p>

    <h3>Instructor</h3>
    <p>Sir Abdul Rafay Hannan</p>

    <h3>Technologies Used</h3>
    <p>
    Python, Streamlit, scikit-learn, pandas, numpy
    </p>

    <p>📚 Final Semester Project – 2025</p>
    """, unsafe_allow_html=True)

# ---------------- CHATBOT ----------------
load_chatbot_ui()