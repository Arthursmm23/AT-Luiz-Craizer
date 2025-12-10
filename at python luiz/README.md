# IMDb Top 250 Scraper

Projeto em Python para fazer scraping do IMDb Top 250, seguindo boas práticas de código limpo e modularização.

##  Estrutura do Projeto

```
.
├── main.py                    # Arquivo principal que orquestra o fluxo
├── utils.py                   # Funções auxiliares (config, classificação)
├── scraper.py                 # Módulo de scraping do IMDb
├── models.py                  # Classes (Movie, Series, TV)
├── database.py                # Operações de banco de dados (SQLite)
├── database_sqlalchemy.py     # Operações de banco de dados (SQLAlchemy)
├── analise.py                 # Análise de dados com pandas
├── exercicios/                # Pasta com todos os exercícios
│   ├── __init__.py           # Inicialização do pacote
│   ├── exercicio_1.py        # Exercício 1: Scraping básico
│   ├── exercicio_2.py        # Exercício 2: Título, ano e nota
│   ├── exercicio_3.py        # Exercício 3: Classe base TV
│   ├── exercicio_4.py        # Exercício 4: Classes Movie e Series
│   ├── exercicio_5.py        # Exercício 5: Lista de objetos
│   ├── exercicio_6.py        # Exercício 6: Banco de dados SQLAlchemy
│   ├── exercicio_7.py        # Exercício 7: Lendo dados com Pandas
│   ├── exercicio_8.py        # Exercício 8: Análise e exportação
│   ├── exercicio_9.py        # Exercício 9: Classificação textual
│   └── exercicio_10.py       # Exercício 10: Resumo por categoria
├── config.json                # Arquivo de configuração
├── requirements.txt           # Dependências do projeto
├── executar.bat               # Script batch para Windows
├── executar.ps1               # Script PowerShell
└── README.md                  # Este arquivo
```

##  Instalação

1. Clone ou baixe este projeto
2. Instale as dependências:

```bash
pip install -r requirements.txt
```

##  Configuração

Edite o arquivo `config.json` para personalizar:

```json
{
    "imdb_url": "https://www.imdb.com/chart/top/",
    "n_filmes": 250
}
```

- `imdb_url`: URL da página do IMDb Top 250
- `n_filmes`: Número de filmes a extrair (padrão: 250)

##  Como Usar

Execute o arquivo principal:

```bash
python main.py
```

O programa irá:
1. Carregar as configurações do `config.json`
2. Acessar a página do IMDb Top 250
3. Extrair os títulos dos filmes
4. Exibir os 10 primeiros títulos na tela

##  Módulos

### Módulos Core
- `scraper.py`: Responsável por fazer o scraping da página do IMDb
- `models.py`: Define as classes de dados (TV, Movie, Series)
- `database.py`: Operações de banco de dados SQLite
- `database_sqlalchemy.py`: Operações de banco de dados com SQLAlchemy
- `analise.py`: Ferramentas para análise de dados com pandas
- `utils.py`: Funções auxiliares (carregar_config, classificar_nota)

### Módulos de Exercícios (pasta `exercicios/`)
Cada exercício está em seu próprio arquivo dentro da pasta `exercicios/` para deixar mais organizado:
- `exercicios/exercicio_1.py`: Scraping básico - extração de títulos
- `exercicios/exercicio_2.py`: Extração completa - título, ano e nota
- `exercicios/exercicio_3.py`: Demonstração da classe base TV
- `exercicios/exercicio_4.py`: Demonstração das classes Movie e Series
- `exercicios/exercicio_5.py`: Criação da lista catalog com objetos
- `exercicios/exercicio_6.py`: Criação do banco de dados e inserção de dados
- `exercicios/exercicio_7.py`: Leitura do banco de dados com Pandas
- `exercicios/exercicio_8.py`: Análise de dados e exportação (CSV/JSON)
- `exercicios/exercicio_9.py`: Classificação textual das notas
- `exercicios/exercicio_10.py`: Resumo de filmes por categoria

### `main.py`
Arquivo principal que importa e executa todos os exercícios em sequência.

##  Exercício 1 - Scraping Básico

Este projeto implementa o Exercício 1:
- Acessa a página do IMDb Top 250
-  Baixa o HTML da página
-  Encontra os elementos que representam cada filme
-  Extrai o título de cada filme
-  Armazena em uma lista
-  Exibe os 10 primeiros títulos

##  Notas para Estudantes

Este projeto foi desenvolvido seguindo princípios de código limpo:

- **Modularização**: Cada funcionalidade está em seu próprio módulo
- **Separação de responsabilidades**: Cada classe/módulo tem uma função específica
- **Type hints**: Uso de anotações de tipo para melhor legibilidade
- **Docstrings**: Documentação clara de classes e funções
- **Tratamento de erros**: Código robusto com tratamento de exceções
- **Configuração externa**: Parâmetros em arquivo JSON, não hardcoded

##  Próximos Passos

Você pode expandir este projeto adicionando:
- Extração de mais informações (ano, rating, diretor, etc.)
- Persistência no banco de dados
- Análises estatísticas mais complexas
- Visualizações com matplotlib
- Interface gráfica ou web


