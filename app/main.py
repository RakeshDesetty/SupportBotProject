from fastapi import FastAPI
from dotenv import load_dotenv
from app.crawler import crawl_website
from app.cleaner import clean_text
from app.chunker import chunk_text
from app.embeddings import create_embeddings
from app.vector_store import build_faiss_index
from app.rag import answer_question

load_dotenv()

app = FastAPI()

URL = "https://example.com"

raw = crawl_website(URL)
cleaned = clean_text(raw)
chunks = chunk_text(cleaned)
embeddings = create_embeddings(chunks)
index = build_faiss_index(embeddings)

@app.get("/ask")
def ask(question: str):
    return {"answer": answer_question(question, chunks, index)}
