"""
Exercício 8: Análise e exportação de filmes e séries
Realiza análise dos dados e exporta para CSV e JSON.
"""

import pandas as pd
import os


def executar_exercicio_8(df_movies: pd.DataFrame, df_series: pd.DataFrame):
    """
    Executa o Exercício 8: análise e exportação de dados.
    
    Args:
        df_movies: DataFrame com dados de filmes
        df_series: DataFrame com dados de séries
    """
    print("\n" + "=" * 60)
    print("EXERCÍCIO 8: Análise e exportação de filmes e séries")
    print("=" * 60)
    
    if not df_movies.empty:
        try:
            # Ordenar filmes pela nota (do maior para o menor)
            print("\nOrdenando filmes por nota (maior para menor)...")
            df_movies_ordenado = df_movies.sort_values(by='rating', ascending=False)
            print(f" Filmes ordenados com sucesso!")
            
            # Filtrar filmes com nota maior que 9.0
            print("\nFiltrando filmes com nota > 9.0...")
            df_filmes_filtrados = df_movies_ordenado[df_movies_ordenado['rating'] > 9.0]
            print(f" Filtro aplicado! {len(df_filmes_filtrados)} filmes com nota > 9.0")
            
            # Exibir os 5 filmes com melhor avaliação após o filtro
            print("\n" + "-" * 60)
            print("Os 5 filmes com melhor avaliação (nota > 9.0):")
            print("-" * 60)
            top_5 = df_filmes_filtrados.head(5)
            for idx, row in top_5.iterrows():
                print(f"{row['title']} ({int(row['year'])}) - Nota: {row['rating']}")
            
            print(f"\nTotal de filmes com nota > 9.0: {len(df_filmes_filtrados)}")
            
        except Exception as e:
            print(f" Erro ao realizar análise dos filmes: {e}")
    else:
        print("\n DataFrame de filmes está vazio. Pulando análise de filmes.")
    
    # Exportar para CSV
    print("\n" + "-" * 60)
    print("Exportando dados para arquivos CSV...")
    print("-" * 60)
    
    # Exportar movies.csv
    if not df_movies.empty:
        try:
            df_movies.to_csv('movies.csv', index=False, encoding='utf-8')
            print(" Arquivo 'movies.csv' exportado com sucesso!")
        except Exception as e:
            print(f" Erro ao exportar 'movies.csv': {e}")
    else:
        print(" DataFrame de filmes vazio. Não foi possível exportar 'movies.csv'.")
    
    # Exportar series.csv
    if not df_series.empty:
        try:
            df_series.to_csv('series.csv', index=False, encoding='utf-8')
            print(" Arquivo 'series.csv' exportado com sucesso!")
        except Exception as e:
            print(f" Erro ao exportar 'series.csv': {e}")
    else:
        print(" DataFrame de séries vazio. Não foi possível exportar 'series.csv'.")
    
    # Exportar para JSON
    print("\n" + "-" * 60)
    print("Exportando dados para arquivos JSON...")
    print("-" * 60)
    
    # Exportar movies.json
    if not df_movies.empty:
        try:
            # Converter DataFrame para JSON 
            df_movies.to_json('movies.json', orient='records', indent=2, force_ascii=False)
            print(" Arquivo 'movies.json' exportado com sucesso!")
        except Exception as e:
            print(f" Erro ao exportar 'movies.json': {e}")
    else:
        print(" DataFrame de filmes vazio. Não foi possível exportar 'movies.json'.")
    
    # Exportar series.json
    if not df_series.empty:
        try:
            # Converter DataFrame para JSON 
            df_series.to_json('series.json', orient='records', indent=2, force_ascii=False)
            print(" Arquivo 'series.json' exportado com sucesso!")
        except Exception as e:
            print(f" Erro ao exportar 'series.json': {e}")
    else:
        print(" DataFrame de séries vazio. Não foi possível exportar 'series.json'.")
    
    # Verificar se os arquivos foram criados
    print("\n" + "-" * 60)
    print("Verificando arquivos criados:")
    print("-" * 60)
    arquivos_esperados = ['movies.csv', 'series.csv', 'movies.json', 'series.json']
    for arquivo in arquivos_esperados:
        if os.path.exists(arquivo):
            tamanho = os.path.getsize(arquivo)
            print(f" {arquivo} ({tamanho} bytes)")
        else:
            print(f" {arquivo} não encontrado")

