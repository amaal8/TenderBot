import streamlit as st
import time

st.set_page_config(page_title="TenderBot", layout="wide")

st.title("🤖 TenderBot")
st.write("Welcome to TenderBot, the smart chatbot for tenders!")

# Input interface
user_input = st.text_input("💬 Enter your tender inquiry:")

if user_input:
    with st.spinner("Processing..."):
        time.sleep(2)  # Simulating AI processing
        st.success(f"✅ This is a demo response to: {user_input}")

# Add an interactive element to keep the page alive
st.button("Reset")
