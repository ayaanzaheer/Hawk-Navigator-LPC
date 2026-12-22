"""Retrieval and answer generation shared by the app, the ingest script and the eval."""
import os

import chromadb
import replicate

COLLECTION = os.environ.get("CHROMA_COLLECTION", "lpc_pages")
TOP_K = 4               # how many chunks to give the model
MODEL = "openai/gpt-5"


def get_collection():
    # Chroma Cloud if a key is set, otherwise a local database folder (handy for testing)
    if os.environ.get("CHROMADB_API_KEY"):
        client = chromadb.CloudClient(api_key=os.environ["CHROMADB_API_KEY"],
                                      tenant=os.environ["CHROMA_TENANT"],
                                      database=os.environ.get("CHROMA_DATABASE", "info"))
    else:
        client = chromadb.PersistentClient(path="chroma_db")
    return client.get_or_create_collection(name=COLLECTION)


def retrieve(collection, question, k=TOP_K):
    # semantic search: returns a list of {"text", "title", "url"}
    res = collection.query(query_texts=[question], n_results=k, include=["documents", "metadatas"])
    hits = []
    for text, meta in zip(res["documents"][0], res["metadatas"][0]):
        hits.append({"text": text, "title": meta.get("title", ""), "url": meta.get("url", "")})
    return hits


def build_prompt(question, hits):
    # number each source so the model can cite it as [1], [2], ...
    context = "\n\n".join(f"[{i + 1}] {h['title']} ({h['url']})\n{h['text']}" for i, h in enumerate(hits))
    return (
        "You are Hawk Navigator, an assistant for Las Positas College students.\n"
        "Answer the question using ONLY the sources below. Cite the sources you used like [1] or [2].\n"
        "If the sources do not contain the answer, say you don't know and suggest contacting the "
        "relevant college office. Keep the answer short and practical.\n\n"
        f"Sources:\n{context}\n\nQuestion: {question}\nAnswer:"
    )


def generate(prompt):
    text = ""
    for event in replicate.stream(MODEL, input={"prompt": prompt, "verbosity": "medium",
                                                "reasoning_effort": "minimal"}):
        text += str(event)
    return text.strip()


def answer(collection, question):
    hits = retrieve(collection, question)
    reply = generate(build_prompt(question, hits))
    # list each source page once, in the order it was retrieved
    sources, seen = [], set()
    for h in hits:
        if h["url"] and h["url"] not in seen:
            seen.add(h["url"])
            sources.append({"title": h["title"], "url": h["url"]})
    return {"answer": reply, "sources": sources}
