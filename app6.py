import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Registration Form",
    page_icon="📝",
    layout="centered",
)
 
# Custom CSS
st.markdown("""
<style>
    .main {
        background-color: lightblue;
    }

    .title {
        text-align: center;
        font-size: 30px;
        color: blue;
        font-weight: bold;
        background-color: lightgray;
        margin-bottom: 20px;
        padding: 10px;
    }

    div.stButton > button {
        width: 100%;
        background-color: green;
        color: white;
        border-radius: 10px;
        height: 50px;
        font-size: 20px;
    }

    div.stButton > button:hover {
        background-color: blue;
    }
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="title">Registration Page</div>', unsafe_allow_html=True)

# Form
with st.form("user_form"):

    col1, col2 = st.columns(2)

    with col1:
        first_name = st.text_input("Enter your first name")
        email = st.text_input("Enter your email")
        age = st.number_input("Enter your age", min_value=1, max_value=100)

    with col2:
        last_name = st.text_input("Enter your last name")
        phone = st.text_input("Enter your phone number")
        gender = st.selectbox("Select your gender", ["Male", "Female", "Other"])

    message = st.text_area("Enter your message")

    submitted = st.form_submit_button("Submit")

    if submitted:
        st.success("Form submitted successfully!")
        st.write("### Submitted Data")
        st.write(f"**Name:** {first_name} {last_name}")
        st.write(f"**Email:** {email}")
        st.write(f"**Age:** {age}")
        st.write(f"**Phone:** {phone}")
        st.write(f"**Gender:** {gender}")
        st.write(f"**Message:** {message}")
