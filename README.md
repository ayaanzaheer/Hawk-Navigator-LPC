# Hawk Navigator: AI Chatbot for Las Positas College

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white) ![ChromaDB](https://img.shields.io/badge/ChromaDB-vector_search-6E56CF) ![RAG](https://img.shields.io/badge/RAG-retrieval_augmented_generation-2E8B57) ![OpenAI](https://img.shields.io/badge/GPT--5-412991?logo=openai&logoColor=white) ![Firecrawl](https://img.shields.io/badge/Firecrawl-web_scraping-F97316)

Students ask questions in plain English ("How do I apply for financial aid?") and get a short answer built from the college's own website, with numbered citations linking to the pages it came from. This repo is an early version of the chatbot that is now live on the Las Positas College website.

## How it works

```
ingest.py   Firecrawl crawls ~200 college pages → clean markdown → 1,200 character chunks → ChromaDB
main.py     question → top 4 chunks by semantic search → GPT-5 prompt that must cite sources → answer + links
```

* **Grounded answers:** the prompt tells the model to answer only from the retrieved pages, cite them as [1], [2], and say it doesn't know when the pages don't cover the question
* **Separate ingestion:** the site is crawled and indexed once by `ingest.py`, not every time the app starts
* **Evaluation:** `eval/run_eval.py` checks 20 common student questions and reports how often the right page is in the retrieved results (retrieval hit rate)

## Run it

```bash
uv sync
export FIRECRAWL_API_KEY=...  REPLICATE_API_TOKEN=...
export CHROMADB_API_KEY=...  CHROMA_TENANT=...    # leave these out to use a local database instead
uv run python ingest.py        # crawl and index the site
uv run python main.py          # app at http://localhost:8080
uv run python eval/run_eval.py # retrieval hit rate on the test questions
```

`CHROMA_COLLECTION` sets the collection name (default `lpc_pages`).

## My role

* Main contributor of ideas, shaping what the chatbot does and how it works
* Wrote code for the app as one of the core developers
* Taught club members Python and onboarded them onto the codebase so they could contribute

Built by an 8 person team in the Las Positas College Data Science Club.
