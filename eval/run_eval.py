"""Retrieval check: for each test question, is the right page among the chunks sent to the model?

    uv run python eval/run_eval.py            # retrieval hit rate only
    uv run python eval/run_eval.py --answers  # also print the generated answers
"""
import csv
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from rag import TOP_K, answer, get_collection, retrieve  # noqa: E402


def main():
    show_answers = "--answers" in sys.argv
    collection = get_collection()
    rows = list(csv.DictReader(open(pathlib.Path(__file__).parent / "questions.csv", encoding="utf-8")))

    hits = 0
    for row in rows:
        titles = [h["title"] for h in retrieve(collection, row["question"])]
        found = row["expected_page"] in titles
        hits += found
        print(f"{'HIT ' if found else 'MISS'}  {row['question']}")
        if not found:
            print(f"      expected: {row['expected_page']} | got: {titles}")
        if show_answers:
            print("      " + answer(collection, row["question"])["answer"].replace("\n", " ")[:300])

    print(f"\nRetrieval hit rate @{TOP_K}: {hits}/{len(rows)} = {hits / len(rows):.0%}")


if __name__ == "__main__":
    main()
