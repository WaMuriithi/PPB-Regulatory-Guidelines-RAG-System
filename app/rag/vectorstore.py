from langchain_community.vectorstores import FAISS 
from pathlib import Path

VECTOR_DB_DIR = Path('data').resolve() /"vectorstore"
VECTOR_DB_DIR.mkdir(parents=True, exist_ok=True)

def load_or_build_vectorstore(chunks, embeddings):
    
    try:
        vs = FAISS.load_local(
            str(VECTOR_DB_DIR),
            embeddings,
            allow_dangerous_deserialization=True
        )
        print("[INFO] Loaded existing vectorstore")
        return vs 
    
    except:
        print("[INFO] No vectorstore found. Re/Building new vectorstore...")
        vs = FAISS.from_documents(chunks, embeddings)
        vs.save_local(str(VECTOR_DB_DIR))
        print(f"[INFO] Vectorstore saved at {VECTOR_DB_DIR}")
        return vs