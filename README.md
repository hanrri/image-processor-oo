# Processador de imagens orientado a objetos

[![tests](https://github.com/hanrri/image-processor-oo/actions/workflows/tests.yml/badge.svg)](https://github.com/hanrri/image-processor-oo/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)
[![MIT](https://img.shields.io/badge/licen%C3%A7a-MIT-green)](LICENSE)

Aplicativo desktop em Python (Tkinter + Pillow) que carrega uma imagem do disco ou de uma URL, aplica filtros e salva o resultado. O foco do trabalho é a organização em classes: cada filtro é um objeto com a mesma interface, e a interface gráfica não conhece nenhum filtro específico.

Trabalho final de **Laboratório de Programação** (Ciência da Computação, UFPI).

![Os seis filtros aplicados à mesma foto](docs/filtros.jpg)

## Filtros

| Filtro | Implementação (Pillow) |
| :--- | :--- |
| Escala de cinza | `ImageOps.grayscale` |
| Preto e branco | Limiarização em 128 |
| Negativo | `ImageOps.invert` |
| Desfoque | `GaussianBlur(radius=5)` |
| Contorno | `ImageFilter.CONTOUR` |
| Cartoon | Posterização em 2 bits e suavização, com contornos pretos detectados por `FIND_EDGES` |

O resultado é salvo como `<nome>_<filtro>.jpg` na pasta atual. A interface também lista as imagens geradas e limpa a tela.

## Arquitetura

```mermaid
classDiagram
    class Filtro {
        <<abstract>>
        +nome
        +aplicar(imagem) Image
    }
    Filtro <|-- FiltroEscalaCinza
    Filtro <|-- FiltroPretoBranco
    Filtro <|-- FiltroNegativo
    Filtro <|-- FiltroDesfoque
    Filtro <|-- FiltroContorno
    Filtro <|-- FiltroCartoon
    class Imagem {
        +get_pil_image() Image
        +salvar(imagem, nome_filtro) str
    }
    class Download {
        +buscar(url) Imagem
    }
    Download ..> Imagem : cria
    Principal ..> Filtro : usa a lista FILTROS
    Principal ..> Imagem
```

- **`Filtro`** (`filtros.py`) é uma classe abstrata. Cada filtro implementa `aplicar()` e devolve uma imagem nova, sem alterar a original. Para criar um filtro, basta uma subclasse e uma entrada na lista `FILTROS`: os botões da interface são gerados a partir dela.
- **`Imagem`** (`imagem.py`) encapsula a imagem do Pillow, converte tudo para RGB e cuida de salvar.
- **`Download`** busca a imagem por URL com `requests` e confere se a resposta é mesmo uma imagem.
- **`Principal`** (`interface.py`) monta a janela Tkinter e liga as peças.

## Como rodar

```bash
git clone https://github.com/hanrri/image-processor-oo.git
cd image-processor-oo
pip install -r requirements.txt
python -m processador_imagens
```

O Tkinter vem com a maioria das instalações do Python. No Linux, pode ser preciso instalar o pacote do sistema (`python3-tk` no Debian/Ubuntu, `tk` no Arch).

## Testes

```bash
pip install pytest
pytest
```

Os testes conferem que todo filtro preserva o tamanho e o modo da imagem e não altera a original, que o negativo aplicado duas vezes volta à imagem inicial, que o preto e branco só tem dois tons, que o cartoon desenha contornos pretos e que arquivos inválidos são recusados. O GitHub Actions roda os testes a cada push.

## Estrutura

```text
.
├── processador_imagens/
│   ├── filtros.py      classe abstrata Filtro e os seis filtros
│   ├── imagem.py       Imagem e Download
│   ├── interface.py    janela Tkinter
│   └── __main__.py     ponto de entrada
├── tests/
└── docs/filtros.jpg
```

## Licença

[MIT](LICENSE)
