"""
Módulo de classes para representar diferentes tipos de conteúdo de mídia.
"""


class TV:
    """
    Classe base para representar qualquer mídia de TV/cinema.
    
    Attributes:
        title: Título da mídia
        year: Ano de lançamento
    """
    
    def __init__(self, title: str, year: int):
        """
        Inicializa uma instância de TV.
        
        Args:
            title: Título da mídia
            year: Ano de lançamento
        """
        self.title = title
        self.year = year
    
    def __str__(self) -> str:
        """
        Retorna representação em string da mídia.
        
        Returns:
            String no formato: "Título (Ano)"
        """
        return f"{self.title} ({self.year})"


class Movie(TV):
    """
    Classe para representar um filme, especialização de TV.
    
    Attributes:
        title: Título do filme (herdado de TV)
        year: Ano de lançamento (herdado de TV)
        rating: Nota do filme no IMDb
    """
    
    def __init__(self, title: str, year: int, rating: float):
        """
        Inicializa uma instância de Movie.
        
        Args:
            title: Título do filme
            year: Ano de lançamento
            rating: Nota do filme no IMDb
        """
        super().__init__(title, year)
        self.rating = rating
    
    def __str__(self) -> str:
        """
        Retorna representação em string do filme.
        
        Returns:
            String no formato: "Título (Ano) – Nota: X.X"
        """
        return f"{self.title} ({self.year}) – Nota: {self.rating}"


class Series(TV):
    """
    Classe para representar uma série de TV, especialização de TV.
    
    Attributes:
        title: Título da série (herdado de TV)
        year: Ano de lançamento (herdado de TV)
        seasons: Quantidade de temporadas
        episodes: Quantidade total de episódios
    """
    
    def __init__(self, title: str, year: int, seasons: int, episodes: int):
        """
        Inicializa uma instância de Series.
        
        Args:
            title: Título da série
            year: Ano de lançamento
            seasons: Quantidade de temporadas
            episodes: Quantidade total de episódios
        """
        super().__init__(title, year)
        self.seasons = seasons
        self.episodes = episodes
    
    def __str__(self) -> str:
        """
        Retorna representação em string da série.
        
        Returns:
            String no formato: "Título (Ano) – Temporadas: N, Episódios: M"
        """
        return f"{self.title} ({self.year}) – Temporadas: {self.seasons}, Episódios: {self.episodes}"

