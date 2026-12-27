def evaluate_retrieval(results, expected_chunk_id):
    """Evaluate the retrieval results.

    results is a list of chunks with fields such as text, source, chunk_id.
    expected_chunk_id is the id of the chunk that should be retrieved,
    or a list of those ids.
    Return the precision, recall, and F1 score.
    """
    if isinstance(expected_chunk_id, (list, set, tuple)):
        relevant = set(expected_chunk_id)
    else:
        relevant = {expected_chunk_id}

    # Use (source, chunk_id) pairs for multi-document evaluations.
    if isinstance(expected_chunk_id, tuple) and len(expected_chunk_id) == 2 and isinstance(expected_chunk_id[0], str):
        relevant = {expected_chunk_id}
    if any(isinstance(item, tuple) for item in relevant):
        retrieved = {(chunk["source"], chunk["chunk_id"]) for chunk in results}
    else:
        retrieved = {chunk["chunk_id"] for chunk in results}
    true_positives = len(relevant & retrieved)

    precision = true_positives / len(retrieved) if retrieved else 0.0
    recall = true_positives / len(relevant) if relevant else 0.0

    if precision + recall == 0:
        f1 = 0.0
    else:
        f1 = 2 * precision * recall / (precision + recall)

    return {
        "precision": precision,
        "recall": recall,
        "f1": f1,
    }
