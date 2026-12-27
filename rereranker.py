from model_options import completion_options
from openai import OpenAI
from dotenv import load_dotenv
import os

#Load Configuration file object from env
load_dotenv()

#Create a client communicate with Ollama API
client = OpenAI(base_url=os.getenv("BASE_URL"), api_key=os.getenv("API_KEY"))

def rerank_chunks(query, candidates, top_k = 3):
    """Rerank a list of candidates based on the query"""
    scored = []

    for candidate in candidates:
        prompt = F"""
        You are a document relevance evaluator and reranker that reranks a list of candidates based on the query.
        Query: {query}
        Document: {candidate["text"]}
        Semantic Score: {candidate["semantic_score"]}
        Keyword Score: {candidate["keyword_score"]}
        Combined Score: {candidate["combined_score"]}
        Give a relevance score between 0 to 100 based on the query and the document.
        100 = directly answers the query
        0 = does not answer the query
        RETURN ONLY THE SCORE BETWEEN 0 AND 100.
        DO NOT EXPLAIN YOUR REASONING OR PROVIDE ANY OTHER TEXT THAN THE SCORE.
        """
        response = client.chat.completions.create(
            **completion_options(os.getenv("RERANKER_MODEL")),
            messages=[{"role": "user", "content": prompt}],
            temperature=0,

        )
        score_text = response.choices[0].message.content.rsplit("</think>", 1)[-1].strip()
        try: 
            score = float(score_text)
        except ValueError:
            score = 0
        scored.append({**candidate, "reranked_score": score})
    return sorted(scored, key=lambda x: x["reranked_score"], reverse=True)[:top_k]