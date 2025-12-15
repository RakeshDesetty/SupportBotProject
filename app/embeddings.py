import openai

def create_embeddings(chunks):
    embeddings = []
    for chunk in chunks:
        res = openai.embeddings.create(
            model="text-embedding-3-small",
            input=chunk
        )
        embeddings.append(res.data[0].embedding)
    return embeddings
