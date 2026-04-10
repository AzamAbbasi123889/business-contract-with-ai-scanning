from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from ingest import ingest_contract
from retriever import retrieve_context
from llm import analyze_contract
import uuid
import os

app = FastAPI()

# Allow React frontend to talk to backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:5174", 
        "http://localhost:5175",
        "http://localhost:5176",
        "http://localhost:5177"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Contract AI Backend Running ✅"}

@app.post("/upload")
async def upload_contract(file: UploadFile = File(...)):
    contract_id = str(uuid.uuid4())[:8]
    file_path = f"uploads/{contract_id}_{file.filename}"

    # Save file
    with open(file_path, "wb") as f:
        f.write(await file.read())

    # Ingest into ChromaDB
    result = ingest_contract(file_path, contract_id)
    result["contract_id"] = contract_id
    return result

@app.get("/analyze")
async def analyze(query: str, contract_id: str):
    # Get relevant context
    context = retrieve_context(query, contract_id)

    # Stream AI response
    return StreamingResponse(
        analyze_contract(query, context),
        media_type="text/plain"
    )