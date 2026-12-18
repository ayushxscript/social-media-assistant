import re

import pandas as pd

LABELS = ["Positive", "Negative", "Neutral"]


def clean_text(text):
    """Clean one comment. Words like 'not' and 'no' are kept, because they change the meaning."""
    text = str(text).lower()
    text = re.sub(r"http\S+|www\.\S+", " ", text)  # remove links
    text = re.sub(r"@\w+", " ", text)  # remove @mentions
    text = text.replace("#", " ")  # keep the hashtag word, drop the symbol
    text = re.sub(r"[^a-z' ]", " ", text)  # keep letters and apostrophes (don't, wasn't)
    return re.sub(r"\s+", " ", text).strip()


def load_training_data(path):
    """Read the labelled CSV (columns: comment, label) and remove bad rows."""
    df = pd.read_csv(path)
    if "comment" not in df.columns or "label" not in df.columns:
        raise ValueError("The training CSV needs the columns 'comment' and 'label'.")

    df = df.dropna(subset=["comment", "label"])
    df["comment"] = df["comment"].astype(str).str.strip()
    df["label"] = df["label"].astype(str).str.strip().str.capitalize()
    df = df[df["comment"] != ""]
    df = df[df["label"].isin(LABELS)]
    return df.drop_duplicates(subset="comment").reset_index(drop=True)
