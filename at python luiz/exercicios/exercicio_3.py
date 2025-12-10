"""
Exercício 3: Classe base TV
Demonstra o uso da classe base TV para representar mídias de TV/cinema.
"""

from models import TV


def executar_exercicio_3():
    """
    Executa o Exercício 3: demonstração da classe base TV.
    """
    print("\n" + "=" * 60)
    print("EXERCÍCIO 3: Classe base TV")
    print("=" * 60)
    
    # Exemplos de uso da classe TV
    exemplo1 = TV("Breaking Bad", 2008)
    exemplo2 = TV("Game of Thrones", 2011)
    exemplo3 = TV("The Office", 2005)
    
    print("\nExemplos de mídias de TV/cinema usando a classe base TV:\n")
    print(exemplo1)
    print(exemplo2)
    print(exemplo3)

