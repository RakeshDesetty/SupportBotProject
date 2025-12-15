import openai
import numpy as np

def answer_question(question, chunks, index):
    q_emb = openai.embeddings.create(
        model="text-embedding-3-small",
        input=question
    ).data[0].embedding

    D, I = index.search(np.array([q_emb]).astype("float32"), k=3)
    context = "\n".join([chunks[i] for i in I[0]])

    prompt = f"""You are a support bot.
Answer ONLY using the context below.
If the answer is not present, say "I don't know".

Context:
{context}

Question:
{question}
"""

    res = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return res.choices[0].message.content
