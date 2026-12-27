
def create_chunks(
    text,
    source, 
    chunk_size=200, 
    chunk_overlap=50
):
    """Create chunks of text from a source document"""
    if not 0 <= chunk_overlap < chunk_size:
        raise ValueError("Expected 0 <= chunk_overlap < chunk_size")
    words = text.split()
    chunks = []

    start = 0
    chunk_id = 0
    while start < len(words):
        end = start + chunk_size
        chunk_text = " ".join(words[start:end])
        chunks.append({
            "text": chunk_text,
            "source": source,
            "chunk_id": chunk_id,
        })
        if end >= len(words):
            break
        chunk_id += 1
        start = end - chunk_overlap
    return chunks