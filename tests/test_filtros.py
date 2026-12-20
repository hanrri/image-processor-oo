import pytest
from PIL import Image, ImageChops, ImageDraw

from processador_imagens import FILTROS, Filtro, Imagem


@pytest.fixture
def imagem(tmp_path):
    img = Image.new("RGB", (64, 48), (200, 180, 40))
    ImageDraw.Draw(img).rectangle((16, 12, 48, 36), fill=(30, 60, 200))
    caminho = tmp_path / "foto.png"
    img.save(caminho)
    return Imagem(str(caminho))


@pytest.mark.parametrize("filtro", FILTROS, ids=lambda f: f.nome)
def test_filtro_preserva_tamanho_e_modo(filtro, imagem):
    saida = filtro.aplicar(imagem)
    assert saida.size == (64, 48)
    assert saida.mode == "RGB"


def test_filtro_nao_altera_original(imagem):
    antes = imagem.get_pil_image()
    for filtro in FILTROS:
        filtro.aplicar(imagem)
    assert ImageChops.difference(antes, imagem.get_pil_image()).getbbox() is None


def test_negativo_duas_vezes_volta_ao_original(imagem, tmp_path):
    negativo = next(f for f in FILTROS if f.nome == "Negativo")
    caminho = tmp_path / "neg.png"
    negativo.aplicar(imagem).save(caminho)
    volta = negativo.aplicar(Imagem(str(caminho)))
    assert ImageChops.difference(volta, imagem.get_pil_image()).getbbox() is None


def test_preto_e_branco_so_tem_dois_tons(imagem):
    pb = next(f for f in FILTROS if f.nome == "Preto e Branco").aplicar(imagem)
    assert {c for _, c in pb.getcolors()} <= {(0, 0, 0), (255, 255, 255)}


def test_cartoon_desenha_contorno_preto(imagem):
    cartoon = next(f for f in FILTROS if f.nome == "Cartoon").aplicar(imagem)
    assert (0, 0, 0) in {c for _, c in cartoon.getcolors(64 * 48)}


def test_filtro_e_abstrato():
    with pytest.raises(TypeError):
        Filtro()


def test_salvar_usa_nome_do_filtro(imagem, tmp_path):
    caminho = imagem.salvar(imagem.get_pil_image(), "negativo", pasta=tmp_path)
    assert caminho.endswith("foto_negativo.jpg")


def test_arquivo_invalido(tmp_path):
    ruim = tmp_path / "nao_e_imagem.png"
    ruim.write_text("texto")
    with pytest.raises(ValueError):
        Imagem(str(ruim))
