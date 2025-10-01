# Gerador de Código ZPL

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/Tkinter-GUI-orange)
![License: MIT](https://img.shields.io/badge/License-MIT-green)
![Version](https://img.shields.io/badge/Version-1.0-brightgreen)

## Descrição
Este software é uma aplicação desktop desenvolvida em Python utilizando **Tkinter** para criar uma interface gráfica intuitiva. Ele permite gerar códigos **ZPL** para impressão de etiquetas com informações de produtos, incluindo lote, validade, quantidade, código EAN e DUN14.

O código ZPL gerado pode ser copiado diretamente para o clipboard e enviado para impressoras compatíveis Zebra.

---

## Funcionalidades
- 🖥️ Interface gráfica amigável com campos de preenchimento para:
  - 🏷️ Código do produto
  - 📝 Descrição (Linha 1 e Linha 2)
  - 📦 Unidade e quantidade
  - 📅 Data de fabricação e validade
  - 🔢 Ordem, lote, EAN e DUN14 (opcional)
- ⚡ Geração automática de código **ZPL** formatado para impressão.
- 🔢 Controle de quantidade de etiquetas com numeração sequencial.
- 📆 Validação de datas no formato `DD.MM.AAAA`.
- ✂️ Limite de caracteres para descrições (até 17 caracteres por linha).
- ⏩ Navegação rápida entre campos usando `Tab` e `Enter`.
- 📋 Copia o código gerado diretamente para a área de transferência.

---

## Pré-requisitos
- 🐍 Python 3.8 ou superior
- 📦 Bibliotecas Python:
  - 🖼️ `tkinter` (já incluída na maioria das distribuições Python)
  - 📋 `pyperclip`

Instalação das dependências:

```bash
pip install pyperclip
