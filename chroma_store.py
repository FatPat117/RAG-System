import chromadb


client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(name="documents", metadata={
        "hnsw:space": "cosine"
    } )

def add_chunks(chunks):
    """Add a list of chunks to the database"""
    "Chunks have the following fields: text, source, chunk_id, embedding"
    
    documents = []
    embeddings = []
    ids = []
    metadatas = []

    """
    documents = [chunk["text"] for chunk in chunks]
    embeddings = [chunk["embedding"] for chunk in chunks]
    ids = [chunk["chunk_id"] for chunk in chunks]
    metadatas = [{"source": chunk["source"]} for chunk in chunks]
    """

    for chunk in chunks:
        documents.append(chunk["text"])
        embeddings.append(chunk["embedding"])
        ids.append(f"{chunk['source']}_{str(chunk['chunk_id'])}")
        metadatas.append({"source": chunk["source"],"chunk_id": chunk["chunk_id"]})

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas,
    )

def search(query_embedding, top_k = 5):
    """Search the database for the most relevant chunks"""

    #Get the top k chunks based on the cosine similarity between the query embedding and the chunk embeddings
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
        include=["documents", "metadatas", "distances"],
    )
    return results

def delete_chunks(source):
    """Delete all chunks from a specific source"""
    collection.delete(where={"source": source})