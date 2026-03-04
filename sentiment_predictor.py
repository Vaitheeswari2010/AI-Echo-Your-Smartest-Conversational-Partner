import pickle

model = pickle.load(open(r"C:\Users\vaith\PycharmProjects\PythonProject\ai_echo_4\models\sentiment_model.pkl","rb"))
vectorizer = pickle.load(open(r"C:\Users\vaith\PycharmProjects\PythonProject\ai_echo_4\models\vectorizer.pkl","rb"))

def predict_sentiment(text):

    text_vec = vectorizer.transform([text])
    prediction = model.predict(text_vec)

    return prediction[0]