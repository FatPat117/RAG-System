from model_options import completion_options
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
    Rules:
    1. Use only the provided context to answer the question.
    2. Do not invent or hallucinate information.
    3. If the answer is not present in the context, say "I don't know".
    4. Give a concise answer with the most relevant information.
    """
    response = client.chat.completions.create(
        **completion_options(),
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content.rsplit("</think>", 1)[-1].strip()