import unittest

from chunker import create_chunks
from evaluation import evaluate_retrieval


class RetrievalTests(unittest.TestCase):
    def test_overlap_has_no_redundant_tail(self):
        chunks = create_chunks("one two three four five", "a", 3, 1)
        self.assertEqual([c["text"] for c in chunks], ["one two three", "three four five"])
        with self.assertRaises(ValueError):
            create_chunks("one", "a", 1, 1)

    def test_same_chunk_id_in_different_sources(self):
        chunks = [{"source": name, "chunk_id": 0} for name in ("a", "b")]
        result = evaluate_retrieval(chunks, [("a", 0)])
        self.assertEqual(result["precision"], 0.5)
        self.assertEqual(result["recall"], 1.0)
