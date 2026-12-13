
import streamlit as st
from src.generate import generate_answer

st.set_page_config(
    page_title="College FAQ Chatbot",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 College FAQ Chatbot")
st.write("Ask questions based on the provided college dataset.")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Accept user question
question = st.chat_input("Ask your college question...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    with st.chat_message("assistant"):
        with st.spinner("Finding the answer..."):
            answer = generate_answer(question)
            st.write(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
