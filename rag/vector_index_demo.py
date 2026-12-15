from sentence_transformers.util import cos_sim


class VectorIndex:
    def __init__(self, embeddings, chunks):
        self.embeddings = embeddings
        self.chunks = chunks

    def search(self, query_embedding, top_k=2):
        similarities = cos_sim(query_embedding, self.embeddings)[0]
        ranked_indexes = similarities.argsort(descending=True)[:top_k]

        results = []
        for index in ranked_indexes.tolist():
            distance = 1 - similarities[index].item()
            results.append((self.chunks[index], distance))

        return results


def show_results(store, model, question):
    query_embedding = model.encode(question)

    for rank, (chunk, distance) in enumerate(store.search(query_embedding), start=1):
        print(f"{rank}. {chunk.splitlines()[0]}")
        print(f"   Cosine distance: {distance:.3f}")
        print(f"   Preview: {chunk[:200]}\n")

store = VectorIndex(chunk_embeddings, chunks)
question = "What did Project Phoenix engineers do to reduce crashes during peak usage?"

show_results(store, embedding_model, question)
