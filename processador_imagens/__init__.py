"""Processador de imagens orientado a objetos (Tkinter + Pillow)."""

from .filtros import FILTROS, Filtro
from .imagem import Download, Imagem

__all__ = ["Download", "FILTROS", "Filtro", "Imagem"]
