"""Train the sentiment model.

Run from the project folder:
    python -m app.modules.sentiment_analysis.train
"""
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

from app.config import DATA_PATH, EVALUATION_PATH, MODEL_PATH
from app.modules.sentiment_analysis.preprocessing import LABELS, clean_text, load_training_data


def train_model(data_path=DATA_PATH, model_path=MODEL_PATH, report_path=EVALUATION_PATH):
    df = load_training_data(data_path)
    print("Rows used:", len(df))
    print(df["label"].value_counts().to_string())

    # 80% to learn from, 20% to test (same label mix in both parts)
    x_train, x_test, y_train, y_test = train_test_split(
        df["comment"], df["label"], test_size=0.2, random_state=42, stratify=df["label"]
    )

    # TF-IDF turns text into numbers, Logistic Regression learns from them
    model = Pipeline([
        ("tfidf", TfidfVectorizer(preprocessor=clean_text, ngram_range=(1, 2))),
        ("classifier", LogisticRegression(max_iter=1000, class_weight="balanced")),
    ])
    model.fit(x_train, y_train)

    # evaluate on the test part: precision, recall, F1 and the confusion matrix
    predictions = model.predict(x_test)
    report = classification_report(y_test, predictions, labels=LABELS, digits=3)
    matrix = confusion_matrix(y_test, predictions, labels=LABELS)

    text = "Sentiment model evaluation (test set, {} comments)\n\n".format(len(x_test))
    text += report
    text += "\nConfusion matrix (rows = real, columns = predicted)\n"
    text += "Order: " + ", ".join(LABELS) + "\n" + str(matrix) + "\n"
    print(text)

    model_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, model_path)
    report_path.write_text(text, encoding="utf-8")
    print("Model saved to", model_path)
    return text


if __name__ == "__main__":
    train_model()
