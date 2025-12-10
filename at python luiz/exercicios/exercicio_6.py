"""
Exercício 6: Banco de dados imdb.db com SQLAlchemy
Cria banco de dados e insere filmes e séries do catalog.
"""

from database_sqlalchemy import DatabaseManagerSQLAlchemy


def executar_exercicio_6(catalog: list) -> tuple:
    """
    Executa o Exercício 6: criação do banco de dados e inserção de dados.
    
    Args:
        catalog: Lista de objetos Movie e Series
    
    Returns:
        Tupla com (db_manager, estatisticas)
    """
    print("\n" + "=" * 60)
    print("EXERCÍCIO 6: Banco de dados imdb.db com SQLAlchemy")
    print("=" * 60)
    
    # Criar gerenciador de banco de dados SQLAlchemy
    db_manager = DatabaseManagerSQLAlchemy("imdb.db")
    
    # Inserir filmes e séries do catalog no banco de dados
    estatisticas = db_manager.inserir_catalog(catalog)
    
    # Exibir estatísticas de inserção
    print("\n" + "-" * 60)
    print("Estatísticas de inserção:")
    print("-" * 60)
    print(f"Filmes inseridos: {estatisticas['filmes_inseridos']}")
    print(f"Filmes duplicados (pulados): {estatisticas['filmes_duplicados']}")
    print(f"Séries inseridas: {estatisticas['series_inseridas']}")
    print(f"Séries duplicadas (puladas): {estatisticas['series_duplicadas']}")
    print(f"\nTotal inserido: {estatisticas['total_inserido']}")
    print(f"Total duplicado: {estatisticas['total_duplicado']}")
    
    # Consultar e exibir alguns registros do banco
    print("\n" + "-" * 60)
    print("Consultando registros do banco de dados:")
    print("-" * 60)
    
    filmes_db = db_manager.consultar_filmes()
    series_db = db_manager.consultar_series()
    
    print(f"\nTotal de filmes no banco: {len(filmes_db)}")
    print("Primeiros 5 filmes:")
    for filme in filmes_db[:5]:
        print(f"  ID: {filme.id} | {filme.title} ({filme.year}) - Nota: {filme.rating}")
    
    print(f"\nTotal de séries no banco: {len(series_db)}")
    print("Todas as séries:")
    for serie in series_db:
        print(f"  ID: {serie.id} | {serie.title} ({serie.year}) - Temporadas: {serie.seasons}, Episódios: {serie.episodes}")
    
    return db_manager, estatisticas

