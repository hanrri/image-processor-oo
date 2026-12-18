# Image Processor OO

Trabalho final de **Laboratório de Programação** (Ciência da Computação, UFPI): aplicativo desktop de filtros de imagem em Python, organizado com orientação a objetos.

## Funcionalidades

- Carrega uma imagem do disco ou de uma URL
- Aplica filtros e mostra a pré-visualização
- Salva o resultado como `<nome>_<filtro>.jpg` na pasta atual
- Lista os arquivos gerados e limpa a tela

| Filtro | Implementação (Pillow) |
| :--- | :--- |
| Escala de cinza | `ImageOps.grayscale` |
| Preto e branco | Limiarização em 128 |
| Negativo | `ImageOps.invert` |
| Desfoque | `GaussianBlur(radius=5)` |
| Contorno | `ImageFilter.CONTOUR` |
| Cartoon | Posterização + suavização, com contornos pretos detectados por `FIND_EDGES` |

## Arquitetura

- `Imagem`: carrega, converte para RGB e salva a imagem
- `Download`: busca a imagem por URL (`requests`)
- `Filtro*`: uma classe por filtro, todas com o mesmo método `aplicar(imagem)`
- `Principal`: interface Tkinter que liga tudo

## Como rodar

```bash
pip install -r requirements.txt
python TrabalhoFinalLab.py
```

O Tkinter vem com a maioria das instalações do Python. No Linux, pode ser preciso instalar o pacote `tk` do sistema.

## Licença

[MIT](LICENSE)
