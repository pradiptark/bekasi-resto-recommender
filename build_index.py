import os
from openai import OpenAI
import json
import numpy as np
import faiss
from dotenv import load_dotenv

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Load data
with open("resto.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Create embeddings
texts = [r["description"] for r in data]
embeddings = []
for t in texts:
    emb = client.embeddings.create(input=t, model="text-embedding-3-small").data[0].embedding
    embeddings.append(emb)

embeddings = np.array(embeddings).astype("float32")

# Build FAISS index
dim = embeddings.shape[1]
index = faiss.IndexFlatL2(dim)
index.add(embeddings)

# Save index + metadata
faiss.write_index(index, "resto.index")
with open("metadata.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"✅ Saved FAISS index with {len(data)} entries.")
