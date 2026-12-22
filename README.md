# Hawk Navigator: AI Chatbot for Las Positas College

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![Flask](https://img.shields.io/badge/Flask-000000?logo=flask&logoColor=white) ![ChromaDB](https://img.shields.io/badge/ChromaDB-vector_search-6E56CF) ![RAG](https://img.shields.io/badge/RAG-retrieval_augmented_generation-2E8B57) ![OpenAI](https://img.shields.io/badge/GPT--5-412991?logo=openai&logoColor=white) ![Firecrawl](https://img.shields.io/badge/Firecrawl-web_scraping-F97316)

Hawk Navigator answers student questions about Las Positas College using the college's own website as its knowledge base. It is live on the LPC website.

## The problem

College information is spread across hundreds of pages. Students struggle to find answers about deadlines, programs, and services.

## How it works

1. **Crawl:** Firecrawl scrapes the college website and saves each page as markdown
2. **Index:** page content is stored in a ChromaDB vector database
3. **Retrieve:** each question pulls the most relevant pages by semantic search
4. **Generate:** the question and retrieved pages are sent to GPT-5 through the Replicate API to write a context aware answer
5. **Serve:** a Flask app serves the chat interface and the `/api` endpoint

## Tech stack

Python, Flask, ChromaDB, Firecrawl, Replicate (GPT-5)

## Run locally

```
git clone https://github.com/ayaanzaheer/Hawk-Navigator-LPC.git
cd Hawk-Navigator-LPC
uv sync
```

Set these environment variables:

```
FIRECRAWL_API_KEY=your_key_here
CHROMADB_API_KEY=your_key_here
REPLICATE_API_TOKEN=your_key_here
```

Then run:

```
uv run python main.py
```

The app runs at `http://localhost:8080`.

## My role

- Main contributor of ideas, shaping what the chatbot does and how it works
- Wrote code for the app as one of the core developers
- Taught club members Python and onboarded them onto the codebase so they could contribute

## Team

Built by an 8 person team in the Las Positas College Data Science Club.
