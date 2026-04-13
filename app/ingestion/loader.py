from langchain_community.document_loaders import PyMuPDFLoader 
import os 

DATA_DIR = "data/raw_pdfs"

def load_documents():
    docs = []
    
    for file in os.listdir(DATA_DIR):
        if file.endswith(".pdf"):
            loader = PyMuPDFLoader(os.path.join(DATA_DIR, file))
            documents = loader.load()

            for doc in documents:
                doc.metadata['source'] = file

                docs.extend(documents)
    return docs 
