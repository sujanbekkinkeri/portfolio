import streamlit as st

st.set_page_config(page_title="Sujan Portfolio", layout="wide")

# -------------------------
# ELITE CSS
# -------------------------
st.markdown("""
<style>
/* Background */
.stApp {
    background: linear-gradient(135deg, #0f172a, #020617);
    color: white;
    font-family: 'Segoe UI', sans-serif;
}

/* Hero */
.hero-title {
    font-size: 48px;
    font-weight: 700;
}
.hero-sub {
    font-size: 20px;
    color: #cbd5f5;
}

/* Cards */
.card {
    background: #111827;
    padding: 25px;
    border-radius: 15px;
    border: 1px solid #1f2937;
    transition: all 0.3s ease;
}
.card:hover {
    transform: translateY(-8px) scale(1.02);
    box-shadow: 0px 10px 25px rgba(0,0,0,0.5);
}

/* Buttons */
a.button {
    display: inline-block;
    padding: 10px 18px;
    margin-top: 10px;
    margin-right: 8px;
    color: white;
    background: linear-gradient(90deg, #6366f1, #3b82f6);
    border-radius: 8px;
    text-decoration: none;
    font-size: 14px;
}
a.button:hover {
    opacity: 0.85;
}

/* Section spacing */
.section {
    padding: 60px 0px;
}
</style>
""", unsafe_allow_html=True)

# -------------------------
# HERO SECTION
# -------------------------
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("<div class='hero-title'>👋 Hi, I'm Sujan</div>", unsafe_allow_html=True)
    st.markdown("<div class='hero-sub'>Data Analytics | Python | Machine Learning</div>", unsafe_allow_html=True)

    st.write("""
    I build data-driven dashboards, applications, and machine learning models 
    to turn raw data into meaningful insights.
    """)

    st.markdown("""
    <a href="https://github.com/YOUR-USERNAME" class="button">💻 GitHub</a>
    <a href="#" class="button">📄 Resume</a>
    """, unsafe_allow_html=True)

with col2:
    st.image("https://cdn-icons-png.flaticon.com/512/3135/3135715.png", width=180)

# -------------------------
# WHAT I DO
# -------------------------
st.markdown("## 🧠 What I Do")

st.write("""
✔ Build interactive data dashboards  
✔ Perform data analysis & visualization  
✔ Develop machine learning models  
✔ Deploy real-world applications using Streamlit  
""")

# -------------------------
# SKILLS
# -------------------------
st.markdown("## 🧠 Skills")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class='card'>
        <h3>💻 Programming</h3>
        <p>Python, SQL</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='card'>
        <h3>📊 Data Analysis</h3>
        <p>EDA, Data Cleaning, Visualization, Statistics</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class='card'>
        <h3>⚙️ Tools</h3>
        <p>Excel, Streamlit, Machine Learning</p>
    </div>
    """, unsafe_allow_html=True)

# -------------------------
# PROJECTS
# -------------------------
st.markdown("## 🚀 Featured Projects")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class='card'>
        <h3>🎬 Netflix Dashboard</h3>
        <p>Interactive dashboard analyzing Netflix trends and insights.</p>
        <a href="https://netflix-dashboard-uocdssas5mxvjru9hgxkhq.streamlit.app/" class="button">Live Demo</a>
        <a href="https://github.com/sujanbekkinkeri/netflix-dashboard" class="button">GitHub</a>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='card'>
        <h3>🤖 ML Success Predictor</h3>
        <p>Machine learning model predicting content success.</p>
        <a href="https://github.com/sujanbekkinkeri/netflix-ml-project" class="button">GitHub</a>
    </div>
    """, unsafe_allow_html=True)

col3, col4 = st.columns(2)

with col3:
    st.markdown("""
    <div class='card'>
        <h3>📊 Data Insights App</h3>
        <p>Upload CSV and generate insights instantly.</p>
        <a href="https://data-insights-app-mtbyd7z6b8bebd6qzcm5uk.streamlit.app/" class="button">Live Demo</a>
        <a href="https://github.com/sujanbekkinkeri/data-insights-app" class="button">GitHub</a>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class='card'>
        <h3>🤖 AI Reel Generator</h3>
        <p>Automated content generation system.</p>
        <a href="https://github.com/sujanbekkinnkeri/ai-reel-generator" class="button">GitHub</a>
    </div>
    """, unsafe_allow_html=True)

# -------------------------
# CONTACT
# -------------------------
st.markdown("## 📫 Contact")

st.markdown("""
<div class='card'>
    <p>📧 sujanbekkinkeri@gmail.com</p>
    <p>💻 <a href="https://github.com/sujanbekkinkeri" style="color:#60a5fa;">GitHub Profile</a></p>
    <p>📍 Bengaluru, India</p>
</div>
""", unsafe_allow_html=True)

# -------------------------
# FOOTER
# -------------------------
st.markdown("---")
st.write("🚀 Built by Sujan | Data Analytics Portfolio")