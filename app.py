import streamlit as st

from streamlit_webrtc import (
    webrtc_streamer,
    WebRtcMode
)

from vision.video_processor import VideoProcessor


st.set_page_config(
    page_title="ElderlyCare AI",
    page_icon="🏥",
    layout="wide"
)

st.markdown("""
<style>
.main-title {
    color: #168C83;
    font-size: 36px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)


st.markdown(
    '<div class="main-title">ElderlyCare AI</div>',
    unsafe_allow_html=True
)

st.write(
    "AI-Based Elderly Movement Monitoring System"
)

st.divider()

st.header("Monitoring Dashboard")

st.info(
    "Allow camera access in your browser to start monitoring."
)

webrtc_streamer(
    key="elderly-care-camera",
    mode=WebRtcMode.SENDRECV,
    video_processor_factory=VideoProcessor,
    media_stream_constraints={
        "video": True,
        "audio": False
    },
    async_processing=True
)

st.divider()

st.subheader("System Information")

st.write("Camera: Browser Camera")

st.write("AI Analysis: MediaPipe Pose Detection")

st.caption(
    "ElderlyCare AI | AI-Based Movement Monitoring"
)
