"""
Exercício 2: Título, ano e nota dos filmes
Extrai informações completas (título, ano, nota) dos filmes do IMDb Top 250.
"""

from scraper import IMDbScraper
from models import Movie


def executar_exercicio_2(scraper: IMDbScraper, n_filmes: int = 250) -> list:
    """
    Executa o Exercício 2: extração de informações completas.
    
    Args:
        scraper: Instância do IMDbScraper
        n_filmes: Número de filmes a extrair
    
    Returns:
        Lista de objetos Movie com título, ano e rating
    """
    print("\n" + "=" * 60)
    print("EXERCÍCIO 2: Título, ano e nota dos filmes")
    print("=" * 60)
    
    filmes = scraper.obter_filmes_completos(n_filmes)
    
    if filmes:
        print("\nOs 5 primeiros filmes:\n")
        for filme in filmes[:5]:
            print(filme)
        print(f"\nTotal de filmes obtidos: {len(filmes)}")
    else:
        print("Não foi possível obter as informações completas dos filmes.")
    
    return filmes

