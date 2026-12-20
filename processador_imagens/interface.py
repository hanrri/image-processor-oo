import os
import tkinter as tk
from tkinter import filedialog, messagebox

from PIL import ImageTk

from .filtros import FILTROS
from .imagem import Download, Imagem


class Principal:
    def __init__(self, root):
        self.root = root
        self.root.title("Processador de Imagens OO")
        self.root.geometry("900x750")

        self.imagem_atual_obj = None
        self.imagem_exibicao = None

        self._configurar_interface()

    def _configurar_interface(self):
        frame_topo = tk.Frame(self.root, pady=10, padx=10, bg="#e0e0e0")
        frame_topo.pack(fill=tk.X, side=tk.TOP)

        tk.Label(frame_topo, text="Caminho ou URL:", bg="#e0e0e0").pack(side=tk.LEFT)
        self.entrada_path = tk.Entry(frame_topo, width=50)
        self.entrada_path.pack(side=tk.LEFT, padx=10)

        tk.Button(frame_topo, text="Carregar", command=self.carregar_imagem, bg="#4CAF50", fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(frame_topo, text="...", command=self.buscar_arquivo_local).pack(side=tk.LEFT)

        frame_extra = tk.Frame(self.root, pady=15, bg="#f0f0f0")
        frame_extra.pack(side=tk.BOTTOM, fill=tk.X)

        tk.Button(frame_extra, text="LISTAR Arquivos", command=self.listar_arquivos).pack(side=tk.LEFT, padx=20)
        tk.Button(frame_extra, text="LIMPAR / INÍCIO", command=self.limpar_tela, bg="#FFC107", fg="black").pack(side=tk.LEFT, padx=20)
        tk.Button(frame_extra, text="SAIR", command=self.root.quit, bg="#FF5722", fg="white").pack(side=tk.RIGHT, padx=20)

        frame_botoes = tk.Frame(self.root, pady=10)
        frame_botoes.pack(side=tk.BOTTOM, fill=tk.X)

        tk.Label(frame_botoes, text="Filtros:", font=("Arial", 10, "bold")).pack(pady=(0,5))

        grid_filtros = tk.Frame(frame_botoes)
        grid_filtros.pack()

        for i, filtro in enumerate(FILTROS):
            tk.Button(grid_filtros, text=filtro.nome, width=15, pady=5,
                      command=lambda f=filtro: self.aplicar_filtro(f, f.nome)
                      ).grid(row=0, column=i, padx=5)

        self.lbl_info = tk.Label(self.root, text="Nenhuma imagem carregada", font=("Arial", 12))
        self.lbl_info.pack(side=tk.TOP, pady=5)

        self.canvas_area = tk.Label(self.root, bg="gray")
        self.canvas_area.pack(expand=True, fill=tk.BOTH, padx=20, pady=10)

    def buscar_arquivo_local(self):
        filename = filedialog.askopenfilename(filetypes=[("Imagens", "*.jpg;*.png;*.jpeg")])
        if filename:
            self.entrada_path.delete(0, tk.END)
            self.entrada_path.insert(0, filename)
            self.carregar_imagem()

    def carregar_imagem(self):
        entrada = self.entrada_path.get().strip()
        if not entrada:
            messagebox.showwarning("Aviso", "Por favor, insira uma URL ou caminho de arquivo.")
            return

        try:
            self.lbl_info.config(text="Carregando...")
            self.root.update_idletasks()

            if entrada.startswith("http://") or entrada.startswith("https://"):
                downloader = Download()
                self.imagem_atual_obj = downloader.buscar(entrada)
            else:
                entrada = entrada.replace('"', '').replace("'", "")
                self.imagem_atual_obj = Imagem(entrada, tipo="local")

            self._atualizar_preview(self.imagem_atual_obj.get_pil_image())
            self.lbl_info.config(text=f"Imagem carregada: {os.path.basename(entrada)}")

        except Exception as e:
            self.lbl_info.config(text="Erro ao carregar")
            messagebox.showerror("Erro", str(e))

    def aplicar_filtro(self, objeto_filtro, nome_filtro):
        if not self.imagem_atual_obj:
            messagebox.showwarning("Aviso", "Carregue uma imagem primeiro.")
            return

        try:
            self.lbl_info.config(text=f"Aplicando filtro: {nome_filtro}...")
            self.root.update_idletasks()

            imagem_filtrada_pil = objeto_filtro.aplicar(self.imagem_atual_obj)

            sufixo = nome_filtro.lower().replace(" ", "_")
            caminho_salvo = self.imagem_atual_obj.salvar(imagem_filtrada_pil, sufixo)

            self._atualizar_preview(imagem_filtrada_pil)
            self.lbl_info.config(text=f"Sucesso! Salvo em: {os.path.basename(caminho_salvo)}")
            messagebox.showinfo("Sucesso", f"Filtro aplicado e imagem salva:\n{os.path.basename(caminho_salvo)}")

        except Exception as e:
            messagebox.showerror("Erro no filtro", str(e))

    def _atualizar_preview(self, pil_image):
        max_w, max_h = 800, 450

        img_copy = pil_image.copy()
        img_copy.thumbnail((max_w, max_h))

        self.imagem_exibicao = ImageTk.PhotoImage(img_copy)
        self.canvas_area.config(image=self.imagem_exibicao)

    def listar_arquivos(self):
        diretorio_atual = os.getcwd()
        arquivos = [f for f in os.listdir(diretorio_atual) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]

        texto_lista = "\n".join(arquivos) if arquivos else "Nenhuma imagem encontrada."

        janela_lista = tk.Toplevel(self.root)
        janela_lista.title("Arquivos no Diretório Atual")

        tk.Label(janela_lista, text=f"Diretório: {diretorio_atual}", font=("Arial", 10, "bold")).pack(pady=5)

        text_area = tk.Text(janela_lista, width=60, height=20)
        text_area.pack(padx=10, pady=10)
        text_area.insert(tk.END, texto_lista)
        text_area.config(state=tk.DISABLED)

    def limpar_tela(self):
        self.imagem_atual_obj = None
        self.imagem_exibicao = None
        self.canvas_area.config(image="")
        self.entrada_path.delete(0, tk.END)
        self.lbl_info.config(text="Nenhuma imagem carregada")

def main():
    root = tk.Tk()
    Principal(root)
    root.mainloop()
