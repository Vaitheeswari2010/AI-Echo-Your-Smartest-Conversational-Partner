import streamlit as st

st.set_page_config(page_title="SentText AI", layout="wide")



if "role" not in st.session_state:
    st.session_state.role = None




st.markdown("""
<style>

[data-testid="stAppViewContainer"]{
background: linear-gradient(135deg,#020617,#0f172a);
color:white;
}

.main-title{
text-align:center;
font-size:48px;
font-weight:700;
margin-top:10px;
}

.slogan-box{
background:#111827;
padding:25px;
border-radius:18px;
text-align:center;
margin-top:20px;
box-shadow:0px 0px 25px rgba(0,0,0,0.6);
animation: float 4s ease-in-out infinite;
}

@keyframes float{
0%{transform:translateY(0px);}
50%{transform:translateY(-10px);}
100%{transform:translateY(0px);}
}

.slogan{
font-size:20px;
color:#60a5fa;
font-weight:500;
}

.login-card{
background:#111827;
padding:35px;
border-radius:20px;
box-shadow:0px 0px 30px rgba(0,0,0,0.7);
}

.stButton>button{
background: linear-gradient(90deg,#2563eb,#7c3aed);
color:white;
border:none;
padding:10px 20px;
border-radius:10px;
font-weight:600;
}

.stButton>button:hover{
background: linear-gradient(90deg,#7c3aed,#2563eb);
transform:scale(1.05);
transition:0.3s;
}

</style>
""", unsafe_allow_html=True)




col1,col2,col3 = st.columns([1,3,1])

with col2:
    st.image(r"C:\Users\vaith\PycharmProjects\PythonProject\ai_echo_4\logo.png", use_container_width=True)




st.markdown("<div class='main-title'>AI Echo Sentiment Prediction</div>", unsafe_allow_html=True)




st.markdown("""
<div class="slogan-box">

<div class="slogan">💡 Understand Emotions Behind Every Word</div><br>

<div class="slogan">🤖 AI Powered Sentiment Intelligence</div><br>

<div class="slogan">📊 Transform Reviews into Data Insights</div>

</div>
""", unsafe_allow_html=True)


st.write("")
st.write("")




col1,col2,col3 = st.columns([1,1.2,1])

with col2:

    st.subheader("Login")

    login_type = st.radio(
        "Select Login Type",
        ["User Login","Staff Login"]
    )



    if login_type == "User Login":

        email = st.text_input("Email")
        password = st.text_input("Password", type="password")

        if st.button("Login"):

            st.session_state.role = "user"
            st.success("User Login Successful")

            st.switch_page("pages/user_dashboard.py")




    if login_type == "Staff Login":

        emp_id = st.text_input("Employee ID")
        password = st.text_input("Password", type="password")

        if st.button("Login"):

            if emp_id == "ADMIN001" and password == "admin123":

                st.session_state.role = "staff"

                st.success("Admin Login Successful")

                st.switch_page("pages/staff_dashboard.py")

            else:

                st.error("Invalid Credentials")