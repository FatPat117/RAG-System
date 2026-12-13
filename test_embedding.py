from openai import OpenAI
from dotenv import load_dotenv
import os

#Load Configuration file object from env
load_dotenv()

#Create a client communicate with Ollama API
client = OpenAI(base_url=os.getenv("BASE_URL"), api_key=os.getenv("API_KEY"))



if __name__ == "__main__":
    embedding = create_embedding("Hello, world!")
    print(type(embedding))
    print(len(embedding))
    print(embedding)
