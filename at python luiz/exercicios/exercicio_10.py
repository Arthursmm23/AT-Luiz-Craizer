"""
Exercício 10: Resumo de filmes por categoria
Cria um resumo mostrando a quantidade de filmes por categoria e ano.
"""

import pandas as pd


def executar_exercicio_10(df_movies: pd.DataFrame):
    """
    Executa o Exercício 10: resumo de filmes por categoria.
    
    Args:
        df_movies: DataFrame com dados de filmes (deve ter colunas 'categoria' e 'year')
    """
    print("\n" + "=" * 60)
    print("EXERCÍCIO 10: Resumo de filmes por categoria")
    print("=" * 60)
    
    if not df_movies.empty and 'categoria' in df_movies.columns and 'year' in df_movies.columns:
        try:
            # Criar tabela de resumo usando crosstab
            print("\nCriando resumo de filmes por categoria e ano...")
            resumo = pd.crosstab(df_movies['categoria'], df_movies['year'], margins=True, margins_name="Total")
            
            print("\n" + "-" * 80)
            print("Resumo: Quantidade de filmes por categoria e ano de lançamento")
            print("-" * 80)
            print(resumo.to_string())
            
            # Também criar uma versão mais legível agrupando por década 
            print("\n" + "-" * 80)
            print("Resumo alternativo: Quantidade de filmes por categoria e década")
            print("-" * 80)
            
            # Criar coluna de década
            df_movies['decada'] = (df_movies['year'] // 10) * 10
            resumo_decada = pd.crosstab(df_movies['categoria'], df_movies['decada'], margins=True, margins_name="Total")
            print(resumo_decada.to_string())
            
            # Estatísticas adicionais
            print("\n" + "-" * 80)
            print("Estatísticas adicionais:")
            print("-" * 80)
            print(f"Total de filmes: {len(df_movies)}")
            print(f"Anos cobertos: {df_movies['year'].min()} - {df_movies['year'].max()}")
            print(f"Anos únicos: {df_movies['year'].nunique()}")
            print(f"Categorias únicas: {df_movies['categoria'].nunique()}")
            
        except Exception as e:
            print(f" Erro ao criar resumo: {e}")
            import traceback
            traceback.print_exc()
    else:
        print("\n DataFrame de filmes está vazio ou não possui as colunas necessárias ('categoria' e 'year').")
        print("Certifique-se de que o Exercício 9 foi executado com sucesso.")

