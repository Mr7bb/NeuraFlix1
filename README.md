# NeuraFlix Catálogo de Filmes

## Integrantes do Grupo
* **Pedro Diogo** 
* **Rodrigo Quintanilha**
* **Marcos Felipe**

## Sobre o Projeto
O **NeuraFlix** é um sistema desenvolvido em Python para gerenciamento de filmes. O objetivo é demonstrar o uso prático de **persistência de dados** (arquivos), manipulação de strings e organização modular de código.

## Funcionalidades
1.  **Cadastro:** Adicionar filmes com Nome, Ano e Gênero.
2.  **Listagem:** Ver filmes ordenados por Gênero, Avaliação ou Ordem de Cadastro.
3.  **Avaliação:** Dar notas de 0 a 10 para os filmes.
4.  **Favoritos:** Marcar filmes especiais com uma estrela (★).
5.  **Relatórios:** Exportar a lista completa para Excel (.csv).
6.  **Persistência:** Os dados não somem quando o programa fecha (salvos em JSON).

## Tecnologias e Bibliotecas
* **Python 3.x**
* `json` (Nativa): Para banco de dados.
* `csv` (Nativa): Para exportação de planilhas.
* `os` (Nativa): Para limpeza de tela e verificação de arquivos.

## Como Rodar o Projeto
1.  Certifique-se de ter o Python instalado.
2.  Mantenha os arquivos `main.py` e `neuraflix_funcoes.py` na mesma pasta.
3.  Abra o terminal na pasta do projeto.
4.  Execute o comando:
    ```bash
    python main.py
    ```

## Estrutura de Arquivos
* `main.py`: Arquivo principal (Menu e interface).
* `neuraflix_funcoes.py`: Lógica do sistema e banco de dados.
* `filmes.json`: Arquivo gerado automaticamente para salvar os filmes.
* `relatorio_filmes.csv`: Arquivo gerado ao exportar dados.