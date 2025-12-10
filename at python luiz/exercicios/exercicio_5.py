"""
Exercício 5: Lista de objetos a partir do scraping
Cria uma lista catalog com filmes do scraping e séries criadas manualmente.
"""

from models import Movie, Series


def executar_exercicio_5(filmes: list) -> list:
    """
    Executa o Exercício 5: criação da lista catalog.
    
    Args:
        filmes: Lista de objetos Movie do scraping
    
    Returns:
        Lista catalog com filmes e séries
    """
    print("\n" + "=" * 60)
    print("EXERCÍCIO 5: Lista de objetos a partir do scraping")
    print("=" * 60)
    
    # Criar lista catalog
    catalog = []
    
    # Adicionar filmes do scraping (Exercício 2) à lista catalog
    if filmes:
        print(f"\nAdicionando {len(filmes)} filmes do scraping à lista catalog...")
        catalog.extend(filmes)
    else:
        print("\nAviso: Não foi possível obter filmes do scraping.")
        print("Criando alguns filmes de exemplo para demonstração...")
        # Criar alguns filmes de exemplo caso o scraping não funcione
        catalog.append(Movie("The Shawshank Redemption", 1994, 9.2))
        catalog.append(Movie("The Godfather", 1972, 9.1))
        catalog.append(Movie("The Dark Knight", 2008, 9.0))
    
    # Criar manualmente pelo menos 2 objetos Series com valores fictícios
    print("\nCriando objetos Series manualmente...")
    serie_manual1 = Series("Stranger Things", 2016, 4, 42)
    serie_manual2 = Series("The Crown", 2016, 6, 60)
    
    # Adicionar séries à lista catalog
    catalog.append(serie_manual1)
    catalog.append(serie_manual2)
    
    print(f"\nTotal de itens no catalog: {len(catalog)}")
    print(f"  - Filmes: {len([item for item in catalog if isinstance(item, Movie)])}")
    print(f"  - Séries: {len([item for item in catalog if isinstance(item, Series)])}")
    
    # Percorrer a lista catalog e exibir todos os itens
    print("\n" + "-" * 60)
    print("Exibindo todos os itens do catalog:")
    print("-" * 60)
    for item in catalog:
        print(item)
    
    return catalog

