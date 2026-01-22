import json
import csv
import os

# nome do arquivo onde os dados ficarão salvos (persistência)
ARQUIVO_BANCO = "filmes.json"

def carregar_dados():
    """
    Tenta carregar os dados do arquivo JSON.
    Se o arquivo não existir, retorna uma lista vazia.
    Usa tratamento de exceção para garantir que o programa não quebre.
    """
    if not os.path.exists(ARQUIVO_BANCO):
        return [] # Retorna lista vazia se for a primeira vez
    
    try:
        # 'r' significa leitura (read), encoding='utf-8' aceita acentos
        with open(ARQUIVO_BANCO, 'r', encoding='utf-8') as arquivo:
            dados = json.load(arquivo)
            return dados
    except Exception as e:
        print(f"Erro ao carregar dados: {e}")
        return []

def salvar_dados(lista_filmes):
    """
    Salva a lista de filmes no arquivo JSON.
    Isso garante a persistência dos dados (Item obrigatório).
    """
    try:
        # 'w' significa escrita (write), indent=4 deixa o JSON bonitinho
        with open(ARQUIVO_BANCO, 'w', encoding='utf-8') as arquivo:
            json.dump(lista_filmes, arquivo, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"Erro ao salvar dados: {e}")

def exportar_para_csv(lista_filmes):
    """
    Gera um relatório em CSV (Excel).
    Atende ao critério de manipular diferentes tipos de arquivos.
    """
    if not lista_filmes:
        print("Não há dados para exportar.")
        return

    nome_arquivo = "relatorio_filmes.csv"
    try:
        with open(nome_arquivo, 'w', newline='', encoding='utf-8-sig') as csvfile:
            campos = ['nome', 'ano', 'genero', 'nota', 'favorito']
            escritor = csv.DictWriter(csvfile, fieldnames=campos, delimiter=';')
            
            escritor.writeheader() # Escreve o cabeçalho
            for filme in lista_filmes:
                escritor.writerow(filme)
        print(f"\nSucesso! Relatório salvo como '{nome_arquivo}'.")
    except Exception as e:
        print(f"Erro ao exportar CSV: {e}")

def adicionar_filme(nome, ano, genero):
    """Adiciona um novo filme à lista e salva."""
    filmes = carregar_dados()
    
    novo_filme = {
        "nome": nome,
        "ano": ano,
        "genero": genero,
        "nota": 0.0,      # Começa com 0
        "favorito": False # Começa não favoritado
    }
    
    filmes.append(novo_filme)
    salvar_dados(filmes)
    print(f"\nFilme '{nome}' adicionado com sucesso!")

def buscar_filme(nome_busca, filmes):
    """Função auxiliar para encontrar um filme pelo nome."""
    for filme in filmes:
        if filme['nome'].lower() == nome_busca.lower():
            return filme
    return None

def avaliar_filme(nome_filme, nova_nota):
    """Altera a nota de um filme existente."""
    filmes = carregar_dados()
    filme_encontrado = buscar_filme(nome_filme, filmes)
    
    if filme_encontrado:
        filme_encontrado['nota'] = nova_nota
        salvar_dados(filmes) # Atualiza o arquivo
        print(f"\nNota do filme '{nome_filme}' atualizada para {nova_nota}!")
    else:
        print("\nFilme não encontrado.")

def favoritar_filme(nome_filme):
    """Alterna o status de favorito (True/False)."""
    filmes = carregar_dados()
    filme_encontrado = buscar_filme(nome_filme, filmes)
    
    if filme_encontrado:
        # Inverte o valor booleano (se é True vira False, se é False vira True)
        status_atual = filme_encontrado['favorito']
        filme_encontrado['favorito'] = not status_atual
        salvar_dados(filmes)
        
        estado = "Favoritado" if filme_encontrado['favorito'] else "Desfavoritado"
        print(f"\nFilme '{nome_filme}' foi {estado}!")
    else:
        print("\nFilme não encontrado.")

def listar_filmes(filtro="todos"):
    """
    Lista filmes ordenados.
    filtro pode ser: 'todos', 'genero' ou 'nota'.
    """
    filmes = carregar_dados()
    
    if not filmes:
        print("\nNenhum filme cadastrado ainda.")
        return

    # Lógica de ordenação (sort)
    if filtro == "genero":
        # Ordena alfabeticamente pelo gênero
        filmes.sort(key=lambda x: x['genero'])
        print("\n Lista por Gênero")
    elif filtro == "nota":
        # Ordena pela nota (do maior para o menor -> reverse=True)
        filmes.sort(key=lambda x: x['nota'], reverse=True)
        print("\n Lista por Melhores Avaliados")
    else:
        print("\n Todos os Filmes")

    print(f"{'NOME':<25} | {'ANO':<6} | {'GÊNERO':<15} | {'NOTA':<5} | {'FAV'}")
    print("-" * 70)
    
    for f in filmes:
        fav_icon = "★" if f['favorito'] else " "
        print(f"{f['nome']:<25} | {f['ano']:<6} | {f['genero']:<15} | {f['nota']:<5} | {fav_icon}")