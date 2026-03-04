import streamlit as st
import sqlite3
from datetime import datetime
import plotly.graph_objects as go
from ai_echo_4.utils.sentiment_predictor import predict_sentiment

st.set_page_config(page_title="User Dashboard", layout="wide")



st.markdown("""
<style>

[data-testid="stAppViewContainer"]{
background: linear-gradient(135deg,#020617,#0f172a);
color:white;
}

.form-card{
background:#111827;
padding:35px;
border-radius:20px;
box-shadow:0px 0px 25px rgba(0,0,0,0.6);
margin-top:20px;
}

.sentiment-card{
padding:25px;
border-radius:18px;
text-align:center;
margin-top:20px;
font-size:26px;
font-weight:600;
animation: glow 2s infinite alternate;
}

.positive{
background:#052e16;
color:#4ade80;
box-shadow:0px 0px 25px #4ade80;
}

.neutral{
background:#1e293b;
color:#facc15;
box-shadow:0px 0px 25px #facc15;
}

.negative{
background:#450a0a;
color:#f87171;
box-shadow:0px 0px 25px #f87171;
}

@keyframes glow{
from{transform:scale(1);}
to{transform:scale(1.05);}
}

.thank-box{
background:#111827;
padding:30px;
border-radius:18px;
text-align:center;
margin-top:25px;
animation: float 3s ease-in-out infinite;
}

@keyframes float{
0%{transform:translateY(0px);}
50%{transform:translateY(-8px);}
100%{transform:translateY(0px);}
}

.thank-title{
font-size:28px;
font-weight:700;
color:#22c55e;
}

.thank-text{
font-size:18px;
color:#93c5fd;
margin-top:10px;
}

</style>
""", unsafe_allow_html=True)




def sentiment_gauge(sentiment):

    if sentiment == "Positive":
        value = 90
        color = "green"

    elif sentiment == "Neutral":
        value = 50
        color = "yellow"

    else:
        value = 20
        color = "red"

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        title={'text': "Sentiment Score"},
        gauge={
            'axis': {'range': [0,100]},
            'bar': {'color': color},
            'steps': [
                {'range':[0,40],'color':'#7f1d1d'},
                {'range':[40,70],'color':'#78350f'},
                {'range':[70,100],'color':'#064e3b'}
            ]
        }
    ))

    st.plotly_chart(fig, use_container_width=True)




st.title("📝 Submit Your Review")




st.markdown("<div class='form-card'>", unsafe_allow_html=True)

username = st.text_input("Username")

title = st.text_input("Review Title")

review = st.text_area("Write your Review")

rating = st.slider("Rating",1,5)

helpful_votes = st.number_input("Helpful Votes",0,50000)

platform = st.selectbox(
"Platform",
["Flipkart","Website","Google Play","App Store","Amazon"]
)

language = st.text_input("Language")

location = st.selectbox(
"Location",
["Kenya","India","Poland","Germany","USA","Qatar","Nepal","Italy","France","UK"]
)

version = st.text_input("Version")

verified_purchase = st.selectbox(
"Verified Purchase",
["Yes","No"]
)

submit = st.button("Submit Review")

st.markdown("</div>", unsafe_allow_html=True)




if submit:

    date = datetime.now().date()
    month = date.month
    year = date.year

    review_length = len(review)

    sentiment = predict_sentiment(review)

    conn = sqlite3.connect(r"C:\Users\vaith\PycharmProjects\PythonProject\ai_echo_4\database\reviews.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO reviews(
    date,title,review,rating,username,helpful_votes,
    review_length,platform,language,location,
    version,verified_purchase,month,year,sentiment
    )
    VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
    """,
    (
    str(date),
    title,
    review,
    rating,
    username,
    helpful_votes,
    review_length,
    platform,
    language,
    location,
    version,
    verified_purchase,
    month,
    year,
    sentiment
    ))

    conn.commit()
    conn.close()


    st.balloons()



    if sentiment == "Positive":

        st.markdown("""
        <div class="sentiment-card positive">
        💫 Positive Sentiment Detected🩵
        </div>
        """, unsafe_allow_html=True)

    elif sentiment == "Neutral":

        st.markdown("""
        <div class="sentiment-card neutral">
        🦋 Neutral Sentiment Detected
        </div>
        """, unsafe_allow_html=True)

    else:

        st.markdown("""
        <div class="sentiment-card negative">
        🥲 Negative Sentiment Detected
        </div>
        """, unsafe_allow_html=True)




    sentiment_gauge(sentiment)




    st.markdown("""

    <div class="thank-box">

    <div class="thank-title">🎉 Thank You!</div>

    <div class="thank-text">
    Thank you for using this Smart Sentiment Analysis Tool 🚀
    </div>

    <div class="thank-text">
    Your feedback helps improve the experience for everyone.
    </div>

    </div>

    """, unsafe_allow_html=True)