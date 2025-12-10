"""
Módulo responsável pelas operações de banco de dados usando SQLAlchemy.
"""

from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from typing import List
from models import Movie, Series

# Base para as classes de modelo
Base = declarative_base()


class MovieDB(Base):
    """
    Classe de modelo SQLAlchemy para a tabela movies.
    
    Attributes:
        id: Chave primária
        title: Título do filme
        year: Ano de lançamento
        rating: Nota do filme
    """
    __tablename__ = 'movies'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String, nullable=False)
    year = Column(Integer, nullable=False)
    rating = Column(Float, nullable=False)


class SeriesDB(Base):
    """
    Classe de modelo SQLAlchemy para a tabela series.
    
    Attributes:
        id: Chave primária
        title: Título da série
        year: Ano de lançamento
        seasons: Quantidade de temporadas
        episodes: Quantidade total de episódios
    """
    __tablename__ = 'series'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String, nullable=False)
    year = Column(Integer, nullable=False)
    seasons = Column(Integer, nullable=False)
    episodes = Column(Integer, nullable=False)


class DatabaseManagerSQLAlchemy:
    """
    Classe para gerenciar operações de banco de dados usando SQLAlchemy.
    
    Attributes:
        db_path: Caminho do arquivo de banco de dados SQLite
        engine: Engine do SQLAlchemy
        Session: Classe de sessão do SQLAlchemy
    """
    
    def __init__(self, db_path: str = "imdb.db"):
        """
        Inicializa o gerenciador de banco de dados.
        
        Args:
            db_path: Caminho do arquivo de banco de dados
        """
        self.db_path = db_path
        self.engine = create_engine(f'sqlite:///{db_path}', echo=False)
        self.Session = sessionmaker(bind=self.engine)
        self._criar_tabelas()
    
    def _criar_tabelas(self) -> None:
        """Cria as tabelas necessárias no banco de dados."""
        Base.metadata.create_all(self.engine)
        print(f"Banco de dados '{self.db_path}' criado/verificado com sucesso!")
    
    def inserir_filme(self, filme: Movie) -> bool:
        """
        Insere um filme no banco de dados.
        
        Args:
            filme: Objeto Movie a ser inserido
        
        Returns:
            True se inseriu com sucesso, False caso contrário
        """
        session = self.Session()
        try:
            # Verificar se o filme já existe (mesmo título e ano)
            filme_existente = session.query(MovieDB).filter_by(
                title=filme.title,
                year=filme.year
            ).first()
            
            if filme_existente:
                print(f"Filme '{filme.title}' ({filme.year}) já existe no banco de dados. Pulando inserção.")
                return False
            
            # Criar novo registro
            novo_filme = MovieDB(
                title=filme.title,
                year=filme.year,
                rating=filme.rating
            )
            
            session.add(novo_filme)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Erro ao inserir filme '{filme.title}': {e}")
            return False
        finally:
            session.close()
    
    def inserir_serie(self, serie: Series) -> bool:
        """
        Insere uma série no banco de dados.
        
        Args:
            serie: Objeto Series a ser inserido
        
        Returns:
            True se inseriu com sucesso, False caso contrário
        """
        session = self.Session()
        try:
            # Verificar se a série já existe (mesmo título e ano)
            serie_existente = session.query(SeriesDB).filter_by(
                title=serie.title,
                year=serie.year
            ).first()
            
            if serie_existente:
                print(f"Série '{serie.title}' ({serie.year}) já existe no banco de dados. Pulando inserção.")
                return False
            
            # Criar novo registro
            nova_serie = SeriesDB(
                title=serie.title,
                year=serie.year,
                seasons=serie.seasons,
                episodes=serie.episodes
            )
            
            session.add(nova_serie)
            session.commit()
            return True
        except Exception as e:
            session.rollback()
            print(f"Erro ao inserir série '{serie.title}': {e}")
            return False
        finally:
            session.close()
    
    def inserir_catalog(self, catalog: List) -> dict:
        """
        Insere todos os itens de um catálogo no banco de dados.
        
        Args:
            catalog: Lista contendo objetos Movie e Series
        
        Returns:
            Dicionário com estatísticas de inserção
        """
        filmes_inseridos = 0
        filmes_duplicados = 0
        series_inseridas = 0
        series_duplicadas = 0
        
        print("\nInserindo itens do catalog no banco de dados...")
        
        for item in catalog:
            if isinstance(item, Movie):
                if self.inserir_filme(item):
                    filmes_inseridos += 1
                else:
                    filmes_duplicados += 1
            elif isinstance(item, Series):
                if self.inserir_serie(item):
                    series_inseridas += 1
                else:
                    series_duplicadas += 1
        
        estatisticas = {
            'filmes_inseridos': filmes_inseridos,
            'filmes_duplicados': filmes_duplicados,
            'series_inseridas': series_inseridas,
            'series_duplicadas': series_duplicadas,
            'total_inserido': filmes_inseridos + series_inseridas,
            'total_duplicado': filmes_duplicados + series_duplicadas
        }
        
        return estatisticas
    
    def consultar_filmes(self) -> List[MovieDB]:
        """
        Consulta todos os filmes do banco de dados.
        
        Returns:
            Lista de objetos MovieDB
        """
        session = self.Session()
        try:
            filmes = session.query(MovieDB).all()
            return filmes
        except Exception as e:
            print(f"Erro ao consultar filmes: {e}")
            return []
        finally:
            session.close()
    
    def consultar_series(self) -> List[SeriesDB]:
        """
        Consulta todas as séries do banco de dados.
        
        Returns:
            Lista de objetos SeriesDB
        """
        session = self.Session()
        try:
            series = session.query(SeriesDB).all()
            return series
        except Exception as e:
            print(f"Erro ao consultar séries: {e}")
            return []
        finally:
            session.close()

