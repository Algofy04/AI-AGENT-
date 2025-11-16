import streamlit as st
import os
import asyncio

from google.adk.agents import Agent
from google.adk.models.google_llm import Gemini
from google.adk.runners import InMemoryRunner
from google.adk.tools import google_search
from google.genai import types


# Load API key
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    st.error("❌ Missing GOOGLE_API_KEY environment variable.")
    st.write("Set GOOGLE_API_KEY before running Streamlit.")
    st.stop()


# Retry config
retry_config = types.HttpRetryOptions(
    attempts=5,
    exp_base=7,
    initial_delay=1,
    http_status_codes=[429, 500, 503, 504]
)


# Create agent
root_agent = Agent(
    name="test_agent",
    model=Gemini(
        model="gemini-2.5-flash-lite",
        retry_options=retry_config
    ),
    description="Streamlit testing agent",
    instruction="You are a helpful assistant.",
    tools=[google_search],
)


# Runner
runner = InMemoryRunner(agent=root_agent)



# Streamlit UI
st.title("🧠 ADK Agent Test (Streamlit)")
query = st.text_input("Ask something:")

if st.button("Run"):
    if query.strip():
        with st.spinner("Thinking..."):

            # RUN ASYNC FUNCTION INSIDE STREAMLIT
            response = asyncio.run(runner.run(query))

        st.success("Agent Response:")
        st.write(response.text)
    else:
        st.warning("Please type a question first.")
