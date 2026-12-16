import re
from pathlib import Path

from rank_bm25 import BM25Okapi

from chunking_demo import chunk_by_section


def tokenize(text):
    return re.findall(r"\w+(?:-\w+)*", text.lower())


def search_report(chunks, query, top_k=3):
    tokenized_chunks = [tokenize(chunk) for chunk in chunks]
    index = BM25Okapi(tokenized_chunks)
    query_tokens = tokenize(query)
    scores = index.get_scores(query_tokens)

    matches = []
    for chunk, tokens, score in zip(chunks, tokenized_chunks, scores):
        if any(term in tokens for term in query_tokens):
            matches.append((chunk, float(score)))

    matches.sort(key=lambda match: match[1], reverse=True)
    return matches[:top_k]


def main():
    report_path = Path(__file__).with_name("report.md")
    if not report_path.is_file():
        raise SystemExit("Place report.md beside this script in rag/.")

    report = report_path.read_text(encoding="utf-8-sig")
    chunks = chunk_by_section(report)
    if not chunks:
        raise SystemExit("The report contains no text to search.")

    query = "INC-2023-Q4-011"
    print(f"Query: {query}")

    for rank, (chunk, score) in enumerate(search_report(chunks, query), start=1):
        print(f"{rank}. {chunk.splitlines()[0]}")
        print(f"   BM25 score: {score:.3f}")
        print(f"   Preview: {chunk[:200]}\n")


if __name__ == "__main__":
    main()
