from openai import OpenAI
from dotenv import load_dotenv
import os

#Load Configuration file object from env
load_dotenv()

#Create a client communicate with Ollama API
client = OpenAI(base_url=os.getenv("BASE_URL"), api_key=os.getenv("API_KEY"))

def create_embedding(content):
    embedding = client.embeddings.create(
        model=os.getenv("EMBEDDING_MODEL"),
        input=content,
    )
    return embedding.data[0].embedding


if __name__ == "__main__":
    embedding = create_embedding("Hello, world!")
    print(type(embedding))
    print(len(embedding))
    print(embedding)
