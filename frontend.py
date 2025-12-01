import streamlit as st
import requests

st.title("IG Reel Virality Predictor 🚀📱")

st.write("Enter the reel characteristics to predict if it will go viral (+1M views).")

# --- User Inputs ---
duration_seconds = st.number_input("Video Duration (seconds)", min_value=0.0, max_value=300.0, value=10.0)
num_hooks = st.number_input("Number of Hooks", min_value=0, max_value=20, value=3)
retention_3s = st.slider("Retention after 3 seconds (%)", min_value=0.0, max_value=1.0, value=0.5)
avg_watch_time = st.number_input("Average Watch Time (seconds)", min_value=0.0, max_value=300.0, value=5.0)
uses_trending_audio = st.selectbox("Uses Trending Audio?", options=[0, 1])

# Predict button
if st.button("Predict"):
    params = {
        "duration_seconds": duration_seconds,
        "num_hooks": num_hooks,
        "retention_3s": retention_3s,
        "avg_watch_time": avg_watch_time,
        "uses_trending_audio": uses_trending_audio
    }

    # 👉 replace this with YOUR Cloud Run URL
    base = "https://viral-detector-459825881583.europe-west1.run.app"
    URL = f"{base}/predict"

    response = requests.get(URL, params=params)

    if response.status_code == 200:
        prediction = response.json().get("prediction")

        if prediction == 'viral':
            st.success("🔥 This reel has a HIGH chance of going viral (+1M views)!")
        else:
            st.warning("📉 Likely NOT viral... try improving hooks, retention, or audio.")
    else:
        st.error("❌ Error in prediction. Please try again.")
