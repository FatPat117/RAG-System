from pathlib import Path

from advanced_rag import build_rag, query_rag

from generator import generate_answer

KNOWLEDGE = Path(__file__).resolve().parent / "knowledge"

def main():
    print("Building RAG...")
    for document in sorted(KNOWLEDGE.glob("*.txt")):
        build_rag(document.read_text(encoding="utf-8"), document.name)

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