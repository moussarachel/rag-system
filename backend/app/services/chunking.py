# splits a long string into smaller chunks with some overlap between them
# overlap prevents loosing context between chunks
def chunk_text(text, chunk_size=500, overlap=50):
  chunks = []
  start = 0

  while start < len(text):
    end = start + chunk_size 
    chunks.append(text[start:end])
    start += chunk_size - overlap

  return chunks

