import tkinter as tk
import tkinter.messagebox
import pyperclip
from datetime import datetime
from tkinter.simpledialog import askinteger
from tkinter import ttk

ano_atual = datetime.now().year

# Cores personalizadas
cor_fundo_janela = "#36393F"  # Cinza
cor_texto = "#FFFFFF"  # Branco
cor_botao = "#57F287"  # Verde
cor_fundo_texto = "#808080"  # Cinza Claro

# Configurar a janela principal
root = tk.Tk()
largura_janela = 530
altura_janela = 530
root.geometry(f"{largura_janela}x{altura_janela}")
root.configure(bg=cor_fundo_janela)
root.title("Gerador de Código ZPL")

# Configuração do estilo da janela com barra de título preta e título em cinza
style = ttk.Style()
style.theme_use("clam")  # Use o tema "clam" para uma janela mais tradicional
style.configure("TFrame", background=cor_fundo_janela)  # Tema para quadros
style.configure("TLabel", background=cor_fundo_janela, foreground=cor_texto)  # Tema para rótulo de texto
style.configure("TButton", background=cor_botao, foreground=cor_fundo_janela)  # Tema do botão
style.configure("TEntry", background=cor_fundo_texto, foreground="white")  # Tema para caixa de entrada do texto

# Defina uma fonte padrão para a interface gráfica
fonte_padrao = ("Helvetica", 15)

# Dados do formulário
dados_formulario = {
    'Codigo': '',
    'Descricao Linha 1': '',
    'Descricao Linha 2': '',
    'Unidade': '',
    'Quantidade': '',
    'Fabricacao (DD.MM.AAAA)': '',
    'Validade (DD.MM.AAAA)': '',
    'Ordem': '',
    'Lote': '',
    'EAN': '',
    'DUN14': '',
}

# Definir a quantidade de etiquetas a serem impressas aqui
quantidade_etiquetas = '1'


# Atualiza os dados conforme descrito no front
def atualizar_dados_formulario():
    dados_formulario['Codigo'] = codigo_entry.get()
    dados_formulario['Descricao Linha 1'] = descricao1_entry.get()
    dados_formulario['Descricao Linha 2'] = descricao2_entry.get()
    dados_formulario['Unidade'] = unidade_entry.get()
    dados_formulario['Quantidade'] = quantidade_entry.get()
    dados_formulario['Fabricacao (DD.MM.AAAA)'] = fabricacao_entry.get()
    dados_formulario['Validade (DD.MM.AAAA)'] = validade_entry.get()
    dados_formulario['Ordem'] = ordem_entry.get()
    dados_formulario['Lote'] = lote_entry.get()
    dados_formulario['EAN'] = ean_entry.get()
    dados_formulario['DUN14'] = dun14_entry.get()


