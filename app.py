import streamlit as st
from utils.gpt_fallback import gpt_fallback

st.title("Customer Support Chatbot")
query = st.text_input("Ask your question")

if query:
    st.write("Bot:", gpt_fallback(query))
