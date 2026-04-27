from fastapi import APIRouter
from app.models.schemas import QueryRequest
from app.services.embedding import embed_query
from app.services.retrieval import retrieve_chunks
from app.services.llm import generate_answer

router = APIRouter()

@router.post("/")
def query_rag(req: QueryRequest):
  query_embedding = embed_query(req.question)
  chunks = retrieve_chunks(query_embedding)
  answer = generate_answer(req.questions, chunks)
  
  return {"answer" : answer, "sources": chunks}