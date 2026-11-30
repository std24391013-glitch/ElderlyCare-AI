
import streamlit as st
from vision.monitor import ElderlyMonitor

# Page configuration
st.set_page_config(
    page_title="ElderlyCare AI",
    page_icon="🏥",
    layout="wide"
)

# Dashboard design
st.markdown("""
<style>
.main-title {
    color: #168C83;
    font-size: 36px;
    font-weight: bold;
}
.status-card {
    background: #F0F4F8;
    padding: 18px;
    border-radius: 12px;
    text-align: center;
}
.status-label {
    color: #555;
    font-size: 14px;
}
.status-value {
    color: #168C83;
    font-size: 20px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    '<div class="main-title">ElderlyCare AI</div>',
    unsafe_allow_html=True
)

st.write("AI-Based Elderly Movement Monitoring System")
st.divider()

st.header("Monitoring Dashboard")

# Initialize monitor
if "monitor" not in st.session_state:
    st.session_state.monitor = None

if "monitor_result" not in st.session_state:
    st.session_state.monitor_result = None

# Camera controls
st.subheader("Camera Controls")

col1, col2 = st.columns(2)

with col1:
    start_button = st.button(
        "Start Monitoring",
        use_container_width=True
    )

with col2:
    stop_button = st.button(
        "Stop Monitoring",
        use_container_width=True
    )

# Start monitoring
if start_button:

    try:
        monitor = ElderlyMonitor()

        if monitor.camera.is_opened():
            st.session_state.monitor = monitor
            st.success("Camera Connected")
        else:
            monitor.stop()
            st.error("Camera Not Available")

    except Exception as error:
        st.error(f"System Error: {error}")

# Stop monitoring
if stop_button:

    if st.session_state.monitor is not None:
        st.session_state.monitor.stop()
        st.session_state.monitor = None
        st.session_state.monitor_result = None
        st.success("Monitoring Stopped")

# Read camera and analyze
if st.session_state.monitor is not None:

    try:
        result = st.session_state.monitor.start()

        if isinstance(result, dict):
            st.session_state.monitor_result = result

            st.subheader("Movement Analysis")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown(
                    '<div class="status-card">'
                    '<div class="status-label">Posture</div>'
                    f'<div class="status-value">{result["posture"]}</div>'
                    '</div>',
                    unsafe_allow_html=True
                )

            with col2:
                st.markdown(
                    '<div class="status-card">'
                    '<div class="status-label">Alert Status</div>'
                    f'<div class="status-value">{result["alert"]}</div>'
                    '</div>',
                    unsafe_allow_html=True
                )

        else:
            st.warning(result)

    except Exception as error:
        st.error(f"Monitoring Error: {error}")

# Current status
st.divider()
st.subheader("System Information")

if st.session_state.monitor is not None:
    st.success("Camera: Connected")
else:
    st.info("Camera: Disconnected")

st.caption(
    "ElderlyCare AI | AI-Based Monitoring System"
)