# Gera o código que irá imprimir a etiqueta e sua quantidade
def gerar_codigo_zpl(numero_sequencial):
    atualizar_dados_formulario()
    # Inverte a data da validade de ddmmaaa para aammdd para QR code sair com o código correto
    validade_aammdd = dados_formulario['Validade (DD.MM.AAAA)'][8:] + dados_formulario['Validade (DD.MM.AAAA)'][3:5] + \
                      dados_formulario['Validade (DD.MM.AAAA)'][0:2]

    codigo_zpl = f"^XA\n^PW840\n^LL0639^LT12,0^FS^FT280,570^A0B,40,39^FH\\^FD{""}^FO360,275^GB0,250,3^FS\n^FO15,258^GB722,0,3^FS"
    codigo_zpl += f"\n^FT280,570^A0B,40,39^FH\\^FD{""}^FS"
    codigo_zpl += f"\n^FT280,495^A0B,68,45^FH\\^FD{dados_formulario['Codigo']}^FS"
    codigo_zpl += f"\n^FT320,504^A0B,20,19^FH\\^FD{dados_formulario['Descricao Linha 1']}^FS"
    codigo_zpl += f"\n^FT340,504^A0B,20,19^FH\\^FD{dados_formulario['Descricao Linha 2']}^FS"
    codigo_zpl += f"\n^FT410,500^A0B,23,24^FH\\^FDLote^FS"
    codigo_zpl += f"\n^FT445,510^A0B,25,26^FH\\^FD{dados_formulario['Lote']}^FS"
    codigo_zpl += f"\n^FT410,370^A0B,23,24^FH\\^FDOrdem^FS"
    codigo_zpl += f"\n^FT445,380^A0B,25,26^FH\\^FD{dados_formulario['Ordem']}^FS"
    codigo_zpl += f"\n^FT490,500^A0B,23,24^FH\\^FDFabricacao^FS"
    codigo_zpl += f"\n^FT520,510^A0B,25,24^FH\\^FD{dados_formulario['Fabricacao (DD.MM.AAAA)']}^FS"
    codigo_zpl += f"\n^FT490,370^A0B,23,24^FH\\^FDValidade^FS"
    codigo_zpl += f"\n^FT520,380^A0B,25,24^FH\\^FD{dados_formulario['Validade (DD.MM.AAAA)']}^FS"
    codigo_zpl += f"\n^FT568,370^A0B,23,24^FH\\^FDUnidade^FS"
    codigo_zpl += f"\n^FT618,370^A0B,51,50^FH\\^FD{dados_formulario['Unidade']}^FS"
    codigo_zpl += f"\n^FT569,500^A0B,23,24^FH\\^FDQuantidade^FS"
    codigo_zpl += f"\n^FT618,500^A0B,51,50^FH\\^FD{dados_formulario['Quantidade']}^FS"
    codigo_zpl += f"\n^BY2,3,150^FT150,250^BCN<(>,,<)>Y,Y^FD{dados_formulario['Codigo']} {dados_formulario['Lote']} {ano_atual}^FS"
    codigo_zpl += f"\n^BY3,2,44^FT488,5^BCI,,N,N^FD{dados_formulario['Quantidade']}^FS"
    codigo_zpl += f"\n^FT506,40^A0N,28,28^FH\\^FD{dados_formulario['Quantidade']}^FS"
    codigo_zpl += f"\n^FT35,430^A0B,22,23^FH\\^FDEAN^FS"
    codigo_zpl += f"\n^FWB^FO42,307^AD^BY2^BE,75,Y,N^FD{dados_formulario['EAN']}^FS"

    if 'DUN14' in dados_formulario and dados_formulario['DUN14']:
        codigo_zpl += f"\n^BY2,3,40^FT200,540^BY2,3^B2B,25,N^FD{dados_formulario['DUN14']}^FS"
        codigo_zpl += f"\n^FT167,450^A0B,20,21^FD{dados_formulario['DUN14']}^FS"
        codigo_zpl += f"\n^FT167,505^A0B,15,15^FH\\^FDDUN^FS"

    codigo_zpl += f"\n^FT750,380^BXB,5,200,0,0,1,_,1"
    codigo_zpl += f"\nFH\\^FD_101{dados_formulario['EAN']}10{dados_formulario['Lote']}_117{validade_aammdd}30{dados_formulario['Quantidade']}_1240{dados_formulario['Codigo']}^FS"
    codigo_zpl += f"\n^XZ"

    return codigo_zpl


# Função para limitar a entrada a 17 caracteres
def limitar_entrada_17_chars(var):
    if len(var.get()) > 17:
        var.set(var.get()[:17])
        if var is descricao1_var:
            descricao2_entry.focus()


# Função para validar a entrada de datas
def validar_entrada_data(e):
    input_text = e.widget.get()

    if e.char.isdigit() and len(input_text) < 10:
        if len(input_text) == 2 or len(input_text) == 5:
            e.widget.insert(tk.END, ".")
    elif e.char not in ['\x08', '\x07']:
        e.widget.tk_focusNext().focus()
        return 'break'


# Função para permitir a navegação entre campos com a tecla "Tab"
def focus_next_widget(event):
    event.widget.tk_focusNext().focus()
    return "break"


# Função para fazer com que a tecla "Enter" se comporte como "Tab"
def enter_as_tab(event):
    if event.keysym == "Return":
        event.widget.tk_focusNext().focus()
        return "break"


