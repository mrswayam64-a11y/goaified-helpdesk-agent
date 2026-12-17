import streamlit as st
from agent import answer_question

st.set_page_config(page_title="HR & IT Helpdesk Agent", page_icon="🤖")
st.title("🤖 HR & IT Helpdesk Agent")
st.caption("A beginner-friendly prototype. Answers are based on the sample policies included with this project.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Ask an HR or IT question...")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    response = answer_question(prompt)
    with st.chat_message("assistant"):
        st.markdown(response)
    st.session_state.messages.append({"role": "assistant", "content": response})

with st.sidebar:
    st.header("Try these questions")
    st.write("- How do I request casual leave?")
    st.write("- What should I do if my Wi-Fi stops working?")
    st.write("- What is the work-from-home policy?")
    st.info("This demo uses sample policies, not a real employer's HR system.")
