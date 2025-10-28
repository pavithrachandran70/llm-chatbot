import streamlit as st
from transformers import pipeline

# -------------------------------
# 🎯 Title and Description
# -------------------------------
st.set_page_config(page_title="LLM Chatbot", page_icon="💬")
st.title("💬 Mini LLM Chatbot")
st.write("Type a message below and get a model-generated reply!")

# -------------------------------
# ⚙️ Load a small model (for demo)
# -------------------------------
@st.cache_resource
def load_model():
    return pipeline("text-generation", model="gpt2")  # lightweight for demo

generator = load_model()

# -------------------------------
# 🧠 Chat Interface
# -------------------------------
user_input = st.text_input("You:", placeholder="Ask me anything...")

if st.button("Send") and user_input:
    with st.spinner("Thinking..."):
        response = generator(user_input, max_length=100, num_return_sequences=1)
        st.write("🤖 **Bot:**", response[0]["generated_text"])
