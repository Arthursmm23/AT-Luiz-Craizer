"""
Exercício 1: Scraping básico do IMDb Top 250
Acessa a página do IMDb Top 250 e extrai os títulos dos filmes.
"""

from scraper import IMDbScraper


def executar_exercicio_1(scraper: IMDbScraper, n_filmes: int = 250) -> list:
    """
    Executa o Exercício 1: extração básica de títulos.
    
    Args:
        scraper: Instância do IMDbScraper
        n_filmes: Número de filmes a extrair
    
    Returns:
        Lista de títulos extraídos
    """
    print("\n" + "=" * 60)
    print("EXERCÍCIO 1: Os 10 primeiros títulos do IMDb Top 250")
    print("=" * 60)
    
    titulos = scraper.obter_filmes(n_filmes)
    
    if titulos:
        for i, titulo in enumerate(titulos[:10], 1):
            print(f"{i}. {titulo}")
        print(f"\nTotal de títulos obtidos: {len(titulos)}")
    else:
        print("Não foi possível obter os títulos.")
    
    return titulos

