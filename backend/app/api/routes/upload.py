# It takes a file (like a PDF), then:
# Extracts text
# Splits it into chunks
# Converts chunks into embeddings
# Stores them in a vector database 
from fastapi import APIRouter, UploadFile
from app.utils.pdf import extract_text
from app.services.chunking import chunk_text
from app.services.embedding import embed_texts
from app.services.vector_db import upsert_vectors

router = APIRouter()

@router.post("/")
# handles uploads
async def upload_file(file: UploadFile):
  text = extract_text(await file.read())
  chunks = chunk_text(text)
  embeddings = embed_texts(chunks)

  upsert_vectors(chunks, embeddings)
  
  return {"status": "upload and indexed", "chunks": len(chunks)}