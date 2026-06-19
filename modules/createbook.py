from modules.connectiondb import connect_db

def create_book(
    nome,
    autor,
    genero,
    data_lancamento,
    quantidade_estoque
):
    
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
                   
    INSERT INTO livros (
                   
        nome,
        autor,
        genero,
        data_lancamento,
        quantidade_estoque
                   
    )
    VALUES(
        ?,
        ?,
        ?,
        ?,
        ?          
    )
                   
    """, 
    (nome, autor, genero, data_lancamento, quantidade_estoque ))

    conn.commit()
    conn.close()

    return True
