import pandas as pd
import numpy as np

from sentence_transformers import SentenceTransformer
from bertopic import BERTopic
from umap import UMAP
from sklearn.feature_extraction.text import CountVectorizer
from statsmodels.tsa.arima.model import ARIMA


# ---------------- LOAD ----------------
def load_csv(path):
    return pd.read_csv(path)


def preprocess(df):
    df = df.dropna(subset=["title", "abstract", "year"])
    df["text"] = df["title"] + " " + df["abstract"]
    df["year"] = df["year"].astype(int)
    return df


# ---------------- EMBEDDINGS ----------------
def get_embeddings(texts):
    model = SentenceTransformer("all-MiniLM-L6-v2")
    return model.encode(texts)


# ---------------- TOPICS ----------------
def run_topics(texts, embeddings):
    umap_model = UMAP(n_components=5, random_state=42)
    vectorizer = CountVectorizer(stop_words="english")

    model = BERTopic(
        umap_model=umap_model,
        vectorizer_model=vectorizer
    )

    topics, _ = model.fit_transform(texts, embeddings)
    return model, topics


# ---------------- FORECAST ----------------
def forecast(series):
    series = np.array(series)

    try:
        model = ARIMA(series, order=(1,1,1)).fit()
        return model.forecast(4)
    except:
        return np.array([series[-1]] * 4)


# ---------------- MAIN PIPELINE ----------------
class PubMedPipeline:

    def run(self, file_path):

        df = load_csv(file_path)
        df = preprocess(df)

        texts = df["text"].tolist()
        embeddings = get_embeddings(texts)

        topic_model, topics = run_topics(texts, embeddings)

        df["topic"] = topics

        results = []

        for t in df["topic"].unique():

            group = df[df["topic"] == t]
            yearly = group.groupby("year").size().values

            if len(yearly) < 3:
                continue

            preds = forecast(yearly)

            results.append({
                "topic_id": int(t),
                "last_value": int(yearly[-1]),
                "forecast_2030": float(preds[-1])
            })

        return results