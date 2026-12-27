from pathlib import Path
import numpy as np

from embeddings import embed_chunks , create_embedding

def cosine_similarity(vector_1, vector_2):
    """Calculate the cosine similarity between two vectors"""
    return np.dot(vector_1, vector_2) / (np.linalg.norm(vector_1) * np.linalg.norm(vector_2))

def semantic_search(query, chunks, top_k = 5):
    """Perform a semantic search on a list of chunks"""
    query_embedding = create_embedding(query)
    result = []
    for chunk in chunks:
        score = cosine_similarity(query_embedding, chunk["embedding"])

        result.append({
            "text": chunk["text"],
            "source": chunk["source"],
            "chunk_id": chunk["chunk_id"],
            "score": score,
        })
    return sorted(result, key=lambda x: x["score"], reverse=True)[:top_k]

def keyword_score(query, text):
    """Calculate the keyword score between a query and a text"""
    query_words = set(query.lower().split())
    text_words = set(text.lower().split())
    if(not query_words or not text_words):
        return 0
    return len(query_words.intersection(text_words)) / len(query_words)


def hybrid_search(query, chunks, top_k = 5, semantic_weight = 0.7 , keyword_weight = 0.3):
    """Perform a hybrid search on a list of chunks"""
    query_embedding = create_embedding(query)
    results = []
    for chunk in chunks:
        semantic_score = cosine_similarity(query_embedding, chunk["embedding"])
        keyword = keyword_score(query, chunk["text"])
        combined_score = semantic_weight * semantic_score + keyword_weight * keyword
        results.append({
            "text": chunk["text"],
            "source": chunk["source"],
            "chunk_id": chunk["chunk_id"],
            "semantic_score": semantic_score,
            "keyword_score": keyword,
            "combined_score": combined_score,
        })
    return sorted(results, key=lambda x: x["combined_score"], reverse=True)[:top_k]


def load_documents():
    folder = Path(__file__).resolve().parent / "knowledge"
    return {file.name: file.read_text(encoding="utf-8") for file in folder.glob("*.txt")}


def retrieve(question):
    for name, content in load_documents().items():
        if question.lower() in content.lower():
            return name, content
    return None, None
