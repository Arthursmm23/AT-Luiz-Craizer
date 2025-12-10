"""
Arquivo principal do projeto - IMDb Top 250 Scraper.
Este arquivo orquestra todo o fluxo do trabalho importando e executando cada exercício.
"""

from scraper import IMDbScraper
from utils import carregar_config
from exercicios import (
    executar_exercicio_1,
    executar_exercicio_2,
    executar_exercicio_3,
    executar_exercicio_4,
    executar_exercicio_5,
    executar_exercicio_6,
    executar_exercicio_7,
    executar_exercicio_8,
    executar_exercicio_9,
    executar_exercicio_10,
)


def main():
    """Função principal que executa o fluxo completo do trabalho."""
    print("=" * 60)
    print("IMDb Top 250 Scraper - Projeto de Estudo")
    print("=" * 60)
    print()
    
    # Carregar configurações
    config = carregar_config()
    url = config.get("imdb_url", "https://www.imdb.com/chart/top/")
    n_filmes = config.get("n_filmes", 250)
    
    # Criar scraper
    scraper = IMDbScraper(url)
    
    # Exercício 1: Scraping básico
    titulos = executar_exercicio_1(scraper, n_filmes)
    
    # Exercício 2: Informações completas
    filmes = executar_exercicio_2(scraper, n_filmes)
    
    # Exercício 3: Classe base TV
    executar_exercicio_3()
    
    # Exercício 4: Classes Movie e Series
    executar_exercicio_4()
    
    # Exercício 5: Lista de objetos
    catalog = executar_exercicio_5(filmes)
    
    # Exercício 6: Banco de dados SQLAlchemy
    db_manager, estatisticas = executar_exercicio_6(catalog)
    
    # Exercício 7: Lendo dados com Pandas
    df_movies, df_series = executar_exercicio_7()
    
    # Exercício 8: Análise e exportação
    executar_exercicio_8(df_movies, df_series)
    
    # Exercício 9: Classificação textual
    df_movies = executar_exercicio_9(df_movies)
    
    # Exercício 10: Resumo por categoria
    executar_exercicio_10(df_movies)
    
    print("\n" + "=" * 60)
    print("Todos os exercícios foram executados com sucesso!")
    print("=" * 60)


if __name__ == "__main__":
    main()
