import streamlit as st
import os
from google.adk.agents import Agent
from google.adk.models.google_llm import Gemini
from google.adk.runners import InMemoryRunner
from google.adk.tools import google_search
from google.genai import types

# Load API key
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    st.error("❌ Missing GOOGLE_API_KEY environment variable.")
    st.write("Please set GOOGLE_API_KEY before running Streamlit.")
    st.stop()

# Retry config
retry_config = types.HttpRetryOptions(
    attempts=5,
    exp_base=7,
    initial_delay=1,
    http_status_codes=[429, 500, 503, 504]
)

# Create Agent
root_agent = Agent(
    name="test_agent",
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=retry_config
    ),
    description="A simple test agent",
    instruction="You are a helpful assistant.",
    tools=[google_search],
)

# Runner
runner = InMemoryRunner(agent=root_agent)

# Streamlit UI
st.title("🧠 ADK Agent Test (Streamlit)")
user_input = st.text_input("Ask your agent something:")

if st.button("Run Agent"):
    if user_input.strip():
        with st.spinner("Thinking..."):
            response = runner.run_sync(user_input)   # ✔ FIXED: synchronous
        st.success("Agent Response:")
        st.write(response.text)
    else:
        st.warning("Please enter a question.")
