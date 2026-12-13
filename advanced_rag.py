from chunker import create_chunks
from embeddings import (create_embedding, embed_chunks)
from chroma_store import (add_chunks, search as chroma_search, delete_chunks)
from rereranker import (rerank_chunks)
from retriever import (hybrid_search, keyword_score)
from evaluation import (evaluate_retrieval)

def build_rag(text, source): 
    """Build the RAG knowledge base for a document. It chunks the text, embeds the chunks, and adds them to the database."""
   
    #Chunk the text
    chunks = create_chunks(text, source)

    #Embed the chunks
    embedded_chunks = embed_chunks(chunks)

    #Add the chunks to the database
    add_chunks(embedded_chunks)s

    return embedded_chunks



def query_rag(query, top_k = 5):
    """Query the RAG knowledge base for a query. It retrieves the most relevant chunks, reranks them, and returns the top k chunks."""
    #Retrieve the most relevant chunks
    query_embedding = create_embedding(query)
    
    #Semantic Search
    semantic_results = chroma_search(query_embedding, top_k)

    candidates = []
    documents = (
        semantic_results["documents"][0],
    )

    metadatas = (
        semantic_results["metadatas"][0],
    )

    distances = (
        semantic_results["distances"][0],
    )

    for i in range(len(documents)):
        text = documents[i]
        metadata = metadatas[i]
        distance = distances[i]

        semantic = 1/(1+distance)

        keyword = keyword_score(query, text)

        combined_score = (semantic * 0.7 + keyword * 0.3)
        candidates.append({
            "text": text,
            "source": metadata["source"],
            "chunk_id": metadata["chunk_id"],
            "combined_score": combined_score,
            "semantic_score": semantic,
            "keyword_score": keyword,
        })

    candidates = sorted(candidates, key=lambda x: x["combined_score"], reverse=True)
    #Rerank the chunks
    reranked_chunks = rerank_chunks(query, candidates, top_k)

    return reranked_chunks