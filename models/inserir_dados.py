from datetime import datetime
from models.banco import conectar_banco

def inserir_dados():
    conn = conectar_banco()
    cursor = conn.cursor()

    autores = [
        ("Robert C. Martin",),
        ("Andy Hunt",),
        ("Dave Thomas",),
        ("Erich Gamma",),
        ("Richard Helm",),
        ("Ralph Johnson",),
        ("John Vlissides",)
    ]
    cursor.executemany("INSERT INTO Autor (nome) VALUES (?)", autores)

    livros = [
        ("Código Limpo", "Engenharia de Software", 2008),
        ("O Codificador Limpo", "Engenharia de Software", 2011),
        ("O Programador Pragmático: De Aprendiz a Mestre", "Desenvolvimento", 1999),
        ("Padrões de Projetos: Soluções Reutilizáveis de Software Orientados a Objetos", "Arquitetura de Software", 1994),
        ("Arquitetura Limpa", "Engenharia de Software", 2017)
    ]
    cursor.executemany("INSERT INTO Livro (titulo, genero, ano_publicacao) VALUES (?, ?, ?)", livros)

    livro_autores = [
        (1, 1), (2, 1), (3, 2), (3, 3),
        (4, 4), (4, 5), (4, 6), (4, 7), (5, 1)
    ]
    cursor.executemany("INSERT INTO LivroAutor (id_livro, id_autor) VALUES (?, ?)", livro_autores)

    clientes = [
        ("Francisco", "12345678900", "francisco@email.com"),
        ("Maria", "98765432100", "maria@email.com"),
        ("João", "11122233344", "joao@email.com"),
        ("Ana", "55566677788", "ana@email.com"),
        ("Pedro", "99988877766", "pedro@email.com")
    ]
    cursor.executemany("INSERT INTO Cliente (nome, cpf, email) VALUES (?, ?, ?)", clientes)

    for i in range(1, 6):
        cursor.execute("INSERT INTO Pedido (data_pedido, id_cliente) VALUES (?, ?)", 
                    (datetime.now().strftime("%Y-%m-%d"), i))

    pedido_livros = [(1, 1), (2, 2), (3, 3), (4, 4), (5, 5)]
    cursor.executemany("INSERT INTO PedidoLivro (id_pedido, id_livro) VALUES (?, ?)", pedido_livros)

    conn.commit()
    conn.close()
