from modules.connectiondb import connect_db

def create_table():

    conn = connect_db()

    cursor = conn.cursor()

    cursor.execute("""
                   
    CREATE TABLE IF NOT EXISTS livros(
                   
    id INTEGER PRIMARY KEY AUTOINCREMENT,                
    nome TEXT,
    autor TEXT,
    genero TEXT, 
    data_lancamento INTEGER,
    quantidade_estoque INTEGER
                   
    )
                   
    """)

    conn.commit()
