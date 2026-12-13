from retriever import load_documents
from similarity import cosine_similarity
from test_embedding import create_embedding

from openai import OpenAI
from dotenv import load_dotenv
import os

#Load Configuration file object from env
load_dotenv()

#Create a client communicate with Ollama API
client = OpenAI(base_url=os.getenv("BASE_URL"), api_key=os.getenv("API_KEY"))

documents = None
document_embeddings = None


def build_index():
    """Embed every knowledge document once, then reuse those vectors."""
    global documents, document_embeddings
    documents = load_documents()
    document_embeddings = {}
    for filename, content in documents.items():
        document_embeddings[filename] = create_embedding(content)


def find_relevant_document(question):
    """Return the knowledge file whose meaning is closest to the question."""
    if document_embeddings is None:
        build_index()

    if not document_embeddings:
        return None, None

    question_embedding = create_embedding(question)
    best_name = None
    best_score = -1

    for filename, embedding in document_embeddings.items():
        score = cosine_similarity(question_embedding, embedding)
        if score > best_score:
            best_score = score
            best_name = filename

    return best_name, documents[best_name]


def context_message(question):
    """Build the user message that grounds an answer in the closest document."""
    filename, content = find_relevant_document(question)
    if content is None:
        return question, None

    message = (
        "Answer the user's question using only the information present in the document.\n"
        "If the answer is not available, say: "
        "\"I could not find that information in the document.\"\n\n"
        f"Document ({filename}):\n{content}\n\n"
        f"Question:\n{question}"
    )
    return message, filename


if __name__ == "__main__":
    sample = "What is Python?"
    message, filename = context_message(sample)
    print(f"Retrieved: {filename}")
    print(message)
