from models.imports import *

def main():
    print("Criando banco de dados e tabelas...")
    criar_tabelas()

    print("Inserindo dados iniciais...")
    inserir_dados()

    print("Exibindo relatório de pedidos...\n")
    relatorio_pedidos()

if __name__ == "__main__":
    main()
