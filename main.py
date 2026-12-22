"""Flask app: serves the chat page and answers questions with retrieval augmented generation."""
import pathlib

from flask import Flask, jsonify, request, send_from_directory

from rag import answer, get_collection

ROOT = pathlib.Path(__file__).parent.resolve()
app = Flask(__name__)
collection = get_collection()   # connect once at startup, not on every question


@app.route("/")
def serve_ui():
    return send_from_directory(ROOT / "static", "index.html")


@app.route("/api/answer")
def api_answer():
    # JSON: {"answer": "...", "sources": [{"title": "...", "url": "..."}]}
    query = request.args.get("query", "").strip()
    if not query:
        return jsonify({"error": "No query provided."}), 400
    return jsonify(answer(collection, query))


@app.route("/api")
def api_text():
    # plain text version, kept for older clients
    query = request.args.get("query", "").strip()
    if not query:
        return "No query provided.", 400
    return answer(collection, query)["answer"]


if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=8080)
