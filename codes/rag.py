def chunk_text(text, chunk_size=800, overlap=100):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end - overlap

    return chunks


def retrieve_relevant_chunks(question, chunks, top_k=5):
    q = question.lower()
    scored = []

    for c in chunks:
        score = sum(1 for w in q.split() if w in c.lower())
        scored.append((score, c))

    scored.sort(reverse=True)
    return [c for _, c in scored[:top_k]]
def chunk_text(text, size=500, overlap=100):
    words = text.split()
    chunks = []

    for i in range(0, len(words), size - overlap):
        chunk = " ".join(words[i:i+size])
        chunks.append(chunk)

    return chunks

