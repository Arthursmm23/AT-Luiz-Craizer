"""
Módulo responsável pelo scraping da página do IMDb Top 250.
"""

import requests
from bs4 import BeautifulSoup
from typing import List, Optional
import re
from models import Movie


class IMDbScraper:
    """
    Classe para realizar scraping do IMDb Top 250.
    
    Attributes:
        url: URL da página do IMDb Top 250
        headers: Cabeçalhos HTTP para a requisição
    """
    
    def __init__(self, url: str):
        """
        Inicializa o scraper com a URL fornecida.
        
        Args:
            url: URL da página do IMDb Top 250
        """
        self.url = url
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
    
    def baixar_html(self) -> Optional[str]:
        """
        Baixa o HTML da página do IMDb Top 250.
        
        Returns:
            HTML da página como string, ou None em caso de erro
        """
        try:
            print(f"Acessando: {self.url}")
            response = requests.get(self.url, headers=self.headers, timeout=10)
            response.raise_for_status()
            return response.text
        except requests.exceptions.RequestException as e:
            print(f"Erro ao baixar HTML: {e}")
            return None
    
    def extrair_titulos(self, html: str, n_filmes: int = 250) -> List[str]:
        """
        Extrai os títulos dos filmes do HTML.
        
        Tenta diferentes seletores para garantir compatibilidade com mudanças
        na estrutura HTML do IMDb.
        
        Args:
            html: HTML da página do IMDb
            n_filmes: Número de filmes a extrair (padrão: 250)
        
        Returns:
            Lista com os títulos dos filmes
        """
        if not html:
            return []
        
        try:
            soup = BeautifulSoup(html, 'html.parser')
            titulos = []
            
            # Estratégia 1: Procurar por td com classe 'titleColumn' (formato clássico)
            lista_filmes = soup.find_all('td', class_='titleColumn')
            
            # Estratégia 2: Se não encontrar, tentar por li dentro de ul com classe 'ipc-metadata-list'
            if not lista_filmes:
                lista_filmes = soup.find_all('li', class_='ipc-metadata-list-summary-item')
            
            # Estratégia 3: Tentar encontrar por h3 dentro de elementos específicos
            if not lista_filmes:
                lista_filmes = soup.find_all('h3', class_='ipc-title__text')
            
            for filme in lista_filmes[:n_filmes]:
                titulo = None
                
                # Tentar extrair título de diferentes formas
                if filme.name == 'td':
                    # Formato clássico: título dentro de <a>
                    link_titulo = filme.find('a')
                    if link_titulo:
                        titulo = link_titulo.get_text(strip=True)
                elif filme.name == 'li':
                    # Formato novo: título pode estar em h3 ou a
                    h3 = filme.find('h3')
                    if h3:
                        link = h3.find('a')
                        if link:
                            titulo = link.get_text(strip=True)
                        else:
                            titulo = h3.get_text(strip=True)
                elif filme.name == 'h3':
                    # Formato direto: h3 com o título
                    titulo = filme.get_text(strip=True)
                    # Remover número do ranking se presente 
                    if titulo and titulo[0].isdigit():
                        partes = titulo.split('.', 1)
                        if len(partes) > 1:
                            titulo = partes[1].strip()
                
                if titulo:
                    titulos.append(titulo)
            
            return titulos
        except Exception as e:
            print(f"Erro ao extrair títulos: {e}")
            return []
    
    def obter_filmes(self, n_filmes: int = 250) -> List[str]:
        """
        Método principal que baixa o HTML e extrai os títulos.
        
        Args:
            n_filmes: Número de filmes a obter (padrão: 250)
        
        Returns:
            Lista com os títulos dos filmes
        """
        html = self.baixar_html()
        if html:
            print(f"HTML baixado com sucesso! Tamanho: {len(html)} caracteres")
            titulos = self.extrair_titulos(html, n_filmes)
            print(f"Total de títulos extraídos: {len(titulos)}")
            return titulos
        return []
    
    def extrair_filmes_completos(self, html: str, n_filmes: int = 250) -> List[Movie]:
        """
        Extrai informações completas dos filmes (título, ano, nota) do HTML.
        
        Args:
            html: HTML da página do IMDb
            n_filmes: Número de filmes a extrair (padrão: 250)
        
        Returns:
            Lista de objetos Movie com todas as informações
        """
        if not html:
            return []
        
        try:
            soup = BeautifulSoup(html, 'html.parser')
            filmes = []
            
            # Estratégia 1: Formato clássico do IMDb (tabela)
            linhas_tabela = soup.find_all('tr')
            
            if linhas_tabela:
                for linha in linhas_tabela[1:n_filmes+1]:  
                    # Procurar coluna de título
                    coluna_titulo = linha.find('td', class_='titleColumn')
                    if not coluna_titulo:
                        continue
                    
                    # Extrair título
                    link = coluna_titulo.find('a')
                    titulo = link.get_text(strip=True) if link else None
                    
                    # Extrair ano 
                    span_ano = coluna_titulo.find('span', class_='secondaryInfo')
                    ano = None
                    if span_ano:
                        texto_ano = span_ano.get_text(strip=True)
                        # Extrair ano entre parêntese
                        match_ano = re.search(r'\((\d{4})\)', texto_ano)
                        if match_ano:
                            try:
                                ano = int(match_ano.group(1))
                            except ValueError:
                                pass
                    
                    # Extrair posição 
                    posicao = None
                    texto_posicao = coluna_titulo.get_text(strip=True)
                    match_posicao = re.match(r'^(\d+)\.', texto_posicao)
                    if match_posicao:
                        try:
                            posicao = int(match_posicao.group(1))
                        except ValueError:
                            pass
                    
                    # Extrair rating 
                    coluna_rating = linha.find('td', class_='ratingColumn')
                    rating = None
                    if coluna_rating:
                        strong_rating = coluna_rating.find('strong')
                        if strong_rating:
                            texto_rating = strong_rating.get_text(strip=True)
                            try:
                                rating = float(texto_rating)
                            except ValueError:
                                pass
                    
                    if titulo and ano and rating:
                        filmes.append(Movie(
                            title=titulo,
                            year=ano,
                            rating=rating
                        ))
            
           
            if not filmes:
                itens_lista = soup.find_all('li', class_='ipc-metadata-list-summary-item')
                
                for idx, item in enumerate(itens_lista[:n_filmes], 1):
                    titulo = None
                    ano = None
                    rating = None
                    
                    # Extrair título 
                    h3 = item.find('h3', class_='ipc-title__text')
                    if h3:
                        texto_completo = h3.get_text(strip=True)
                        
                        match_titulo = re.match(r'^\d+\.\s*(.+)', texto_completo)
                        if match_titulo:
                            titulo = match_titulo.group(1)
                        else:
                            titulo = texto_completo
                    
                    # Extrair ano
                    spans_metadata = item.find_all('span', class_='cli-title-metadata-item')
                    for span in spans_metadata:
                        texto = span.get_text(strip=True)
                        # Verificar se é um ano
                        if re.match(r'^\d{4}$', texto):
                            try:
                                ano = int(texto)
                            except ValueError:
                                pass
                    
                    # Extrair rating
                    span_rating = item.find('span', class_='ipc-rating-star')
                    if span_rating:
                        texto_rating = span_rating.get_text(strip=True)
                        
                        match_rating = re.search(r'(\d+\.\d+)', texto_rating)
                        if match_rating:
                            try:
                                rating = float(match_rating.group(1))
                            except ValueError:
                                pass
                    
                    if titulo and ano and rating:
                        filmes.append(Movie(
                            title=titulo,
                            year=ano,
                            rating=rating
                        ))
            
            return filmes
        except Exception as e:
            print(f"Erro ao extrair filmes completos: {e}")
            return []
    
    def obter_filmes_completos(self, n_filmes: int = 250) -> List[Movie]:
        """
        Método principal que baixa o HTML e extrai informações completas dos filmes.
        
        Args:
            n_filmes: Número de filmes a obter (padrão: 250)
        
        Returns:
            Lista de objetos Movie com título, ano e rating
        """
        html = self.baixar_html()
        if html:
            print(f"HTML baixado com sucesso! Tamanho: {len(html)} caracteres")
            filmes = self.extrair_filmes_completos(html, n_filmes)
            print(f"Total de filmes extraídos: {len(filmes)}")
            return filmes
        return []

