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