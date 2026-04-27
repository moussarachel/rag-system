# Retrieval-Augmented Generation (RAG) 
from fastapi import FastAPI
from app.api.routes import upload, query

app = FastAPI()

# adds all routes from upload.py (this route is used to upload content)
app.include_router(upload.router, prefix="/upload")
# adds all routes from query.py
app.include_router(upload.router, prefix="/query")

@app.get("/")

# defines function that runs when / is visable
# returns JSON {"mesage": "RAG API running"}
# checks that FastAPI works, Server started, Routes loaded correctly
def root():
  return{"mesage": "RAG API running"}