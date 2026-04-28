# formats text chunks and embeddings into Pinecone’s required structure and stores them so they can be retrieved later for semantic search
from pinecone import Pinecone

pc = Pinecone(api_key="pcsk_6vznRx_LiUHoi45XWdAj7f5q6LJbBX9aydeHpce43L7nGaiDEM7ve6u4Bcc8ptxDdDuFt7")
# storage container for embeddings
index = pc.Index("rag-index")

# stores data into Pinecone
def upsert_vectors(chunks, embeddings):
  vectors = []
  for i, (chunk, emb) in enumerate(zip(chunks, embeddings)):
    vectors.append({
      "id": str(i),
      "values": emb,
      "metadata": {"text": chunk} # stores original text alongside embedding
    })
  index.upsert(vectors=vectors) # sends all vectors to Pinecone and stores them, upsert: insert if new, update if already exists
    