import neuraflix_funcoes as nf # Importando nosso módulo
import os

def limpar_tela():
    "Limpa a tela do terminal para ficar mais organizado."
    os.system('cls' if os.name == 'nt' else 'clear')

def menu():
    while True:
        print("NEURAFLIX; ")
        print("1. Adicionar Filme")
        print("2. Listar Filmes (Geral)")
        print("3. Listar por Gênero")
        print("4. Listar Melhores Avaliados")
        print("5. Avaliar um Filme")
        print("6. Favoritar/Desfavoritar")
        print("7. Exportar Relatório (CSV)")
        print("0. Sair")
        
        opcao = input("\nEscolha uma opção: ")

        # Tratamento de erro genérico para fluxo seguro
        try:
            if opcao == "1":
                nome = input("Nome do filme: ")
                # Tratamento de erro específico para número (int)
                try:
                    ano = int(input("Ano de lançamento: "))
                except ValueError:
                    print("Erro: O ano deve ser um número inteiro!")
                    continue
                
                genero = input("Gênero (ex: Ação, Drama): ")
                nf.adicionar_filme(nome, ano, genero)

            elif opcao == "2":
                nf.listar_filmes("todos")

            elif opcao == "3":
                nf.listar_filmes("genero")

            elif opcao == "4":
                nf.listar_filmes("nota")

            elif opcao == "5":
                nome = input("Qual o nome do filme para avaliar? ")
                try:
                    nota = float(input("Dê uma nota (0 a 10): "))
                    if 0 <= nota <= 10:
                        nf.avaliar_filme(nome, nota)
                    else:
                        print("A nota deve ser entre 0 e 10.")
                except ValueError:
                    print("Erro: Digite um número válido para a nota (use ponto para decimais).")

            elif opcao == "6":
                nome = input("Qual o nome do filme para favoritar? ")
                nf.favoritar_filme(nome)
            
            elif opcao == "7":
                lista = nf.carregar_dados()
                nf.exportar_para_csv(lista)

            elif opcao == "0":
                print("Saindo do NeuraFlix... Até mais!")
                break

            else:
                print("Opção inválida!")
        
        except Exception as erro:
            print(f"Ocorreu um erro inesperado: {erro}")
        
        input("\nPressione Enter para continuar...")
        limpar_tela()

# Executa o programa
if __name__ == "__main__":
    menu()