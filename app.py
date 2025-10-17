import os
import streamlit as st
from dotenv import load_dotenv
from agent import RestoAgent, load_resto

load_dotenv()

st.set_page_config(page_title="Bekasi Restaurant Recommender")

st.title("🍜 What's Yummy, Bekasy?")
st.markdown("Ask about good places to eat in our beloved planet!")

# Load data
agent = RestoAgent()

if "history" not in st.session_state:
    st.session_state.history = []

# Display conversation
for role, text in st.session_state.history:
    st.chat_message(role).write(text)

if prompt := st.chat_input("Ask for restaurant recommendations..."):
    st.chat_message("user").write(prompt)
    st.session_state.history.append(("user", prompt))

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            reply = agent.generate_reply(prompt)
            st.session_state.history.append(("assistant", reply))
            st.write(reply)
