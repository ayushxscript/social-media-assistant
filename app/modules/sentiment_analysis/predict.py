from collections import Counter

import joblib
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

from app.config import MODEL_PATH
from app.modules.sentiment_analysis.preprocessing import LABELS, clean_text

_model = None


class ModelNotTrainedError(Exception):
    """Raised when the saved model file is missing."""


def load_model():
    global _model
    if _model is None:
        if not MODEL_PATH.exists():
            raise ModelNotTrainedError(
                "The sentiment model is not trained yet. "
                "Run: python -m app.modules.sentiment_analysis.train"
            )
        _model = joblib.load(MODEL_PATH)
    return _model


def predict_comments(comments):
    """Return a label and a confidence score for every comment."""
    comments = [c.strip() for c in comments if isinstance(c, str) and c.strip()]
    if not comments:
        return []

    model = load_model()
    labels = model.predict(comments)
    confidences = model.predict_proba(comments).max(axis=1)
    return [
        {"comment": c, "label": str(label), "confidence": round(float(conf), 2)}
        for c, label, conf in zip(comments, labels, confidences)
    ]


def summarize(results):
    """Count the labels and write a short observation."""
    counts = {label: 0 for label in LABELS}
    for item in results:
        counts[item["label"]] += 1

    total = len(results)
    top_label = max(counts, key=counts.get)
    share = round(100 * counts[top_label] / total)
    observation = f"Most comments are {top_label} ({share}% of {total})."

    # most common words in negative comments (a hint about what people complain about)
    words = Counter()
    for item in results:
        if item["label"] == "Negative":
            for word in clean_text(item["comment"]).split():
                if word not in ENGLISH_STOP_WORDS and len(word) > 2:
                    words[word] += 1
    if words:
        common = ", ".join(word for word, _ in words.most_common(5))
        observation += f" Common words in negative comments: {common}."

    return counts, observation
