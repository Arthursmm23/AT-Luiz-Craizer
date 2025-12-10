"""
Exercício 7: Lendo os dados do banco com Pandas
Carrega as tabelas do banco de dados em DataFrames do Pandas.
"""

import pandas as pd
from sqlalchemy import create_engine


def executar_exercicio_7() -> tuple:
    """
    Executa o Exercício 7: leitura do banco de dados com Pandas.
    
    Returns:
        Tupla com (df_movies, df_series)
    """
    print("\n" + "=" * 60)
    print("EXERCÍCIO 7: Lendo os dados do banco com Pandas")
    print("=" * 60)
    
    # Inicializar DataFrames vazios para garantir que existam no escopo
    df_movies = pd.DataFrame()
    df_series = pd.DataFrame()
    
    try:
        # Criar engine para conexão com o banco de dados
        engine = create_engine('sqlite:///imdb.db', echo=False)
        print("\nConexão com o banco de dados estabelecida com sucesso!")
        
        # Ler tabela movies para DataFrame
        try:
            print("\nLendo tabela 'movies'...")
            df_movies = pd.read_sql_table('movies', con=engine)
            print(f" Tabela 'movies' carregada com sucesso! ({len(df_movies)} registros)")
        except Exception as e:
            print(f" Erro ao ler tabela 'movies': {e}")
            df_movies = pd.DataFrame()  
        
        # Ler tabela series para DataFrame
        try:
            print("Lendo tabela 'series'...")
            df_series = pd.read_sql_table('series', con=engine)
            print(f" Tabela 'series' carregada com sucesso! ({len(df_series)} registros)")
        except Exception as e:
            print(f" Erro ao ler tabela 'series': {e}")
            df_series = pd.DataFrame()  
        
        # Exibir as 5 primeiras linhas de cada DataFrame
        if not df_movies.empty:
            print("\n" + "-" * 60)
            print("Primeiras 5 linhas do DataFrame 'movies':")
            print("-" * 60)
            print(df_movies.head())
            print(f"\nShape do DataFrame movies: {df_movies.shape}")
            print(f"Colunas: {list(df_movies.columns)}")
        else:
            print("\nDataFrame 'movies' está vazio ou não foi possível carregar.")
        
        if not df_series.empty:
            print("\n" + "-" * 60)
            print("Primeiras 5 linhas do DataFrame 'series':")
            print("-" * 60)
            print(df_series.head())
            print(f"\nShape do DataFrame series: {df_series.shape}")
            print(f"Colunas: {list(df_series.columns)}")
        else:
            print("\nDataFrame 'series' está vazio ou não foi possível carregar.")
        
    except Exception as e:
        print(f"\n Erro ao estabelecer conexão com o banco de dados: {e}")
        print("Verifique se o arquivo 'imdb.db' existe e está acessível.")
        df_movies = pd.DataFrame()
        df_series = pd.DataFrame()
    
    return df_movies, df_series

