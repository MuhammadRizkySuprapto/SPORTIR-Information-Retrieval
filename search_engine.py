
import re
import json
import ast
from pathlib import Path
import math
import numpy as np
import pandas as pd

from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
from Sastrawi.StopWordRemover.StopWordRemoverFactory import StopWordRemoverFactory
from sentence_transformers import SentenceTransformer


# ==========================================
# 1. PREPROCESSING
# ==========================================

stemmer = StemmerFactory().create_stemmer()
stopword_factory = StopWordRemoverFactory()

stop_words = set(stopword_factory.get_stop_words())
stop_words.update(["detik", "sport", "baca", "foto", "video", "wib"])


def preprocess(text):
    text = str(text).lower()
    text = re.sub(r"https?://\S+|www\.\S+", " ", text)
    text = re.sub(r"[^a-z\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()

    tokens = text.split()
    tokens = [
        word for word in tokens
        if word not in stop_words and len(word) > 1
    ]

    tokens = [stemmer.stem(word) for word in tokens]

    return tokens


# ==========================================
# 2. BM25
# ==========================================

class BM25:

    def __init__(self, corpus, k1=1.5, b=0.75):
        self.corpus = corpus
        self.k1 = k1
        self.b = b

        self.doc_len = [len(doc) for doc in corpus]
        self.avgdl = sum(self.doc_len) / len(self.doc_len)

        self.doc_freqs = []
        self.idf = {}

        nd = len(corpus)

        for document in corpus:
            frequencies = Counter(document)
            self.doc_freqs.append(frequencies)

            for word in frequencies:
                self.idf[word] = self.idf.get(word, 0) + 1

        for word, frequency in self.idf.items():
            self.idf[word] = math.log(
                1 + (nd - frequency + 0.5) / (frequency + 0.5)
            )

    def get_scores(self, query_tokens):

        scores = []

        for index, frequencies in enumerate(self.doc_freqs):
            score = 0

            for word in query_tokens:
                if word not in frequencies:
                    continue

                frequency = frequencies[word]
                idf = self.idf[word]
                doc_length = self.doc_len[index]

                numerator = frequency * (self.k1 + 1)
                denominator = frequency + self.k1 * (
                    1 - self.b + self.b * doc_length / self.avgdl
                )

                score += idf * numerator / denominator

            scores.append(score)

        return np.array(scores)


# ==========================================
# 3. LOAD DATA
# ==========================================

DATA_DIR = Path(__file__).resolve().parent / "data"

df = pd.read_csv(f"{DATA_DIR}/dataset_preprocessing.csv")

df.columns = df.columns.str.replace(
    "\ufeff", "", regex=False
).str.strip()

df["doc_id"] = df["doc_id"].astype(str)

for column in ["title", "url", "content", "text", "processed_text"]:
    if column in df.columns:
        df[column] = df[column].fillna("").astype(str)

df["tokens"] = df["tokens"].apply(
    lambda value: ast.literal_eval(value) if isinstance(value, str) else value
)

with open(f"{DATA_DIR}/inverted_index.json", "r", encoding="utf-8") as file:
    inverted_index = json.load(file)

inverted_index = {
    word: set(str(doc_id) for doc_id in doc_ids)
    for word, doc_ids in inverted_index.items()
}

ALL_DOCS = set(df["doc_id"])


# ==========================================
# 4. TF-IDF
# ==========================================

tfidf_vectorizer = TfidfVectorizer(
    tokenizer=str.split,
    preprocessor=None,
    token_pattern=None,
    lowercase=False
)

tfidf_matrix = tfidf_vectorizer.fit_transform(
    df["processed_text"].fillna("").tolist()
)


def tfidf_retrieval(query, top_k=10):

    query_tokens = preprocess(query)
    processed_query = " ".join(query_tokens)

    query_vector = tfidf_vectorizer.transform([processed_query])

    similarities = cosine_similarity(
        query_vector, tfidf_matrix
    ).flatten()

    ranked_indices = np.argsort(similarities)[::-1][:top_k]

    results = []

    for index in ranked_indices:
        score = similarities[index]

        if score <= 0:
            continue

        results.append({
            "doc_id": df.iloc[index]["doc_id"],
            "title": df.iloc[index]["title"],
            "url": df.iloc[index]["url"],
            "similarity": float(score)
        })

    return pd.DataFrame(results)


# ==========================================
# 5. BM25 RETRIEVAL
# ==========================================

bm25_model = BM25(df["tokens"].tolist())


def bm25_retrieval(query, top_k=10):

    query_tokens = preprocess(query)
    scores = bm25_model.get_scores(query_tokens)

    ranked_indices = np.argsort(scores)[::-1][:top_k]

    results = []

    for index in ranked_indices:
        score = scores[index]

        if score <= 0:
            continue

        results.append({
            "doc_id": df.iloc[index]["doc_id"],
            "title": df.iloc[index]["title"],
            "url": df.iloc[index]["url"],
            "bm25_score": float(score)
        })

    return pd.DataFrame(results)


# ==========================================
# 6. SEMANTIC SEARCH
# ==========================================

semantic_model = SentenceTransformer(
    "paraphrase-multilingual-MiniLM-L12-v2"
)

document_embeddings = semantic_model.encode(
    df["text"].fillna("").tolist(),
    show_progress_bar=True,
    convert_to_numpy=True,
    normalize_embeddings=True
)


def semantic_retrieval(query, top_k=5):

    query_embedding = semantic_model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    similarities = cosine_similarity(
        query_embedding, document_embeddings
    ).flatten()

    ranked_indices = np.argsort(similarities)[::-1][:top_k]

    results = []

    for index in ranked_indices:
        results.append({
            "doc_id": df.iloc[index]["doc_id"],
            "title": df.iloc[index]["title"],
            "url": df.iloc[index]["url"],
            "semantic_score": float(similarities[index])
        })

    return pd.DataFrame(results)


# ==========================================
# 7. HYBRID SEARCH (RRF)
# ==========================================

def hybrid_retrieval(query, top_k=5, rrf_k=60):

    tfidf_results = tfidf_retrieval(query, top_k=20)
    bm25_results = bm25_retrieval(query, top_k=20)
    semantic_results = semantic_retrieval(query, top_k=20)

    rrf_scores = {}

    result_sources = [
        tfidf_results,
        bm25_results,
        semantic_results
    ]

    for results in result_sources:

        for rank, (_, row) in enumerate(
            results.iterrows(), start=1
        ):

            doc_id = str(row["doc_id"])

            rrf_scores[doc_id] = (
                rrf_scores.get(doc_id, 0)
                + 1 / (rrf_k + rank)
            )

    ranked_docs = sorted(
        rrf_scores.items(),
        key=lambda item: item[1],
        reverse=True
    )[:top_k]

    results = []

    for doc_id, score in ranked_docs:

        document = df[df["doc_id"] == doc_id].iloc[0]

        results.append({
            "doc_id": doc_id,
            "title": document["title"],
            "url": document["url"],
            "rrf_score": float(score)
        })

    return pd.DataFrame(results)


print("✅ SPORTIR Search Engine berhasil dimuat!")
print(f"Total dokumen: {len(df)}")
print(f"Total istilah inverted index: {len(inverted_index)}")
