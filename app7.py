import streamlit as st
 
st.set_page_config(
    page_title="Registration Form",
    page_icon=":memo:",
    layout="centered",
)
 
st.markdown("""
        <style>
            .main
            {
            background-color: lightblue;
            }
 
            .title
            {
            text-align: center;
            font-size: 30px;
            color: blue;
            font-weight: bold;
            background-color: black;
            margin-bottom: 20px;
            }
 
           .stButton > button, div[data-testid="stFormSubmitButton"] > button
            {
            width: 100%;
            background-color: green;
            color: white;
            border-radius: 10px;
            height: 50px;
            font-size: 20px;
            }
 
            .stButton > button:hover, div[data-testid="stFormSubmitButton"] > button:hover
            {
            background-color: blue;
           
            }
        </style>  """, unsafe_allow_html=True)
 
 
 
st.markdown('<div class="title"> Registration page </div>', unsafe_allow_html=True)
with st.form("user_form"):
 
    col1, col2 = st.columns(2)  
 
    with col1:
        first_name = st.text_input("enter your name")
        email = st.text_input("enter your email")
        age = st.number_input("enter your age" , min_value=1, max_value=100)
   
    with col2:
        last_name = st.text_input("enter your last name")
        phone = st.text_input("enter your phone number")
        gender = st.selectbox("select your gender",["Male" ,"Female" , "Other"])
 
    message = st.text_area("enter your message")
    sumbitted = st.form_submit_button("submit")
 
    if sumbitted:
        st.success("form submitted successfully")
        st.write(" submitted data is")
        st.write(f"**Name**: {first_name} {last_name}")
        st.write(f"**Email**: {email}")
        st.write(f"**Age**: {age}")
        st.write(f"**Phone**: {phone}")
        st.write(f"**Gender**: {gender}")
        st.write(f"**Message**: {message}")
 