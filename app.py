import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Behaviour Theft Detection", layout="wide")

st.title("📱 Behaviour Fingerprinting Theft Detection System")

threshold = 8

if "baseline" not in st.session_state:
    st.session_state.baseline = None

def train_model():
    swipe = np.random.normal(1.2, 0.1, 50)
    pressure = np.random.normal(0.6, 0.05, 50)
    motion = np.random.normal(0.8, 0.1, 50)
    app = np.random.normal(5, 1, 50)

    st.session_state.baseline = {
        "swipe_mean": np.mean(swipe),
        "swipe_std": np.std(swipe),
        "pressure_mean": np.mean(pressure),
        "pressure_std": np.std(pressure),
        "motion_mean": np.mean(motion),
        "motion_std": np.std(motion),
        "app_mean": np.mean(app),
        "app_std": np.std(app),
    }

st.button("🔵 Train Legitimate User", on_click=train_model)

if st.session_state.baseline:
    mode = st.radio("Select Simulation Mode:",
                    ["Legitimate User", "Attacker"])

    if st.button("🚀 Start Monitoring"):

        deviation_scores = []

        for i in range(20):

            if mode == "Legitimate User":
                swipe = np.random.normal(1.2, 0.1)
                pressure = np.random.normal(0.6, 0.05)
                motion = np.random.normal(0.8, 0.1)
                app = np.random.normal(5, 1)
            else:
                swipe = np.random.normal(2.5, 0.2)
                pressure = np.random.normal(0.2, 0.05)
                motion = np.random.normal(1.8, 0.2)
                app = np.random.normal(12, 2)

            score = 0
            score += abs(swipe - st.session_state.baseline["swipe_mean"]) / st.session_state.baseline["swipe_std"]
            score += abs(pressure - st.session_state.baseline["pressure_mean"]) / st.session_state.baseline["pressure_std"]
            score += abs(motion - st.session_state.baseline["motion_mean"]) / st.session_state.baseline["motion_std"]
            score += abs(app - st.session_state.baseline["app_mean"]) / st.session_state.baseline["app_std"]

            deviation_scores.append(score)

        fig, ax = plt.subplots()
        ax.plot(deviation_scores)
        ax.axhline(y=threshold)
        ax.set_title("Deviation Score Monitoring")
        ax.set_xlabel("Session")
        ax.set_ylabel("Deviation Score")

        st.pyplot(fig)

        if max(deviation_scores) > threshold:
            st.error("🚨 Suspicious Activity Detected!")
        else:
            st.success("✅ User Behaviour Normal")
