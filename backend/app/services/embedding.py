from openai import OpenAI

client = OpenAI()

# converts text to embeddings (vectors)
def embed_texts(texts):
  # call openAI's embeddings endpoints, generate embeddings for this input
  response = client.embeddings.create(
    # lightweight embedding model
    model="text-embedding-3-small",
    input=texts
  )
  return [e.embedding for e in response.data]

# handles case where user asks one question at a time
def embed_query(query):
  return embed_texts([query])[0]