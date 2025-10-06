from models.banco import conectar_banco

def relatorio_pedidos():
    """Retorna e exibe os pedidos com nome do livro, autor, gênero e data do pedido."""
    conn = conectar_banco()
    cursor = conn.cursor()

    query = """
    SELECT 
        L.titulo AS Livro,
        A.nome AS Autor,
        L.genero AS Genero,
        P.data_pedido AS Data_Pedido
    FROM Pedido P
    JOIN PedidoLivro PL ON P.id_pedido = PL.id_pedido
    JOIN Livro L ON PL.id_livro = L.id_livro
    JOIN LivroAutor LA ON L.id_livro = LA.id_livro
    JOIN Autor A ON LA.id_autor = A.id_autor
    ORDER BY P.id_pedido;
    """

    print("\nRELATÓRIO DE PEDIDOS:\n")
    for row in cursor.execute(query):
        print(f"Livro: {row[0]}\nAutor: {row[1]}\nGênero: {row[2]}\nData do Pedido: {row[3]}\n{'-'*60}")

    conn.close()
