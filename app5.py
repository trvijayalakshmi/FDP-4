import streamlit as st
st.title("Dummy chatbot")
question = st.text_input("Ask me anything")
if st.button("submit"):
    st.write("you asked", question)
    st.write("Chatbot reply: I am still learning")
    
