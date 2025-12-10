"""
Módulo de utilitários com funções auxiliares para o projeto.
"""

import json
from typing import Dict


def carregar_config(config_path: str = "config.json") -> Dict:
    """
    Carrega as configurações do arquivo config.json.
    
    Args:
        config_path: Caminho do arquivo de configuração
    
    Returns:
        Dicionário com as configurações
    """
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config = json.load(f)
        print(f"Configurações carregadas: {config}")
        return config
    except FileNotFoundError:
        print(f"Arquivo {config_path} não encontrado. Usando valores padrão.")
        return {
            "imdb_url": "https://www.imdb.com/chart/top/",
            "n_filmes": 250
        }
    except json.JSONDecodeError as e:
        print(f"Erro ao ler JSON: {e}. Usando valores padrão.")
        return {
            "imdb_url": "https://www.imdb.com/chart/top/",
            "n_filmes": 250
        }


def classificar_nota(nota: float) -> str:
    """
    Classifica uma nota numérica em uma categoria textual.
    
    Args:
        nota: Nota numérica (float)
    
    Returns:
        Categoria textual baseada na nota:
        - nota >= 9.0 → "Obra-prima"
        - 8.0 <= nota < 9.0 → "Excelente"
        - 7.0 <= nota < 8.0 → "Bom"
        - nota < 7.0 → "Mediano"
    """
    if nota >= 9.0:
        return "Obra-prima"
    elif nota >= 8.0:
        return "Excelente"
    elif nota >= 7.0:
        return "Bom"
    else:
        return "Mediano"

