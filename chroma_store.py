import chromadb


client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(name="documents")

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

def retrieve_chunks(query, top_k = 5):
    """Retrieve the most relevant chunks from the database"""
    results = collection.query(query_texts=[query], n_results=top_k, include=["distances"])
    return results

def delete_chunks(source):
    """Delete all chunks from a specific source"""
    collection.delete(where={"source": source})