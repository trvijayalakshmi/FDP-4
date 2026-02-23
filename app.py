import streamlit as st
 
st.title("Hello, Streamlit!")
 
name =st.text_input("enter your name")
 
if st.button("submit"):
    st.write("welcome to streamlit", name)
