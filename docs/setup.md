# Setup

```bash
uv sync
export FIRECRAWL_API_KEY=...  REPLICATE_API_TOKEN=...
export CHROMADB_API_KEY=...  CHROMA_TENANT=...    # leave these out to use a local database instead
uv run python ingest.py        # crawl and index the site
uv run python main.py          # app at http://localhost:8080
uv run python eval/run_eval.py # retrieval hit rate on the test questions
```

`CHROMA_COLLECTION` sets the collection name (default `lpc_pages`).
