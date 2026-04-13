import sqlite3 

def create_table():
    conn = sqlite3.connect('ppb_rag_db')
    cursor = conn.cursor()
    cursor.execute(""" 
        CREATE TABLE IF NOT EXISTS documents(
                filename TEXT,
                source_url TEXT
                )
    """)

    conn.commit()

def insert_records(filenames, pdf_links):
    for filename, url in zip(filenames, pdf_links):
        conn = sqlite3.connect('ppb_rag_db')
        cursor = conn.cursor()
        cursor.execute(""" 
                INSERT INTO documents(filename, source_url)
                VALUES(?,?)
                """, (filename.replace(".pdf", "").replace('_', " "), url)
                    )
        conn.commit()


