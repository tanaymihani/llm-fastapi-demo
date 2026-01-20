from fastapi import FastAPI
from openai import OpenAI
import os

app = FastAPI()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@app.get("/")
def root():
    return {"message": "FastAPI is running"}

@app.get("/ask")
def ask(prompt: str):
    return {
        "prompt_received": prompt,
        "answer": "This is a mock LLM response demonstrating FastAPI + LLM integration."
    }
