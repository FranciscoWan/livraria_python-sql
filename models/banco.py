import sqlite3

def conectar_banco():
    """Cria e retorna a conexão com o banco SQLite."""
    return sqlite3.connect("livraria.db")

def criar_tabelas():
    """Cria as tabelas necessárias no banco de dados."""
    conn = conectar_banco()
    cursor = conn.cursor()

    cursor.executescript("""
    CREATE TABLE IF NOT EXISTS Autor (
        id_autor INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL
    );

    CREATE TABLE IF NOT EXISTS Livro (
        id_livro INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT NOT NULL,
        genero TEXT NOT NULL,
        ano_publicacao INTEGER
    );

    CREATE TABLE IF NOT EXISTS LivroAutor (
        id_livro INTEGER,
        id_autor INTEGER,
        FOREIGN KEY (id_livro) REFERENCES Livro(id_livro),
        FOREIGN KEY (id_autor) REFERENCES Autor(id_autor)
    );

    CREATE TABLE IF NOT EXISTS Cliente (
        id_cliente INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        cpf TEXT UNIQUE NOT NULL,
        email TEXT
    );

    CREATE TABLE IF NOT EXISTS Pedido (
        id_pedido INTEGER PRIMARY KEY AUTOINCREMENT,
        data_pedido TEXT NOT NULL,
        id_cliente INTEGER,
        FOREIGN KEY (id_cliente) REFERENCES Cliente(id_cliente)
    );

    CREATE TABLE IF NOT EXISTS PedidoLivro (
        id_pedido INTEGER,
        id_livro INTEGER,
        FOREIGN KEY (id_pedido) REFERENCES Pedido(id_pedido),
        FOREIGN KEY (id_livro) REFERENCES Livro(id_livro)
    );
    """)

    conn.commit()
    conn.close()
