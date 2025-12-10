"""
Exercício 9: Classificação textual das notas
Classifica as notas dos filmes em categorias textuais.
"""

import pandas as pd
from utils import classificar_nota


def executar_exercicio_9(df_movies: pd.DataFrame) -> pd.DataFrame:
    """
    Executa o Exercício 9: classificação textual das notas.
    
    Args:
        df_movies: DataFrame com dados de filmes
    
    Returns:
        DataFrame com a coluna 'categoria' adicionada
    """
    print("\n" + "=" * 60)
    print("EXERCÍCIO 9: Classificação textual das notas")
    print("=" * 60)
    
    if not df_movies.empty and 'rating' in df_movies.columns:
        try:
            # Criar nova coluna 'categoria' aplicando a função classificar_nota
            print("\nCriando coluna 'categoria' baseada na nota...")
            df_movies['categoria'] = df_movies['rating'].apply(classificar_nota)
            print(" Coluna 'categoria' criada com sucesso!")
            
            # Mostrar apenas as colunas title, rating e categoria dos 10 primeiros filmes
            print("\n" + "-" * 60)
            print("Os 10 primeiros filmes (title, rating, categoria):")
            print("-" * 60)
            colunas_selecionadas = df_movies[['title', 'rating', 'categoria']].head(10)
            print(colunas_selecionadas.to_string(index=False))
            
            # Estatísticas das categorias
            print("\n" + "-" * 60)
            print("Distribuição por categoria:")
            print("-" * 60)
            contagem_categorias = df_movies['categoria'].value_counts()
            for categoria, quantidade in contagem_categorias.items():
                print(f"{categoria}: {quantidade} filmes")
            
        except Exception as e:
            print(f" Erro ao classificar notas: {e}")
    else:
        print("\n DataFrame de filmes está vazio ou não possui coluna 'rating'.")
        print("Não foi possível realizar a classificação textual das notas.")
    
    return df_movies

