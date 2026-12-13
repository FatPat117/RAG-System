from pathlib import Path

def load_documents():
    """Load all documents from the knowledge folder"""
    documents = {}
    # Load all documents from the knowledge folder
    folder = Path(__file__).resolve().parent / "knowledge"
    for file in folder.glob("*.txt"):
        with open(file, "r") as f:
            documents[file.name] = file.read_text(
                encoding="utf-8"
            )
    return documents


def retrieve(question):
    """Retrieve the most relevant documents based on the question"""
    documents = load_documents()
    relevant_documents = []
    question = question.lower()
    for doc_name, doc_content in documents.items():
        if question.lower() in doc_content.lower():
            return doc_name, doc_content
    return None, None