# Função para fazer com que a tecla "Tab" se comporte como "Enter" nos campos de data
def tab_as_enter_for_date_fields(event):
    if event.keysym == "Tab":
        if event.widget in (fabricacao_entry, validade_entry):
            event.widget.tk_focusNext().focus()
        else:
            root.event_generate("<Tab>")


# Função para fazer com que a tecla "Enter" se comporte como "Tab" nos campos de data
def enter_as_tab_for_date_fields(event):
    if event.keysym == "Return":
        if event.widget in (fabricacao_entry, validade_entry):
            event.widget.tk_focusNext().focus()
        else:
            root.event_generate("<Tab>")


# Atualizar os valores e copia o código ZPL
def copiar_e_atualizar_codigo_zpl():
    global quantidade_etiquetas
    quantidade = askinteger("Quantidade de Etiquetas", "Digite a quantidade de etiquetas a serem impressas:",
                             initialvalue=quantidade_etiquetas)
    if quantidade is not None and quantidade > 0:
        quantidade_etiquetas = str(quantidade)
        codigo_final = ""
        for i in range(1, quantidade + 1):  # <-- Aqui definimos o i corretamente
            codigo_final += gerar_codigo_zpl(i)  # <-- Aqui usamos o i
        pyperclip.copy(codigo_final)
        tkinter.messagebox.showinfo("Código Copiado", f"{quantidade} etiquetas copiadas com numeração sequencial.")


# Variáveis de controle para as entradas de descrição
descricao1_var = tk.StringVar()
descricao2_var = tk.StringVar()

# Criação de campos de entrada para os valores em dados_formulario
codigo_label = tk.Label(root, text="Codigo:", bg=cor_fundo_janela, fg=cor_texto, font=fonte_padrao)
codigo_label.grid(row=0, column=0, padx=10, pady=5, sticky="w")
codigo_entry = tk.Entry(root, bg=cor_fundo_texto, fg="white", font=fonte_padrao)
codigo_entry.grid(row=0, column=1, padx=10, pady=5, sticky="w")

descricao1_label = tk.Label(root, text="Descricao Linha 1:", bg=cor_fundo_janela, fg=cor_texto, font=fonte_padrao)
descricao1_label.grid(row=1, column=0, padx=10, pady=5, sticky="w")
descricao1_entry = tk.Entry(root, textvariable=descricao1_var, bg=cor_fundo_texto, fg="white", font=fonte_padrao)
descricao1_entry.grid(row=1, column=1, padx=10, pady=5, sticky="w")
descricao1_var.trace_add("write", lambda *args: limitar_entrada_17_chars(descricao1_var))

descricao2_label = tk.Label(root, text="Descricao Linha 2:", bg=cor_fundo_janela, fg=cor_texto, font=fonte_padrao)
descricao2_label.grid(row=2, column=0, padx=10, pady=5, sticky="w")
descricao2_entry = tk.Entry(root, textvariable=descricao2_var, bg=cor_fundo_texto, fg="white", font=fonte_padrao)
descricao2_entry.grid(row=2, column=1, padx=10, pady=5, sticky="w")
descricao2_var.trace_add("write", lambda *args: limitar_entrada_17_chars(descricao2_var))

unidade_label = tk.Label(root, text="Unidade:", bg=cor_fundo_janela, fg=cor_texto, font=fonte_padrao)
unidade_label.grid(row=3, column=0, padx=10, pady=5, sticky="w")
unidade_entry = tk.Entry(root, bg=cor_fundo_texto, fg="white", font=fonte_padrao)
unidade_entry.grid(row=3, column=1, padx=10, pady=5, sticky="w")

quantidade_label = tk.Label(root, text="Quantidade:", bg=cor_fundo_janela, fg=cor_texto, font=fonte_padrao)
quantidade_label.grid(row=4, column=0, padx=10, pady=5, sticky="w")
quantidade_entry = tk.Entry(root, bg=cor_fundo_texto, fg="white", font=fonte_padrao)
quantidade_entry.grid(row=4, column=1, padx=10, pady=5, sticky="w")

