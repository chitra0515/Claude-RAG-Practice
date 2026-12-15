from pathlib import Path

from sentence_transformers import SentenceTransformer
from sentence_transformers.util import cos_sim

from chunking_demo import chunk_by_section


def build_rag_prompt(question, chunks, model, chunk_embeddings):
    question_embedding = model.encode(question)
    scores = cos_sim(question_embedding, chunk_embeddings)[0]

    best_index = int(scores.argmax().item())
    best_chunk = chunks[best_index]

    prompt = f"""Answer the question using only the report excerpt below.
Name the section you used. If the excerpt does not provide enough evidence,
say so.

<question>
{question}
</question>

<report_excerpt>
{best_chunk}
</report_excerpt>"""

    return best_chunk, scores[best_index].item(), prompt


def main():
    report_path = Path(__file__).with_name("report.md")
    if not report_path.is_file():
        raise SystemExit("Place report.md in the rag folder beside this script.")

    report = report_path.read_text(encoding="utf-8-sig")
    chunks = chunk_by_section(report)
    if not chunks:
        raise SystemExit("The report contains no text to search.")

    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    chunk_embeddings = model.encode(chunks)

    question = "What did Project Phoenix engineers do to reduce crashes during peak usage?"
    best_chunk, score, prompt = build_rag_prompt(
        question, chunks, model, chunk_embeddings
    )

    print("Best matching section:", best_chunk.splitlines()[0])
    print(f"Cosine similarity: {score:.3f}")
    print("\nPrompt to copy into Claude:\n")
    print(prompt)


if __name__ == "__main__":
    main()
