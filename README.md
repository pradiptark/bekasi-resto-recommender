# 🍜 Bekasi Restaurant Recommender

### **👉 [Try it on Streamlit](https://bekasi-resto-recommender.streamlit.app)**

An AI chatbot that recommends restaurants using **RAG (Retrieval-Augmented Generation)**. Built with **Streamlit**, **FAISS**, and **OpenAI embeddings**.  
You can ask things like:  
> “Top 3 restaurants in Bekasi”  
> “Affordable cafes open until midnight”  
> “I'm craving for anything spicy rn”  
> “Any info on noodles?”

---

## ⚙️ How It Works
1. 🧠 Each restaurant description is embedded using `text-embedding-3-small`.  
2. 🔍 FAISS finds the most relevant restaurants for your query.  
3. 💬 GPT 4.0 mini model generates a natural response based on those results.  

---

## 🧰 Tech Stack
- **Streamlit** — UI  
- **OpenAI** — embeddings + GPT  
- **FAISS** — vector search  
- **Pandas** — CSV handling  

---

## 🚀 Run Locally
### Clone this repo and install requirements.txt:
```bash
git clone https://github.com/pradiptark/bekasi-resto-recommender
cd bekasi-resto-recommender
pip install -r requirements.txt
```
### Create a .env file:
```bash
OPENAI_API_KEY=your_openai_api_key
```
### Then run:
```bash
streamlit run app.py
```