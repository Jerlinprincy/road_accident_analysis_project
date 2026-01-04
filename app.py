import streamlit as st
import pandas as pd
from PIL import Image

# -----------------------------
# Load CSS
# -----------------------------
def load_css():
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# -----------------------------
# Page Config
# -----------------------------
st.set_page_config(
    page_title="Road Accidents Analysis",
    page_icon="🚦",
    layout="wide"
)

# -----------------------------
# Title
# -----------------------------
st.title("🚦 Road Accidents Analysis Dashboard")
st.markdown("### Interactive Analysis of Indian Road Accident Data")

# -----------------------------
# Load Dataset (for preview only)
# -----------------------------
@st.cache_data
def load_data():
    return pd.read_csv("data/accident_prediction_india.csv")

df = load_data()

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.header("📊 Analysis Options")

analysis_type = st.sidebar.radio(
    "Select Analysis",
    [
        "Dataset Overview",
        "Year-wise Accident Trend",
        "Month-wise Accident Distribution",
        "Top 10 Accident Prone States",
        "Accident Severity Distribution",
        "Severity vs Speed Limit",
        "Weather Conditions Impact",
        "Lighting Conditions Impact",
        "Driver Age Distribution",
        "Accidents by Road Type",
        "Correlation Heatmap"
    ]
)

# -----------------------------
# Helper Function to Show Image
# -----------------------------
def show_image(title, image_path):
    st.subheader(title)
    img = Image.open(image_path)
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.image(img, use_container_width=False)

# =============================
# Dataset Overview
# =============================
if analysis_type == "Dataset Overview":
    st.subheader("📄 Dataset Preview")
    st.dataframe(df.head())

    st.subheader("ℹ Dataset Information")
    col1, col2 = st.columns(2)
    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])

# =============================
# Year-wise Analysis
# =============================
elif analysis_type == "Year-wise Accident Trend":
    show_image(
        "📈 Year-wise Accident Count",
        "images/year_wise_accident_count.png"
    )

# =============================
# Month-wise Analysis
# =============================
elif analysis_type == "Month-wise Accident Distribution":
    show_image(
        "📅 Month-wise Accident Distribution",
        "images/month_wise_accident_distribution.png"
    )

# =============================
# Top 10 States
# =============================
elif analysis_type == "Top 10 Accident Prone States":
    show_image(
        "📍 Top 10 Accident Prone States",
        "images/top_10_accident_prone_states.png"
    )

# =============================
# Severity Distribution
# =============================
elif analysis_type == "Accident Severity Distribution":
    show_image(
        "🚨 Accident Severity Distribution",
        "images/accident_severity_distribution.png"
    )

# =============================
# Severity vs Speed
# =============================
elif analysis_type == "Severity vs Speed Limit":
    show_image(
        "🚗 Accident Severity vs Speed Limit",
        "images/accident_severity_vs_speed_limit.png"
    )

# =============================
# Weather Conditions
# =============================
elif analysis_type == "Weather Conditions Impact":
    show_image(
        "🌦 Accidents by Weather Conditions",
        "images/accidents_by_weather_condition.png"
    )

# =============================
# Lighting Conditions
# =============================
elif analysis_type == "Lighting Conditions Impact":
    show_image(
        "💡 Lighting Conditions vs Accidents",
        "images/lighting_conditions_vs_accidents.png"
    )

# =============================
# Driver Age
# =============================
elif analysis_type == "Driver Age Distribution":
    show_image(
        "👤 Driver Age Distribution",
        "images/driver_age_distribution.png"
    )

# =============================
# Road Type
# =============================
elif analysis_type == "Accidents by Road Type":
    show_image(
        "🛣 Accidents by Road Type",
        "images/accidents_by_road_type.png"
    )

# =============================
# Correlation Heatmap
# =============================
elif analysis_type == "Correlation Heatmap":
    show_image(
        "🔥 Correlation Heatmap of Accident Features",
        "images/correlation_heatmap_accident_features.png"
    )

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.markdown(
    "<center>🚦 <b>Road Accidents Analysis Project</b> | Data Science Dashboard</center>",
    unsafe_allow_html=True
)
