from fastapi import FastAPI
from pydantic import BaseModel
from config import GROQ_API_KEY
#
app = FastAPI()

class QueryRequest(BaseModel):
    query: str

def process_query(query: str):
    # Simulating LLM call using API key
    return f"[Using API KEY: {GROQ_API_KEY[:5]}***] AI Response to: {query}"

@app.post("/query")
def query_handler(request: QueryRequest):
    response = process_query(request.query)
    return {"response": response}

@app.get("/")
def home():
    return {"message": "Secure AI App Running"}