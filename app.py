
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="ElderlyCare AI",
    page_icon="🏥",
    layout="wide"
)

# Custom design
st.markdown("""
<style>
    .main-title {
        font-size: 36px;
        font-weight: bold;
        color: #168C83;
    }

    .subtitle {
        color: #777777;
        font-size: 16px;
    }

    .status-box {
        background-color: #F0F4F8;
        padding: 18px;
        border-radius: 12px;
        text-align: center;
        margin-bottom: 10px;
    }

    .status-label {
        color: #555555;
        font-size: 14px;
    }

    .status-value {
        color: #168C83;
        font-size: 22px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Main header
st.markdown(
    '<div class="main-title">ElderlyCare AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">AI-Based Elderly Movement Monitoring System</div>',
    unsafe_allow_html=True
)

st.divider()

# Dashboard title
st.header("Monitoring Dashboard")

st.info("System Status: Under Development")

# Status cards
col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div class="status-box">
        <div class="status-label">Camera Status</div>
        <div class="status-value">Not Connected</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="status-box">
        <div class="status-label">AI Analysis</div>
        <div class="status-value">Waiting</div>
    </div>
    """, unsafe_allow_html=True)

col3, col4 = st.columns(2)

with col3:
    st.markdown("""
    <div class="status-box">
        <div class="status-label">Movement Status</div>
        <div class="status-value">Unknown</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class="status-box">
        <div class="status-label">Active Alerts</div>
        <div class="status-value">0</div>
    </div>
    """, unsafe_allow_html=True)

# Camera preview
st.subheader("Camera Preview")

st.warning("Camera feed will appear here after connecting the camera.")

# Activity section
st.subheader("Recent Activity")

st.write("No activity recorded yet.")

# Footer
st.divider()

st.caption(
    "ElderlyCare AI | Smart Monitoring System"
)

