"""Crawl the college website and load it into the vector database.

Run this once (or whenever the website changes), before starting the app:
    uv run python ingest.py
"""
import json
import os
import re

from firecrawl import Firecrawl

from rag import COLLECTION, get_collection

START_URL = "https://www.laspositascollege.edu/"
MAX_PAGES = 200
CHUNK_SIZE = 1200       # characters per chunk
OVERLAP = 200           # characters shared between neighboring chunks
MIN_PAGE_CHARS = 300    # skip near empty pages (image only org charts, redirects)


def clean(markdown):
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", markdown)   # drop images
    text = re.sub(r"\n{3,}", "\n\n", text)                 # collapse blank lines
    return text.strip()


def chunk(text, size=CHUNK_SIZE, overlap=OVERLAP):
    # split on paragraphs, then pack paragraphs into chunks of about `size` characters
    paras = []
    for para in text.split("\n\n"):
        # a paragraph longer than one chunk (big tables, pages with no line breaks) gets cut into pieces
        while len(para) > size:
            paras.append(para[:size])
            para = para[size - overlap:]
        paras.append(para)

    chunks, current = [], ""
    for para in paras:
        if len(current) + len(para) > size and current:
            chunks.append(current.strip())
            current = current[-overlap:]   # carry a little context into the next chunk
        current += para + "\n\n"
    if current.strip():
        chunks.append(current.strip())
    return chunks


def crawl():
    app = Firecrawl(api_key=os.environ["FIRECRAWL_API_KEY"])
    job = app.crawl(url=START_URL, limit=MAX_PAGES, max_discovery_depth=2,
                    scrape_options={"formats": ["markdown"]})
    pages = []
    for doc in job.data:
        meta = doc.metadata
        url = getattr(meta, "source_url", None) or getattr(meta, "url", None) or ""
        pages.append({"url": url, "title": getattr(meta, "title", "") or "", "markdown": doc.markdown or ""})
    return pages


def main():
    pages = crawl()
    os.makedirs("data", exist_ok=True)
    with open("data/pages.jsonl", "w", encoding="utf-8") as f:   # raw crawl, kept out of git
        for p in pages:
            f.write(json.dumps(p) + "\n")

    ids, docs, metas = [], [], []
    for i, page in enumerate(pages):
        text = clean(page["markdown"])
        if len(text) < MIN_PAGE_CHARS:
            continue
        for j, piece in enumerate(chunk(text)):
            ids.append(f"page{i}-chunk{j}")
            docs.append(piece)
            metas.append({"url": page["url"], "title": page["title"]})

    collection = get_collection()
    for start in range(0, len(ids), 100):   # upload in batches
        collection.upsert(ids=ids[start:start + 100], documents=docs[start:start + 100],
                          metadatas=metas[start:start + 100])
    print(f"Crawled {len(pages)} pages, indexed {len(ids)} chunks into '{COLLECTION}'")


if __name__ == "__main__":
    main()
