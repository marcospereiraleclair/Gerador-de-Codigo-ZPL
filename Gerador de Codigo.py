# Gerador ZPL Boticário (Atualizado Projeto Expansão 2026 - Versão 800x600 Ajustada 27/11/2026)
# 23/11/2026 - Selecao de Impressora
# 24/06/2026 - Ajustado para imprimir a qtd de impressao junto com o codigo ZPL
# 13/09/2026 - Ajuste tela
# 27/11/2026 - Validação datas
import tkinter as tk
from tkinter import ttk
import customtkinter as ctk
from tkinter import filedialog, messagebox
from datetime import datetime, timedelta
from PIL import Image, ImageTk
from io import BytesIO
from tkcalendar import DateEntry
import requests
import win32print
import os
import sys

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")


class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.impressora_selecionada = None

        self.title("Gerador ZPL BOTICÁRIO")
        if getattr(sys, "frozen", False):
            base_path = sys._MEIPASS
        else:
            base_path = os.path.dirname(os.path.abspath(__file__))

        icone = os.path.join(base_path, "2396.ico")

        if os.path.exists(icone):
            try:
                self.iconbitmap(icone)
            except tk.TclError:
                pass

        # Tamanho da janela fixo para 800x600
        largura = 800
        altura = 600

        # Obtém a resolução da tela
        largura_tela = self.winfo_screenwidth()
        altura_tela = self.winfo_screenheight()

        # Calcula a posição para centralizar
        x = max((largura_tela - largura) // 2, 0)
        y = max((altura_tela - altura) // 2, 0)

        # Define tamanho e posição
        self.geometry(f"{largura}x{altura}+{x}+{y}")

        self.resizable(False, False)

        self.criar_tela()

        # Rodapé na linha 17, com padding pequeno
        self.rodape = ctk.CTkLabel(
            self,
            text="Software Gerado Equipe TI Leclair © 2026",
            font=("Segoe UI", 9, "italic"),
            text_color="black"
        )

        self.rodape.grid(
            row=17,
            column=0,
            columnspan=5,
            pady=(2, 0),
            sticky="n"
        )

    def criar_tela(self):

        # Configuração das colunas
        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=0)
        self.grid_columnconfigure(2, weight=1)
        self.grid_columnconfigure(3, weight=1)
        self.grid_columnconfigure(4, weight=1)

        self.campos = {}

        labels = [
            "Código Material (5 ou 8d)",
            "Descrição L1",
            "Descrição L2",
            "Unidade (ex: PC)",
            "Quantidade",
            "Fabricação",
            "Validade",
            "Ordem",
            "Lote",
            "EAN",
            "DUN",
            "Código ONU (ex: UN 1266)",
            "Qtd Impressão"
        ]

        # Ajuste fino para caber em 600px de altura
        # Reduzindo pady de 5 para 2 e fontes
        for i, label in enumerate(labels):

            ctk.CTkLabel(
                self,
                text=label,
                font=("Segoe UI", 10, "bold") # Fonte menor
            ).grid(
                row=i,
                column=0,
                padx=(10, 5),
                pady=1, # Pady reduzido
                sticky="w"
            )

            if label in ["Fabricação", "Validade"]:

                entry = DateEntry(
                    self,
                    width=14, # Largura reduzida
                    date_pattern='dd/MM/yyyy',
                    locale='pt_BR',
                    font=("Segoe UI", 10)
                )

            else:

                largura_entry = 160 # Largura reduzida de 180 para 160

                if label == "Qtd Impressão":
                    largura_entry = 60

                entry = ctk.CTkEntry(
                    self,
                    width=largura_entry,
                    font=("Segoe UI", 10)
                )

            entry.grid(
                row=i,
                column=1,
                padx=(2, 10),
                pady=1, # Pady reduzido
                sticky="w"
            )

            self.campos[label] = entry
            if label == "Código Material (5 ou 8d)":
                entry.bind("<FocusOut>", self.formatar_codigo_material)
                entry.bind("<Return>", self.formatar_codigo_material)

        self.campos["Qtd Impressão"].insert(0, "1")
        self.campos["Código ONU (ex: UN 1266)"].insert(0, "UN 1266")
        self.campos["Unidade (ex: PC)"].insert(0, "PC")

        # ======================================================
        # BOTÕES
        # ======================================================

        btn_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        btn_frame.grid(
            row=13,
            column=0,
            columnspan=2,
            pady=(5, 2), # Reduzido
            padx=10,
            sticky="w"
        )

        ctk.CTkButton(
            btn_frame,
            text="Gerar Etiqueta",
            command=self.gerar_zpl,
            width=110,
            height=25, # Altura reduzida
            font=("Segoe UI", 10)
        ).pack(side="left", padx=2)

        ctk.CTkButton(
            btn_frame,
            text="Copiar ZPL",
            command=self.copiar_zpl,
            width=110,
            height=25,
            font=("Segoe UI", 10)
        ).pack(side="left", padx=2)

        self.btn_imprimir = ctk.CTkButton(
            btn_frame,
            text="Imprimir",
            command=self.imprimir_zpl,
            state="disabled",
            width=110,
            height=25,
            font=("Segoe UI", 10)
        )

        self.btn_imprimir.pack(side="left", padx=2)

        # ======================================================
        # IMPRESSORA
        # ======================================================

        print_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        print_frame.grid(
            row=14,
            column=0,
            columnspan=2,
            pady=2,
            padx=10,
            sticky="w"
        )

        ctk.CTkButton(
            print_frame,
            text="Selecionar Impressora",
            command=self.selecionar_impressora,
            width=140,
            height=25,
            fg_color="#2c3e50",
            font=("Segoe UI", 10)
        ).pack(side="left", padx=2)

        self.lbl_impressora = ctk.CTkLabel(
            print_frame,
            text="Impressora: Nenhuma",
            font=("Segoe UI", 9, "italic")
        )

        self.lbl_impressora.pack(side="left", padx=10)

        # ======================================================
        # TEXTBOX ZPL (Embaixo, mas com altura bem reduzida)
        # ======================================================

        self.zpl_text = ctk.CTkTextbox(
            self,
            width=380,
            height=100, # Altura bem reduzida para caber
            font=("Consolas", 8)
        )

        self.zpl_text.grid(
            row=15,
            column=0,
            columnspan=2,
            padx=10,
            pady=(2, 5),
            sticky="w"
        )

        # ======================================================
        # PREVIEW (Ao lado, ocupando as linhas de cima)
        # ======================================================

        self.preview_frame = ctk.CTkFrame(
            self,
            width=380,
            height=480,
            fg_color="#ecf0f1",
            border_width=2,
            border_color="#bdc3c7"
        )

        self.preview_frame.grid(
            row=0,
            column=2,
            columnspan=3,
            rowspan=16,
            padx=(5, 10),
            pady=5,
            sticky="nsew"
        )

        self.preview_frame.grid_propagate(False)

        self.preview_label = ctk.CTkLabel(
            self.preview_frame,
            text="Preview da Etiqueta",
            font=("Segoe UI", 11)
        )

        self.preview_label.pack(
            fill="both",
            expand=True,
            padx=5,
            pady=5
        )

    def formatar_codigo_material(self, event=None):

        campo = self.campos["Código Material (5 ou 8d)"]

        codigo = campo.get().strip()

        codigo = codigo.replace(" ", "")

        if not codigo.isdigit():
            messagebox.showwarning(
                "Código inválido",
                "Informe apenas números."
            )
            campo.focus()
            return

        if len(codigo) > 8:
            messagebox.showwarning(
                "Código inválido",
                "O código deve possuir no máximo 8 dígitos."
            )
            campo.focus()
            return

        if len(codigo) == 4:
            codigo = "0" + codigo

        campo.delete(0, "end")
        campo.insert(0, codigo)

    def gerar_preview(self, zpl):

        try:
            url = "http://api.labelary.com/v1/printers/8dpmm/labels/4.13x3.15/0/"

            headers = {
                "Accept": "image/png"
            }

            resposta = requests.post(
                url,
                data=zpl.encode("utf-8"),
                headers=headers,
                timeout=30
            )

            if resposta.status_code == 200:

                imagem = Image.open(
                    BytesIO(resposta.content)
                )

                foto = ctk.CTkImage(
                    light_image=imagem,
                    dark_image=imagem,
                    size=(340, 260) # Ajustado para o frame
                )

                self.preview_label.configure(
                    image=foto,
                    text=""
                )

            else:
                messagebox.showerror("Erro", "Falha ao gerar preview")

        except Exception as erro:
            messagebox.showerror("Erro", str(erro))

    def gerar_zpl(self):

        try:
            self.formatar_codigo_material()
            codigo = self.campos["Código Material (5 ou 8d)"].get().strip()
            desc1 = self.campos["Descrição L1"].get()
            desc2 = self.campos["Descrição L2"].get()
            unidade = self.campos["Unidade (ex: PC)"].get()
            quantidade = self.campos["Quantidade"].get()
            ordem = self.campos["Ordem"].get()
            lote = self.campos["Lote"].get()
            ean = self.campos["EAN"].get()
            dun = self.campos["DUN"].get()
            onu = self.campos["Código ONU (ex: UN 1266)"].get()

            fabricacao = datetime.strptime(str(self.campos["Fabricação"].get()), "%d/%m/%Y")
            validade = datetime.strptime(str(self.campos["Validade"].get()), "%d/%m/%Y")

            # ==========================================
            # VALIDAÇÃO DAS DATAS
            # ==========================================

            if fabricacao.date() == validade.date():
                messagebox.showwarning(
                    "Data inválida",
                    "A data de fabricação não pode ser igual à data de validade."
                )
                return

            if fabricacao.date() > validade.date():
                messagebox.showwarning(
                    "Data inválida",
                    "A data de fabricação não pode ser posterior à data de validade."
                )
                return

            qtd_imp = int(self.campos["Qtd Impressão"].get())

            fabricacao_texto = fabricacao.strftime("%d.%m.%Y")
            validade_texto = validade.strftime("%d.%m.%Y")
            validade_aammdd = validade.strftime("%y%m%d")

            sku_formatado = codigo.zfill(8)
            barcode_lateral = f"{sku_formatado} {lote}"

            zpl_total = f"""^XA
^PQ{qtd_imp},0,1,N
^PW840
^LL0639^LT12,0^FS^FT280,570^A0B,40,39^FH^FD^FO360,275^GB0,250,3^FS
^FO15,258^GB722,0,3^FS
^FT280,570^A0B,40,39^FH^FD^FS
^FT300,495^A0B,68,45^FH^FD{codigo}^FS
^FT320,504^A0B,20,19^FH^FD{desc1.upper()}^FS
^FT340,504^A0B,20,19^FH^FD{desc2.upper()}^FS
^FT410,500^A0B,23,24^FH^FDLote^FS
^FT445,510^A0B,25,26^FH^FD{lote}^FS
^FT410,370^A0B,23,24^FH^FDOrdem^FS
^FT445,380^A0B,25,26^FH^FD{ordem}^FS
^FT490,500^A0B,23,24^FH^FDFabricacao^FS
^FT520,510^A0B,25,24^FH^FD{fabricacao_texto}^FS
^FT490,370^A0B,23,24^FH^FDValidade^FS
^FT520,380^A0B,25,24^FH^FD{validade_texto}^FS
^FT568,370^A0B,23,24^FH^FDUnidade^FS
^FT618,370^A0B,51,50^FH^FD{unidade}^FS
^FT569,500^A0B,23,24^FH^FDQuantidade^FS
^FT618,500^A0B,51,50^FH^FD{quantidade}^FS
^BY2,3,150^FT150,250^BCN<(<),,<)>Y,Y^FD{codigo} {lote} {datetime.now().year}^FS
^BY3,2,44^FT488,5^BCI,,N,N^FD{quantidade}^FS
^FT506,40^A0N,28,28^FH^FD{quantidade}^FS
^FT35,430^A0B,22,23^FH^FDEAN^FS
^FWB^FO42,307^AD^BY2^BE,75,Y,N^FD{ean}^FS
^FT690,520^GB50,120,50^FS^FO20,20^FR
^FT718,500^A0B,24,24^FH^FD{onu}^FS
"""

            if dun:
                zpl_total += f"""
            ^BY2,3,40
            ^FT211,565^B2D,30,N^FD{dun}^FS
            ^FT170,445^A0D,20,22^FD{dun}^FS
            ^FT167,565^A0D,15,15^FDDUN^FS
            """

            zpl_total += f"""
^FT750,380^BXB,5,200,0,0,1,_,1
FH^FD_101{ean}10{lote}_117{validade_aammdd}30{quantidade}_1240{codigo}^FS
^XZ"""

            self.zpl_text.delete("1.0", "end")
            self.zpl_text.insert("1.0", zpl_total)
            self.zpl_gerado = zpl_total
            self.gerar_preview(zpl_total)

        except Exception as e:
            messagebox.showerror("Erro", f"Verifique os dados preenchidos: {str(e)}")

    def copiar_zpl(self):
        if not hasattr(self, "zpl_gerado"):
            messagebox.showwarning("Aviso", "Gere uma etiqueta primeiro.")
            return
        self.clipboard_clear()
        self.clipboard_append(self.zpl_gerado)
        messagebox.showinfo("Sucesso", "ZPL copiado para a área de transferência.")

    def imprimir_zpl(self):

        if not hasattr(self, "zpl_gerado"):
            messagebox.showwarning(
                "Aviso",
                "Gere uma etiqueta primeiro."
            )
            return

        try:

            if not self.impressora_selecionada:
                messagebox.showwarning(
                    "Aviso",
                    "Selecione uma impressora antes de imprimir."
                )
                return

            impressora = self.impressora_selecionada

            qtd = int(self.campos["Qtd Impressão"].get())

            zpl_envio = self.zpl_gerado.replace(
                f"^PQ{qtd},0,1,N",
                "^PQ1,0,1,N"
            )

            hPrinter = win32print.OpenPrinter(impressora)

            try:

                for _ in range(qtd):
                    hJob = win32print.StartDocPrinter(
                        hPrinter,
                        1,
                        ("Etiqueta Boticario 2026", None, "RAW")
                    )

                    win32print.StartPagePrinter(hPrinter)

                    win32print.WritePrinter(
                        hPrinter,
                        zpl_envio.encode("utf-8")
                    )

                    win32print.EndPagePrinter(hPrinter)
                    win32print.EndDocPrinter(hPrinter)

            finally:
                win32print.ClosePrinter(hPrinter)

            messagebox.showinfo(
                "Sucesso",
                f"Foram enviadas {qtd} etiquetas para:\n{impressora}"
            )

        except Exception as erro:
            messagebox.showerror(
                "Erro",
                str(erro)
            )

    def selecionar_impressora(self):
        impressoras = [printer[2] for printer in
                       win32print.EnumPrinters(win32print.PRINTER_ENUM_LOCAL | win32print.PRINTER_ENUM_CONNECTIONS)]
        if not impressoras:
            messagebox.showerror("Erro", "Nenhuma impressora encontrada.")
            return

        janela = ctk.CTkToplevel(self)
        janela.title("Selecionar Impressora")
        janela.geometry("400x300")
        janela.transient(self)
        janela.grab_set()
        janela.focus_force()
        janela.lift()
        combo = ctk.CTkComboBox(janela, values=impressoras, width=350)
        combo.pack(pady=20)
        combo.set(impressoras[0])

        def confirmar():
            self.impressora_selecionada = combo.get()
            self.lbl_impressora.configure(text=f"Impressora: {self.impressora_selecionada}")
            self.btn_imprimir.configure(state="normal")
            messagebox.showinfo("Sucesso", f"Impressora selecionada:\n{self.impressora_selecionada}")
            janela.destroy()

        ctk.CTkButton(janela, text="Confirmar", command=confirmar).pack(pady=10)


if __name__ == "__main__":
    app = App()
    app.mainloop()