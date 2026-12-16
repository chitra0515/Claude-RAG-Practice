from pathlib import Path

from sentence_transformers import SentenceTransformer

from bm25_search_demo import search_report
from chunking_demo import chunk_by_section
from vector_index_demo import VectorIndex


def reciprocal_rank_fusion(rankings, k=60):
    scores = {}

    for ranking in rankings:
        for rank, (chunk, _) in enumerate(ranking, start=1):
            scores[chunk] = scores.get(chunk, 0.0) + 1 / (k + rank)

    return sorted(scores.items(), key=lambda item: item[1], reverse=True)


def show_hybrid_results(question, chunks, model, vector_index):
    query_embedding = model.encode(question)
    vector_results = vector_index.search(query_embedding, top_k=5)
    bm25_results = search_report(chunks, question, top_k=5)
    hybrid_results = reciprocal_rank_fusion([vector_results, bm25_results])

    print(f"Question: {question}")

    result_lists = [
        ("Vector search", "cosine distance", vector_results),
        ("BM25 search", "BM25 score", bm25_results),
        ("Hybrid search", "RRF score", hybrid_results),
    ]

    for label, score_label, results in result_lists:
        print(f"\n{label}")
        for rank, (chunk, score) in enumerate(results[:3], start=1):
            heading = chunk.splitlines()[0]
            print(f"{rank}. {heading} ({score_label}: {score:.4f})")


def main():
    report_path = Path(__file__).with_name("report.md")
    if not report_path.is_file():
        raise SystemExit("Place report.md beside this script in rag/.")

    report = report_path.read_text(encoding="utf-8-sig")
    chunks = chunk_by_section(report)
    if not chunks:
        raise SystemExit("The report contains no text to search.")

    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    vector_index = VectorIndex(model.encode(chunks), chunks)

    show_hybrid_results(
        "What happened with INC-2023-Q4-011?",
        chunks,
        model,
        vector_index,
    )


if __name__ == "__main__":
    main()
