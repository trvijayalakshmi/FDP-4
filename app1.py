import streamlit as st
 
st.title("some more examples on streamlit")
 
age=st.slider("select your age", 1,100)
city = st.selectbox("select your city",["delhi" , "mumbai" , "chennai" , "kolkata"])
 
if st.button("submit"):
    st.write("your age is", age)
    st.write("your city is", city)