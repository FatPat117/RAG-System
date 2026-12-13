from pathlib import Path

from advanced_rag import build_rag, query_rag

from generator import generate_answer

DOCUMENT_PATH = (Path("knowledge") / "python.txt")

def main():
    text = DOCUMENT_PATH.read_text(encoding="utf-8")

    print("Building RAG...")
    build_rag(text, "python.txt")

    print("RAG built successfully")

    print("Starting the chat...")

    while True:
        query = input("Enter a query: ")
        if query.lower() in ["exit", "quit", "bye"]:
            print("Exiting the chat...")
            break
        results = query_rag(query)

        for result in results:
            print(f"Source: {result['source']}")
            print(f"Chunk ID: {result['chunk_id']}")
            print(f"Content: {result['text']}")
            print("-"*100)

        answer = generate_answer(query, results)
        print(f"Answer: {answer}")

if __name__ == "__main__":
    main()