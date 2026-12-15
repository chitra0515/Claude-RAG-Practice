from pathlib import Path

from sentence_transformers import SentenceTransformer

from chunking_demo import chunk_by_section


def main():
    report_path = Path(__file__).with_name("report.md")
    report = report_path.read_text(encoding="utf-8-sig")
    chunks = chunk_by_section(report)

    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    question = "What did the team do to stop crashes under heavy use?"

    chunk_embeddings = model.encode(chunks)
    question_embedding = model.encode(question)

    print("Chunks embedded:", len(chunk_embeddings))
    print("Numbers per chunk:", len(chunk_embeddings[0]))
    print("Numbers in the question embedding:", len(question_embedding))
    print("First 5 numbers in the question embedding:", question_embedding[:5])


if __name__ == "__main__":
    main()
