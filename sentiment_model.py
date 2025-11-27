import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
import joblib


def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    df = df.dropna(subset=["text", "label"])
    return df


def prepare_splits(df: pd.DataFrame):
    X = df["text"]
    y = df["label"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    return X_train, X_test, y_train, y_test


def train_model(X_train, y_train):
    vectorizer = TfidfVectorizer(
        max_features=10000,
        ngram_range=(1, 2),
        stop_words=None
    )

    X_train_vec = vectorizer.fit_transform(X_train)

    model = LogisticRegression(
        max_iter=1000,
        n_jobs=-1,
        multi_class="auto"
    )

    model.fit(X_train_vec, y_train)

    return vectorizer, model


def evaluate(vectorizer, model, X_test, y_test):
    X_test_vec = vectorizer.transform(X_test)
    y_pred = model.predict(X_test_vec)

    print(classification_report(y_test, y_pred))
    print(confusion_matrix(y_test, y_pred))


def predict_text(vectorizer, model, text: str) -> str:
    vec = vectorizer.transform([text])
    return model.predict(vec)[0]


if __name__ == "__main__":
    df = load_data("reviews.csv")
    X_train, X_test, y_train, y_test = prepare_splits(df)
    vectorizer, model = train_model(X_train, y_train)
    evaluate(vectorizer, model, X_test, y_test)

    joblib.dump(vectorizer, "tfidf_vectorizer.joblib")
    joblib.dump(model, "sentiment_model.joblib")

    examples = [
        "Отличный товар, всё понравилось!",
        "Ужасный сервис, больше сюда не вернусь",
        "Нормально, но можно было бы и лучше"
    ]

    for t in examples:
        print(f'"{t}" -> {predict_text(vectorizer, model, t)}')
