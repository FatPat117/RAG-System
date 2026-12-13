from openai import OpenAI
from dotenv import load_dotenv
import os

#Load Configuration file object from env
load_dotenv()

#Create a client communicate with Ollama API
client = OpenAI(base_url=os.getenv("BASE_URL"), api_key=os.getenv("API_KEY"))

def create_embedding(text):
    embedding = client.embeddings.create(
        model=os.getenv("EMBEDDING_MODEL"),
        input=text,
    )
    return embedding.data[0].embedding

def embed_chunks(chunks):
    """Embed a list of chunks"""
    embedded_chunks = []

    for chunk in chunks:
        embedded_chunks.append({
            "text": chunk["text"],
            "source": chunk["source"],
            "chunk_id": chunk["chunk_id"],
            "embedding": create_embedding(chunk["text"]),
        })
    return embedded_chunks