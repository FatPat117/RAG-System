from retriever import load_documents, retrieve

documents = load_documents()

# for name, text in documents.items():
#     print(f"Document: {name}")
#     print(f"Text: {text}")
#     print("\n" + "="*50 + "\n")

print(retrieve("Python"))