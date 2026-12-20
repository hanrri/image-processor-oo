from abc import ABC, abstractmethod

from PIL import ImageChops, ImageEnhance, ImageFilter, ImageOps


class Filtro(ABC):
    """Interface comum: cada filtro recebe uma Imagem e devolve uma PIL.Image RGB."""

    nome = ""

    @abstractmethod
    def aplicar(self, imagem_obj):
        ...


class FiltroEscalaCinza(Filtro):
    nome = "Escala de Cinza"

    def aplicar(self, imagem_obj):
        return ImageOps.grayscale(imagem_obj.get_pil_image()).convert("RGB")


class FiltroPretoBranco(Filtro):
    nome = "Preto e Branco"

    def aplicar(self, imagem_obj):
        cinza = imagem_obj.get_pil_image().convert("L")
        return cinza.point(lambda x: 0 if x < 128 else 255, "1").convert("RGB")


class FiltroNegativo(Filtro):
    nome = "Negativo"

    def aplicar(self, imagem_obj):
        return ImageOps.invert(imagem_obj.get_pil_image())


class FiltroDesfoque(Filtro):
    nome = "Desfoque"

    def aplicar(self, imagem_obj):
        return imagem_obj.get_pil_image().filter(ImageFilter.GaussianBlur(radius=5))


class FiltroContorno(Filtro):
    nome = "Contorno"

    def aplicar(self, imagem_obj):
        return imagem_obj.get_pil_image().filter(ImageFilter.CONTOUR)


class FiltroCartoon(Filtro):
    nome = "Cartoon"

    def aplicar(self, imagem_obj):
        original = imagem_obj.get_pil_image()
        img_quantized = ImageOps.posterize(original, 2)
        edges = original.filter(ImageFilter.FIND_EDGES).convert("L")
        edges = ImageOps.invert(edges)
        edges = ImageEnhance.Contrast(edges).enhance(8.0).convert("1")
        # Contornos pretos (0) sobre a imagem posterizada e suavizada
        return ImageChops.multiply(img_quantized.filter(ImageFilter.SMOOTH), edges.convert("RGB"))


FILTROS = [
    FiltroEscalaCinza(),
    FiltroPretoBranco(),
    FiltroCartoon(),
    FiltroNegativo(),
    FiltroContorno(),
    FiltroDesfoque(),
]
