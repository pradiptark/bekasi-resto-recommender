import os
import json
import numpy as np
from openai import OpenAI
from dotenv import load_dotenv
import faiss

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Load FAISS index + metadata
index = faiss.read_index("resto.index")
with open("metadata.json", "r", encoding="utf-8") as f:
    metadata = json.load(f)

def load_resto(query, k=5):
    q_emb = np.array(client.embeddings.create(
        input=query,
        model="text-embedding-3-small"
    ).data[0].embedding, dtype="float32").reshape(1, -1)

    D, I = index.search(q_emb, k)
    results = [metadata[i] for i in I[0]]
    return results

class RestoAgent:
    def __init__(self):
        pass

    def generate_reply(self, user_query, history=None):
        # Retrieve context
        results = load_resto(user_query)
        context_text = "\n\n".join([
        f"{r['name']} — {r['type']} ({r.get('category','')}, {r.get('price_range','')})\n"
        f"Address: {r['address']}\n"
        f"{r['description']}"
        for r in results
    ])

        # Create prompt
        system_prompt = (
            "You are a friendly restaurant recommendation chatbot for Bekasi. "
            "Use the following context about restaurants to answer user queries.\n\n"
            f"Context:\n{context_text}\n\n"
            "Answer concisely and clearly, and only based on the above context."
        )

        # Generate reply
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_query},
        ]

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages
        )

        return response.choices[0].message.content.strip()
