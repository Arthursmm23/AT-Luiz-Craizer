"""
Exercício 4: Classes Movie e Series
Demonstra o uso das classes Movie e Series que herdam de TV.
"""

from models import Movie, Series


def executar_exercicio_4():
    """
    Executa o Exercício 4: demonstração das classes Movie e Series.
    """
    print("\n" + "=" * 60)
    print("EXERCÍCIO 4: Classes Movie e Series")
    print("=" * 60)
    
    # Exemplos de uso da classe Movie (herda de TV)
    filme1 = Movie("The Shawshank Redemption", 1994, 9.2)
    filme2 = Movie("The Godfather", 1972, 9.1)
    filme3 = Movie("The Dark Knight", 2008, 9.0)
    
    print("\nExemplos de filmes usando a classe Movie (herda de TV):\n")
    print(filme1)
    print(filme2)
    print(filme3)
    
    # Exemplos de uso da classe Series (herda de TV)
    serie1 = Series("Breaking Bad", 2008, 5, 62)
    serie2 = Series("Game of Thrones", 2011, 8, 73)
    serie3 = Series("The Office", 2005, 9, 201)
    
    print("\nExemplos de séries usando a classe Series (herda de TV):\n")
    print(serie1)
    print(serie2)
    print(serie3)

