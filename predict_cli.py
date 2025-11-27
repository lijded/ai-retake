import joblib

vectorizer = joblib.load("tfidf_vectorizer.joblib")
model = joblib.load("sentiment_model.joblib")

while True:
    text = input("Введите отзыв: ").strip()
    if not text:
        break
    vec = vectorizer.transform([text])
    pred = model.predict(vec)[0]
    print(pred)
