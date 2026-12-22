import streamlit as st
from google import genai
import os

st.set_page_config(page_title="CalmStudy AI", page_icon="🧠", layout="wide")

api_key = st.secrets.get("GEMINI_API_KEY", os.environ.get("GEMINI_API_KEY"))

st.title("🧠 CalmStudy AI")
st.subheader("Adaptive Anti-Stress Study Planner & Concept Simplifier")

with st.sidebar:
    st.header("📋 Your Study Details")
    subject = st.text_input("Subject or Difficult Topic:", placeholder="e.g., Electromagnetism, Algorithms")
    days_left = st.slider("Days until exam:", 1, 14, 3)
    stress_level = st.slider("Current Stress Level (1 = Calm, 10 = Panicking):", 1, 10, 7)
    lang = st.selectbox("Output Language:", ["English", "Arabic (العربية)"])
    generate_btn = st.button("✨ Generate Smart Plan", type="primary")

if generate_btn:
    if not api_key:
        st.error("API Key missing! Please configure GEMINI_API_KEY in Streamlit Secrets.")
    elif not subject:
        st.warning("Please enter a subject or topic first!")
    else:
        client = genai.Client(api_key=api_key)
        with st.spinner("Analyzing stress level and crafting your personalized study guide..."):
            prompt = f"""
            You are an empathetic academic coach and science communicator.
            Student's topic: {subject}
            Days left until exam: {days_left}
            Current stress level: {stress_level}/10
            Language: {lang}

            Provide a structured, encouraging response with 3 clear sections:
            1. **Adaptive Study Schedule**: Tailored to their stress level (if stress >= 7, use short 15-min micro-sessions, breathing breaks, and start with easy wins).
            2. **ELI10 Concept Simplifier**: Explain the hardest core concept in "{subject}" using simple everyday analogies.
            3. **30-Second Confidence Quiz**: 3 quick multiple-choice questions with answers at the bottom to build confidence.
            """
            try:
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt
                )
                st.success("Your personalized plan is ready! You've got this 💪")
                st.markdown(response.text)
            except Exception as e:
                st.error(f"Error: {e}")
