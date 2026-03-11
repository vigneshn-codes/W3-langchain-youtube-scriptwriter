import streamlit as st
import requests

st.set_page_config(page_title="AI Scriptwriter", page_icon="🎥")
st.title("🎥 YouTube Script Generator")

# User Inputs
topic = st.text_input("Enter Video Topic", placeholder="e.g. How to learn LangChain")
audience = st.selectbox("Who is the audience?", ["Beginners", "Experts", "Kids"])

if st.button("Generate Script"):
    if topic:
        with st.spinner("Writing your script..."):
            # Call your Flask API
            response = requests.post(
                "http://127.0.0.1:5000/generate",
                json={"topic": topic, "audience": audience}
            )
            
            if response.status_code == 200:
                script = response.json().get("script")
                st.subheader("Generated Script:")
                st.write(script)
            else:
                st.error("Failed to connect to the backend.")
    else:
        st.warning("Please enter a topic!")