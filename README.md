# 🤖 AI Echo – Smart Sentiment Analysis Dashboard

AI Echo is an interactive **Sentiment Analysis Web Application** built using **Python, NLP, Machine Learning, and Streamlit**.
The system analyzes user reviews and classifies them into **Positive, Neutral, or Negative sentiments**, providing powerful analytics for understanding customer feedback.

---

# 📌 Project Overview

AI Echo helps businesses understand **customer opinions and satisfaction trends** by analyzing textual reviews.
It converts raw user feedback into meaningful insights using **Natural Language Processing (NLP)** and interactive **data visualizations**.

The project includes:

* User review submission interface
* Sentiment prediction system
* Analytics dashboard for business insights
* Visualization of user feedback trends

---

# 🚀 Features

### 👤 User Dashboard

Users can submit their feedback through a simple form.

Fields include:

* Username
* Review title
* Review text
* Rating (1–5 stars)
* Platform
* Location
* Language
* Version
* Verified purchase
* Helpful votes

After submission:

* Sentiment is automatically predicted
* Review is saved to the database
* Sentiment result card and visualization appear

---

### 🧑‍💻 Staff Analytics Dashboard

The staff dashboard provides deep insights into customer feedback.

Analytics include:

✔ Sentiment distribution (Positive / Neutral / Negative)
✔ Rating distribution (1–5 stars)
✔ Helpful vs Non-helpful reviews
✔ Platform comparison (Web / Mobile / Stores)
✔ Location-based ratings
✔ 🌍 Global sentiment map
✔ Sentiment trend over time
✔ Verified vs Non-verified user satisfaction
✔ Review length analysis
✔ Keyword analysis from reviews
✔ Negative feedback themes (WordCloud)
✔ Version performance analysis
✔ Downloadable review dataset

---

# 📊 Key Business Questions Answered

1. What is the overall sentiment of user reviews?
2. How does sentiment vary by rating?
3. What keywords appear most in positive and negative reviews?
4. How does user satisfaction change over time?
5. Do verified users leave more positive reviews?
6. Are longer reviews more negative or positive?
7. Which locations show the highest or lowest satisfaction?
8. Which platform receives the best reviews?
9. Which version of the application performs best?
10. What are the most common complaints in negative reviews?

---

# 🛠 Technologies Used

**Programming Language**

* Python

**Libraries**

* Streamlit
* Pandas
* NumPy
* Scikit-learn
* Plotly
* Matplotlib
* WordCloud

**Machine Learning**

* NLP Sentiment Classification
* Text preprocessing
* Feature extraction

**Database**

* SQLite

---

# 📁 Project Structure

```
ai_echo_4
│
├── app.py
├── README.md
│
├── pages
│     ├── user_dashboard.py
│     └── staff_dashboard.py
│
├── utils
│     ├── database.py
│     └── sentiment_predictor.py
│
├── database
│     └── reviews.db
│
├── models
│     ├── sentiment_model.pkl
│     └── vectorizer.pkl
│
├── data
│     └── chatgpt_style_reviews_dataset.xlsx
│
└── logo.png
```

---

# ▶ How to Run the Project

### 1️⃣ Install dependencies

```
pip install -r requirements.txt
```

or install manually:

```
pip install streamlit pandas numpy plotly scikit-learn matplotlib wordcloud
```

---

### 2️⃣ Run the application

```
streamlit run app.py
```

---

# 🔑 Login Credentials

### Staff Login

```
Employee ID : ADMIN001
Password    : admin123
```

User login accepts any email/password for demo purposes.

---

# 📷 Dashboard Preview

AI Echo provides a modern analytics dashboard including:

* Interactive charts
* KPI metrics
* Word cloud visualizations
* Global sentiment map
* Business insights

---

# 📈 Future Improvements

Possible enhancements:

* Real-time sentiment monitoring
* AI-generated insight summaries
* Topic modeling for complaint detection
* Multi-language sentiment analysis
* Cloud deployment (AWS / Azure / GCP)

---

# 👩‍💻 Author

Developed as a **Data Analytics / NLP project** to demonstrate:

* Machine Learning skills
* NLP techniques
* Data visualization
* Interactive dashboards

---

# ⭐ If you like this project

Consider giving the repository a **star ⭐ on GitHub**.
