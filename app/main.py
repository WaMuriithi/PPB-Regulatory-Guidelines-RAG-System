from app.ingestion.scraper import scrape_download 
from app.db import create_table, insert_records
from app.ingestion.loader import load_documents 
from app.ingestion.chunker import chunk_documents 
from app.rag.embedder import get_embeddings 
from app.rag.vectorstore import load_or_build_vectorstore 
from app.rag.retriever import retrieve
from app.rag.generator import get_llm, generate_answer

def run_pipeline():
    print("===Scrapping PDFs=========")
    filenames, pdf_links = scrape_download()

    print("==Saving metadata=========")
    create_table()
    insert_records(filenames, pdf_links)

    print("===Loading documents=========")
    docs = load_documents()
    print(f"Document: {len(docs)}, document type: {type(docs)}")

    print("===Chunking=========")
    chunks = chunk_documents(docs)

    print("==Embedding=========")
    embeddings = get_embeddings()

    print("==Building vectorstore=========")
    vectorstore = load_or_build_vectorstore(chunks, embeddings)

    print("\n\n==Ready for queries!============")

    llm = get_llm()

    while True:
        query = input("\nAsk a question on PPB regulatory activities (or 'exit'):")
        if query.lower().strip() == 'exit':
            print("👋 See you again. Always ready to answer your RA questions")
            break

        docs = retrieve(vectorstore, query)
        answer = generate_answer(llm, query, docs)

        print("\nAnswer: \n,", answer)

if __name__ == "__main__":
    run_pipeline() 
