import numpy as np
from flask import url_for
from sentence_transformers import SentenceTransformer
import re

model_name = "all-MiniLM-L6-v2"
model = SentenceTransformer(model_name)


def sentence_chunker(text):
    # Regex pattern explanation:
    # r"..." makes it a raw string, recommended for regex.
    # (?<=[.!?]) looks for a period, exclamation mark, or question mark in a positive lookbehind, 
    # which means the character is matched for the split but not included in the resulting strings.
    # \\s+ matches one or more whitespace characters (space, tab, newline).
    sentences = re.split(r'(?<=[.!?])\s+', text)

    # Optional: strip leading/trailing whitespace from each sentence
    sentences = [s.strip() for s in sentences if s.strip()]
    return sentences


def cosine_sim(a, b):
    dot_product = np.dot(a, b)

    magnitude_A = np.linalg.norm(a)

    magnitude_B = np.linalg.norm(b)

    cosine_similarity = dot_product / (magnitude_A * magnitude_B)
    return cosine_similarity


# sentence chunk the file
def create_embeddings(fp: str):
    """"""
    # load the file
    with open(fp, 'r') as f:
        txt = f.read()
        f.close()
    sentences = sentence_chunker(txt)
    embeddings = model.encode(sentences)
    return embeddings, sentences


# retrieve similar
def get_similar(model, embeddings, sentences, query, threshold=0.45):
    threshold = float(threshold)

    query_embedding = model.encode(query)

    matches = []

    for idx, emb in enumerate(embeddings):
        sim = cosine_sim(emb, query_embedding)
        if sim >= threshold:
            matches.append({
                "sentence": sentences[idx],
                "score": float(sim)
            })
    # sort the matches
    matches.sort(key=lambda x: x["score"], reverse=True)
    return matches