fabricacao_label = tk.Label(root, text="Fabricacao (DD.MM.AAAA):", bg=cor_fundo_janela, fg=cor_texto, font=fonte_padrao)
fabricacao_label.grid(row=5, column=0, padx=10, pady=5, sticky="w")
fabricacao_entry = tk.Entry(root, bg=cor_fundo_texto, fg="white", font=fonte_padrao)
fabricacao_entry.grid(row=5, column=1, padx=10, pady=5, sticky="w")
fabricacao_entry.bind("<Key>", validar_entrada_data, focus_next_widget)

validade_label = tk.Label(root, text="Validade (DD.MM.AAAA):", bg=cor_fundo_janela, fg=cor_texto, font=fonte_padrao)
validade_label.grid(row=6, column=0, padx=10, pady=5, sticky="w")
validade_entry = tk.Entry(root, bg=cor_fundo_texto, fg="white", font=fonte_padrao)
validade_entry.grid(row=6, column=1, padx=10, pady=5, sticky="w")
validade_entry.bind("<Key>", validar_entrada_data, focus_next_widget)

ordem_label = tk.Label(root, text="Ordem:", bg=cor_fundo_janela, fg=cor_texto, font=fonte_padrao)
ordem_label.grid(row=7, column=0, padx=10, pady=5, sticky="w")
ordem_entry = tk.Entry(root, bg=cor_fundo_texto, fg="white", font=fonte_padrao)
ordem_entry.grid(row=7, column=1, padx=10, pady=5, sticky="w")

lote_label = tk.Label(root, text="Lote:", bg=cor_fundo_janela, fg=cor_texto, font=fonte_padrao)
lote_label.grid(row=8, column=0, padx=10, pady=5, sticky="w")
lote_entry = tk.Entry(root, bg=cor_fundo_texto, fg="white", font=fonte_padrao)
lote_entry.grid(row=8, column=1, padx=10, pady=5, sticky="w")

ean_label = tk.Label(root, text="EAN:", bg=cor_fundo_janela, fg=cor_texto, font=fonte_padrao)
ean_label.grid(row=9, column=0, padx=10, pady=5, sticky="w")
ean_entry = tk.Entry(root, bg=cor_fundo_texto, fg="white", font=fonte_padrao)
ean_entry.grid(row=9, column=1, padx=10, pady=5, sticky="w")

dun14_label = tk.Label(root, text="DUN14 (Ou deixe vazio):", bg=cor_fundo_janela, fg=cor_texto, font=fonte_padrao)
dun14_label.grid(row=10, column=0, padx=10, pady=5, sticky="w")
dun14_entry = tk.Entry(root, bg=cor_fundo_texto, fg="white", font=fonte_padrao)
dun14_entry.grid(row=10, column=1, padx=10, pady=5, sticky="w")

# Adicione um espaço em branco para empurrar o botão para baixo
espaco_em_branco = tk.Label(root, text="", bg=cor_fundo_janela)
espaco_em_branco.grid(row=13, column=0, columnspan=2)

# Botão para copiar
imprimir_button = tk.Button(root, text="Copiar Código ZPL", command=copiar_e_atualizar_codigo_zpl, bg=cor_botao,
                            fg=cor_fundo_janela, font=("Helvetica", 14))
imprimir_button.grid(row=11, column=0, columnspan=2, pady=30, )

# Configurar a tecla "Tab" para navegação entre os campos
root.bind_class("Entry", "<Tab>", focus_next_widget)

# Configurar a tecla "Enter" para se comportar como "Tab"
root.bind_class("Entry", "<Return>", enter_as_tab)

# Configurar a tecla "Enter" para se comportar como "Tab" nos campos de data
fabricacao_entry.bind("<Return>", enter_as_tab_for_date_fields)
validade_entry.bind("<Return>", enter_as_tab_for_date_fields)

# Configurar a tecla "Tab" para se comportar como "Enter" nos campos de data
fabricacao_entry.bind("<Tab>", tab_as_enter_for_date_fields)
validade_entry.bind("<Tab>", tab_as_enter_for_date_fields)

# Inicializar a interface gráfica
root.mainloop()
