import streamlit as st
import asyncio

from agents.manager import run_team

st.set_page_config(
    page_title="AI Autonomous Software Team",
    layout="wide"
)

st.title("🤖 AI Autonomous Software Team")

prompt = st.text_area(
    "Enter your software request:",
    height=200
)

if st.button("Generate Solution"):

    with st.spinner("Agents are collaborating..."):

        result = asyncio.run(run_team(prompt))

        st.subheader("📌 Planning")
        st.write(result["plan"])

        st.subheader("🔍 Research")
        st.write(result["research"])

        st.subheader("💻 Generated Code")
        st.code(result["code"])

        st.subheader("✅ Review")
        st.write(result["review"])