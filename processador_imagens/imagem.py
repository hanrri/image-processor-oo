import os
from io import BytesIO

import requests
from PIL import Image


class Imagem:
    """Imagem carregada do disco ou de bytes baixados, sempre em RGB."""

    def __init__(self, fonte, tipo="local"):
        self.caminho_original = "imagem_downloaded.jpg"
        self._pil_image = None

        try:
            if tipo == "local":
                self.caminho_original = fonte
                self._pil_image = Image.open(fonte)
            elif tipo == "bytes":
                self._pil_image = Image.open(BytesIO(fonte))
            else:
                raise ValueError(f"tipo desconhecido: {tipo}")

            if self._pil_image.mode != "RGB":
                self._pil_image = self._pil_image.convert("RGB")

        except Exception as e:
            raise ValueError(f"Erro ao processar imagem: {e}") from e

    def get_pil_image(self):
        return self._pil_image.copy()

    def get_nome_base(self):
        nome = os.path.basename(self.caminho_original)
        nome_sem_ext, _ = os.path.splitext(nome)
        return nome_sem_ext if nome_sem_ext else "imagem"

    def salvar(self, imagem_processada, nome_filtro, pasta=None):
        novo_nome = f"{self.get_nome_base()}_{nome_filtro}.jpg"
        caminho_salvar = os.path.join(pasta or os.getcwd(), novo_nome)

        try:
            imagem_processada.save(caminho_salvar)
            return caminho_salvar
        except Exception as e:
            raise IOError(f"Não foi possível salvar a imagem: {e}") from e


class Download:
    """Baixa uma imagem por URL e devolve um objeto Imagem."""

    def buscar(self, url):
        try:
            headers = {"User-Agent": "Mozilla/5.0"}
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()

            if "image" not in response.headers.get("content-type", ""):
                raise ValueError("A URL não contém uma imagem válida.")

            return Imagem(response.content, tipo="bytes")
        except Exception as e:
            raise Exception(f"Falha no download: {e}") from e
