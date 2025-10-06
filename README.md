# 📚 Sistema de Gerenciamento de Livraria (Python + SQL)

Este projeto implementa um **sistema de gerenciamento de livraria** utilizando **Python** e **SQLite**.  
O sistema gerencia **autores, livros, clientes e pedidos**, permitindo consultar informações completas sobre os pedidos realizados, incluindo o nome do livro, autor, gênero e data do pedido.

---

## 🧩 Estrutura do Projeto

```
livraria_sql/
│
├── main.py
└── models/
    ├── __init__.py
    ├── banco.py           # Criação e conexão do banco de dados
    ├── inserir_dados.py   # Inserção inicial de registros
    ├── consultas.py       # Consultas SQL (relatórios)
    └── imports.py         # Centralização de imports
```

---

## ⚙️ Funcionalidades

### 🏗️ Banco de Dados
O banco é criado automaticamente em **SQLite**, contendo as tabelas:

- **Autor** — dados dos autores (id, nome)
- **Livro** — informações dos livros (id, título, gênero, ano)
- **Cliente** — informações dos clientes (id, nome, CPF, email)
- **Pedido** — dados dos pedidos (id, data, cliente)
- **LivroAutor** — tabela intermediária (relação M:N entre livros e autores)
- **PedidoLivro** — tabela intermediária (relação M:N entre pedidos e livros)

---

## 📘 Regras de Negócio

- Um **livro** pode ter **um ou mais autores**
- Um **autor** pode ter **vários livros**
- Um **cliente** pode fazer **vários pedidos**
- Um **pedido** pertence a **apenas um cliente**
- Cada **pedido** contém um ou mais **livros**

---

## ▶️ Execução

Para rodar o projeto, execute o arquivo principal:

```bash
python main.py
```

O script irá:

1. Criar o banco de dados `livraria.db`
2. Criar todas as tabelas necessárias
3. Inserir automaticamente 5 pedidos de exemplo
4. Exibir um relatório com:
   - Nome do livro  
   - Nome do autor  
   - Gênero  
   - Data do pedido

---

## 📊 Exemplo de Saída

```
📚 RELATÓRIO DE PEDIDOS:

Livro: Código Limpo
Autor: Robert C. Martin
Gênero: Engenharia de Software
Data do Pedido: 2025-10-06
------------------------------------------------------------
Livro: O Codificador Limpo
Autor: Robert C. Martin
Gênero: Engenharia de Software
Data do Pedido: 2025-10-06
------------------------------------------------------------
Livro: O Programador Pragmático: De Aprendiz a Mestre
Autor: Andy Hunt
Gênero: Desenvolvimento
Data do Pedido: 2025-10-06
------------------------------------------------------------
Livro: Padrões de Projetos: Soluções Reutilizáveis de Software Orientados a Objetos
Autor: Erich Gamma
Gênero: Arquitetura de Software
Data do Pedido: 2025-10-06
------------------------------------------------------------
Livro: Arquitetura Limpa
Autor: Robert C. Martin
Gênero: Engenharia de Software
Data do Pedido: 2025-10-06
------------------------------------------------------------
```

---

## 💡 Tecnologias Utilizadas
- **Python 3.12+**
- **SQLite (banco de dados local)**
- **Programação Orientada a Objetos**
- **Módulos e pacotes Python**

---

## 🧠 Conceitos Aplicados
- Modelagem de banco de dados relacional  
- Relacionamentos **1:N** e **N:N**  
- Uso do módulo `sqlite3` no Python  
- CRUD simplificado (Create e Read)  
- Estrutura modular de projeto  

---

## 👨‍💻 Autor
Desenvolvido por **Francisco**, como parte dos estudos de **Python + SQL e Programação Orientada a Objetos**.
