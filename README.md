# PPB Rag System (Kenya Pharmacy Guidelines)
A retrieval Argumented Generation(RAG) system for querying Pharmacy and Poisons Board (PPB) guidelines in Kenya touching on health product and technologies registration, pharmacovigilance, and pharmacy practice.
The project ingests publicly available PDF guidelines from the PPB website, builds a semantic search index, and enables context-aware question-answering using open source LLMs (DeepSeek). Ongoing development involves adding ICH, WHO, and FDA guidelines to fill gaps in PPB documents.
## 🚀 Gap Addressed
Regulatory documents are long, fragmented, and hard to search. Often, regulatory affairs professionals require quick and accurate answers to meet regulatory expectations when preparing dossiers and responding to queries, not downloading and perusing several guidelines. This project solves these challenges by extracting knowledge from PDFs, indexing this knowledge using embeddings, and retrieving accurate context from these knowledge bases to enable LLMs generate source-backed answers. Users can query the sources (documents and pages) for more information if required.
## 🏠 Architecture
```
User Query
    ⬇
Embedding (query)
    ⬇ 
FAISS Vector Search (Top-K chunks) 
    ⬇ 
Context Injection
    ⬇ 
LLM (DeepSeek) 
    ⬇ 
Answer + Sources (document and page)
```
## 📂 Project Structure
```
ppb_rag
|   .env
|   ppb_rag_db       # SQLite database for links
|   README.md
|   requirements.txt
|   
+---app
|   |   db.py
|   |   main.py
|   |   __init__.py
|   |   
|   +---ingestion
|   |   |   chunker.py
|   |   |   loader.py
|   |   |   scraper.py
|   |   |   __init__.py
|   |           
|   +---rag
|   |   |   embedder.py
|   |   |   generator.py
|   |   |   retriever.py
|   |   |   vectorstore.py
|   |   |   __init__.py
|           
+---data
|   +---raw_pdfs
|   |       guidelines_on_medicines_evaluation_and_registration.pdf
|   |       guideline_for_renewal_and_re_registration_of_marketing_authorization.pdf
|   |       
|   \---vectorstore
|           index.faiss
|           index.pkl
|           
\---venv
```
## ⚙ Tech Stack
+ Python
+ Langchain
+ FAISS (vector store)
+ Huggingface (Embeddings, DeepSeek LLM)
+ PyMuPDF (PDF parsing)
+ SQLite/PostgreSQL (metadata storage during development and production)
+ Selenium / BeautifulSoup (scraping and planned scraping upgrade)
## 🔁 Pipeline
1. **Scrapping**
   + Extract guidelines from PPB website. Working Selenium script developed and validated. BS4 script will be used in Colab due to speed and ease after uncovering the AJAX dynamic content loading.
2. **Document loading**
   + PDFs parsed into text using PyMuPDF loader due to robusteness, especially handling tables and process flows.
3. **Chunking**
   + RecursiveCharacterTextSplitter
   + Controlled chunk size(800) and chunk overlap (100) to prevent explosion and maintain meaning.
4. **Embedding**
   + Sentence Transformer (``all-MiniLM-L6-v2``): performant and small enough for development.
   + TPU/GPU on Colab for all guidelines planned.
5. **vector store**
   + FAISS index persisted locally for development validation.
6. **Retrieval**
   + Tok-K semantic search (3 documents)
7. **Generation**
   + DeepSeek R1 on Huggingface
   + Context-grounded responses with citations and page number
   + Production will allow chat for subsequent queries and provide download links for referenced documents.
## ⌚ Current Status
+ ✔ End-to-end pipeline validated with 2 documents (💀 Do not try full document load on your laptop! 24 hours wont be enough!)
+ ✔ FAISS persistence validated
+ ✔ Query -> Retrieval -> Answer flow working 
+ ✔ Large-scale guidelines ingestion (scaping) validated locally.
## 🔰 Lessons Learned
+ Chunking strategy impacts performance and cost. 
+ Vector stores are bigger than original documents.
+ CPUs are pretty junk here.
+ Seemingly static URLs are deceptive. Stealthy AJAX can do beginners a number.
## Next Steps
+ Replace Selenium scraper with BeautifulSoup
+ Add Gradio interface for web-based and quick interaction
+ Build FastAPI service for production use.
+ Use Google Colab to embed documents
+ Improve retrieval accuracy (reranking, hybrid search)
+ Add evaluations
  