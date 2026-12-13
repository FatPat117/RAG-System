from openai import OpenAI
from dotenv import load_dotenv
import os

#Load Configuration file object from env
load_dotenv()

#Create a client communicate with Ollama API
client = OpenAI(base_url=os.getenv("BASE_URL"), api_key=os.getenv("API_KEY"))

def generate_answer(query,results):

    context = "\n".join([f"Source: {result['source']}\nChunk ID: {result['chunk_id']}\nContent: {result['text']}" for result in results])
    prompt = F"""
    You are a helpful assistant that can answer questions based on the provided context.
    Query: {query}
    Context: {context}
    Answer the question based on the context.
    """
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content.strip()