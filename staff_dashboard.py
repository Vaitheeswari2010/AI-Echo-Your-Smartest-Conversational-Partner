import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
import matplotlib.pyplot as plt
from wordcloud import WordCloud
from collections import Counter

st.set_page_config(page_title="AI Echo Staff Dashboard", layout="wide")



st.markdown("""
<style>

[data-testid="stAppViewContainer"]{
background: linear-gradient(135deg,#020617,#0f172a);
color:white;
}

.kpi-card{
background:#111827;
padding:20px;
border-radius:15px;
text-align:center;
box-shadow:0px 0px 25px rgba(0,0,0,0.6);
animation: float 3s ease-in-out infinite;
}

@keyframes float{
0%{transform:translateY(0px);}
50%{transform:translateY(-8px);}
100%{transform:translateY(0px);}
}

</style>
""", unsafe_allow_html=True)

st.title("📊 AI Echo Staff Analytics Dashboard")



conn = sqlite3.connect(r"C:\Users\vaith\PycharmProjects\PythonProject\ai_echo_4\database\reviews.db")
df = pd.read_sql("SELECT * FROM reviews", conn)



st.sidebar.title("Navigation")

section = st.sidebar.radio(
"Go to",
[
"Overview",
"Ratings Analysis",
"Platform & Location",
"User Behaviour",
"Review Insights",
"Data Table"
]
)


st.sidebar.header("Filters")

platform_filter = st.sidebar.selectbox(
"Platform",
["All"] + list(df['platform'].unique())
)

location_filter = st.sidebar.selectbox(
"Location",
["All"] + list(df['location'].unique())
)

version_filter = st.sidebar.selectbox(
"Version",
["All"] + list(df['version'].unique())
)

filtered_df = df.copy()

if platform_filter != "All":
    filtered_df = filtered_df[filtered_df["platform"] == platform_filter]

if location_filter != "All":
    filtered_df = filtered_df[filtered_df["location"] == location_filter]

if version_filter != "All":
    filtered_df = filtered_df[filtered_df["version"] == version_filter]



if section == "Overview":

    total_reviews = len(filtered_df)
    positive = len(filtered_df[filtered_df["sentiment"]=="Positive"])
    neutral = len(filtered_df[filtered_df["sentiment"]=="Neutral"])
    negative = len(filtered_df[filtered_df["sentiment"]=="Negative"])

    col1,col2,col3,col4 = st.columns(4)

    col1.markdown(f"<div class='kpi-card'><h3>Total Reviews</h3><h2>{total_reviews}</h2></div>",unsafe_allow_html=True)
    col2.markdown(f"<div class='kpi-card'><h3>Positive</h3><h2>{positive}</h2></div>",unsafe_allow_html=True)
    col3.markdown(f"<div class='kpi-card'><h3>Neutral</h3><h2>{neutral}</h2></div>",unsafe_allow_html=True)
    col4.markdown(f"<div class='kpi-card'><h3>Negative</h3><h2>{negative}</h2></div>",unsafe_allow_html=True)

    st.subheader("Sentiment Distribution")

    sentiment_counts = filtered_df["sentiment"].value_counts()

    fig = px.pie(
        values=sentiment_counts.values,
        names=sentiment_counts.index
    )

    st.plotly_chart(fig,use_container_width=True)


elif section == "Ratings Analysis":

    st.subheader("Distribution of Review Ratings")

    rating_counts = filtered_df["rating"].value_counts().sort_index()

    fig = px.bar(
        x=rating_counts.index,
        y=rating_counts.values,
        labels={"x":"Rating","y":"Reviews"}
    )

    st.plotly_chart(fig,use_container_width=True)

    st.subheader("Average Rating Over Time")

    trend = filtered_df.groupby("date")["rating"].mean().reset_index()

    fig = px.line(
        trend,
        x="date",
        y="rating",
        markers=True
    )

    st.plotly_chart(fig,use_container_width=True)

    st.subheader("Helpful Reviews")

    filtered_df["helpful_category"] = filtered_df["helpful_votes"].apply(
        lambda x: "Helpful (>10)" if x > 10 else "Not Helpful"
    )

    helpful_counts = filtered_df["helpful_category"].value_counts()

    fig = px.pie(
        values=helpful_counts.values,
        names=helpful_counts.index
    )

    st.plotly_chart(fig,use_container_width=True)

elif section == "Platform & Location":

    st.subheader("Platform vs Average Rating")

    platform_rating = filtered_df.groupby("platform")["rating"].mean().reset_index()

    fig = px.bar(
        platform_rating,
        x="platform",
        y="rating",
        color="platform"
    )

    st.plotly_chart(fig,use_container_width=True)

    st.subheader("Ratings by Location")

    location_rating = filtered_df.groupby("location")["rating"].mean().reset_index()

    fig = px.bar(
        location_rating,
        x="location",
        y="rating",
        color="location"
    )

    st.plotly_chart(fig,use_container_width=True)

    st.subheader("🌍 World Sentiment Map")

    map_fig = px.choropleth(
        location_rating,
        locations="location",
        locationmode="country names",
        color="rating",
        color_continuous_scale="RdYlGn"
    )

    st.plotly_chart(map_fig,use_container_width=True)




elif section == "User Behaviour":

    st.subheader("Verified vs Non Verified Ratings")

    verified_rating = filtered_df.groupby("verified_purchase")["rating"].mean().reset_index()

    fig = px.bar(
        verified_rating,
        x="verified_purchase",
        y="rating",
        color="verified_purchase"
    )

    st.plotly_chart(fig,use_container_width=True)

    st.subheader("Review Length vs Rating")

    fig = px.box(
        filtered_df,
        x="rating",
        y="review_length",
        color="rating"
    )

    st.plotly_chart(fig,use_container_width=True)




elif section == "Review Insights":

    st.subheader("Top Keywords")

    words = " ".join(filtered_df["review"]).lower().split()

    word_counts = Counter(words)

    common_words = word_counts.most_common(10)

    words_df = pd.DataFrame(common_words,columns=["Word","Count"])

    fig = px.bar(
        words_df,
        x="Word",
        y="Count",
        color="Word"
    )

    st.plotly_chart(fig,use_container_width=True)

    st.subheader("Negative Feedback WordCloud")

    negative_reviews = " ".join(filtered_df[filtered_df["rating"]<=2]["review"])

    if negative_reviews.strip() != "":

        wordcloud = WordCloud(
        width=800,
        height=400,
        background_color="black"
        ).generate(negative_reviews)

        fig, ax = plt.subplots()

        ax.imshow(wordcloud)

        ax.axis("off")

        st.pyplot(fig)

    st.subheader("Version vs Average Rating")

    version_rating = filtered_df.groupby("version")["rating"].mean().reset_index()

    fig = px.bar(
        version_rating,
        x="version",
        y="rating",
        color="version"
    )

    st.plotly_chart(fig,use_container_width=True)




elif section == "Data Table":

    st.subheader("All Reviews")

    st.dataframe(filtered_df)

    csv = filtered_df.to_csv(index=False)

    st.download_button(
    "Download Data",
    csv,
    "reviews_data.csv",
    "text/csv"
    )