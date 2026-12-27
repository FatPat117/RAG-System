from embeddings import create_embedding


if __name__ == "__main__":
    embedding = create_embedding("Hello, world!")
    print(type(embedding))
    print(len(embedding))
    print(embedding)
