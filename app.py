import streamlit as st

st.set_page_config(page_title="HERO Learning App", layout="wide")

# =========================
# CUSTOM CSS (Soft Colors)
# =========================
st.markdown("""
<style>
.main {background-color: #FFFDF5;}
.card {
    padding: 15px;
    border-radius: 15px;
    color: black;
    text-align: center;
    font-weight: bold;
}
.video-box {
    background-color: black;
    height: 120px;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 10px;
    color: white;
    font-size: 30px;
}
.lock {
    font-size: 20px;
}
</style>
""", unsafe_allow_html=True)

# =========================
# SIDEBAR
# =========================
st.sidebar.image("logo.png", width=120)
st.sidebar.title("HERO 🚀")
page = st.sidebar.radio("Menu", ["Home", "Video Learning", "Virtual Lab", "Score Page"])

# =========================
# USER HEADER
# =========================
def user_header():
    col1, col2 = st.columns([5,1])
    with col1:
        st.write("**Kurni Ramadhani | Kelas 1 SMA**")
    with col2:
        st.write("🔔 ⚙️")

# =========================
# HOME
# =========================
if page == "Home":
    user_header()
    st.title("Welcome to HERO 🧠✨")

    st.subheader("📚 Recommended Learning Videos")

    subjects = {
        "Physics": "#A7C7E7",
        "Chemistry": "#B4F8C8",
        "Biology": "#FFB7C5",
        "Math": "#FDE2A7"
    }

    for subject, color in subjects.items():
        st.markdown(f"### {subject}")
        cols = st.columns(4)
        for i, col in enumerate(cols):
            with col:
                st.markdown(f"<div class='card' style='background-color:{color}'>
                <div class='video-box'>▶</div>
                Video {i+1} - {subject} Concept
                </div>", unsafe_allow_html=True)

# =========================
# VIDEO LEARNING
# =========================
elif page == "Video Learning":
    user_header()
    st.title("📚 Physics Learning Journey")

    st.write("Belajar itu proses, bukan hasil instan. Terus maju dan pahami setiap konsep ✨")

    st.subheader("Part 1 (Unlocked)")
    st.video("https://www.youtube.com/watch?v=3o8v6c6l3X8")

    st.subheader("Part 2 🔒")
    st.info("Selesaikan Part 1 untuk membuka video ini")

    st.subheader("Part 3 🔒")
    st.info("Selesaikan Part sebelumnya")

    st.subheader("Part 4 🔒")
    st.info("Selesaikan semua checkpoint sebelumnya")

# =========================
# VIRTUAL LAB
# =========================
elif page == "Virtual Lab":
    user_header()
    st.title("🔬 Virtual Laboratory")

    subject = st.selectbox("Choose Subject", ["Physics", "Chemistry", "Biology", "Math"])

    st.subheader(f"{subject} Simulation")

    if subject == "Physics":
        st.slider("Force (N)", 0, 100, 50)
        st.slider("Mass (kg)", 1, 10, 5)
        st.write("Observe how force affects motion")

    elif subject == "Chemistry":
        st.slider("Temperature (°C)", 0, 100, 25)
        st.write("Observe reaction rate changes")

    elif subject == "Biology":
        st.slider("Light Intensity", 0, 100, 50)
        st.write("Photosynthesis simulation")

    elif subject == "Math":
        st.slider("Value of x", 0, 10, 5)
        st.write("Function visualization")

    st.subheader("📄 Worksheet (LKS)")
    st.text_input("1. What did you observe?")
    st.text_input("2. Explain the concept")
    st.text_area("3. Conclusion")

# =========================
# SCORE PAGE
# =========================
elif page == "Score Page":
    user_header()
    st.title("📊 Your Learning Progress")

    st.write("Setiap langkah kecil adalah kemajuan besar 🚀")

    scores = {
        "Math": 85,
        "Physics": 78,
        "Chemistry": 90,
        "Biology": 88
    }

    st.bar_chart(scores)

    for subject, score in scores.items():
        if score >= 85:
            color = "🟢"
        elif score >= 70:
            color = "🟡"
        else:
            color = "🔴"
        st.write(f"{color} {subject}: {score}")
