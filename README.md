::: {align="center"}
# ZPL Boticário

### Gerador de etiquetas em ZPL para operações do Boticário

Aplicação desktop desenvolvida em Python para preencher dados, gerar,
visualizar e imprimir etiquetas em impressoras Zebra.

**TI --- Leclair Cosméticos**
:::

------------------------------------------------------------------------

## Visão geral

O **ZPL Boticário** é uma aplicação desktop criada para padronizar e
facilitar a geração de etiquetas no formato ZPL. A ferramenta reúne o
preenchimento dos dados do material, a geração do layout, a visualização
prévia e o envio direto para a impressora selecionada no Windows.

### Principais recursos

-   Preenchimento dos dados do material e da etiqueta.
-   Geração dinâmica de comandos ZPL.
-   Visualização prévia do layout por meio do Labelary.
-   Seleção da impressora instalada no Windows.
-   Impressão direta em formato RAW.
-   Definição da quantidade de etiquetas.
-   Validações de dados e datas antes da geração.

## Índice

-   [Tecnologias](#tecnologias)
-   [Dados da etiqueta](#dados-da-etiqueta)
-   [Validações](#validações)
-   [Geração e visualização ZPL](#geração-e-visualização-zpl)
-   [Impressão](#impressão)
-   [Fluxo de utilização](#fluxo-de-utilização)
-   [Instalação](#instalação)
-   [Estrutura do projeto](#estrutura-do-projeto)
-   [Impressoras](#impressoras)
-   [Solução de problemas](#solução-de-problemas)
-   [Histórico de atualizações](#histórico-de-atualizações)
-   [Responsável](#responsável)

## Tecnologias

  -----------------------------------------------------------------------
  Tecnologia                          Utilização
  ----------------------------------- -----------------------------------
  Python                              Linguagem principal

  CustomTkinter                       Interface gráfica

  Tkinter                             Componentes e mensagens da
                                      interface

  tkcalendar                          Seleção de datas

  datetime                            Tratamento e validação de datas

  Labelary                            Visualização do ZPL

  pywin32 (`win32print`)              Comunicação com a fila de impressão
                                      do Windows

  ZPL                                 Linguagem de descrição da etiqueta
  -----------------------------------------------------------------------

## Dados da etiqueta

A aplicação disponibiliza campos para compor as informações impressas:

  Campo                       Finalidade
  --------------------------- -------------------------------------
  Código Material (5 ou 8d)   Identificação do material
  Descrição L1                Primeira linha da descrição
  Descrição L2                Segunda linha da descrição
  Unidade                     Unidade de medida
  Quantidade                  Quantidade do produto
  Fabricação                  Data de fabricação
  Validade                    Data de validade
  Ordem                       Número da ordem
  Lote                        Identificação do lote
  EAN                         Código de barras EAN
  DUN                         Código de barras DUN
  Código ONU                  Identificação ONU, quando aplicável
  Qtd Impressão               Quantidade de etiquetas solicitada

## Validações

### Código do material

A regra definida para padronização do código é utilizar oito dígitos,
completando com zeros à esquerda quando necessário.

  Código informado   Resultado esperado
  ------------------ --------------------
  `1234`             `00001234`
  `12345`            `00012345`
  `123456`           `00123456`
  `1234567`          `01234567`
  `12345678`         `12345678`

Regras:

-   Aceitar somente números.
-   Não aceitar códigos com mais de oito dígitos.
-   Completar códigos menores que oito dígitos com zeros à esquerda.

Exemplo de normalização em Python:

``` python
codigo = codigo.zfill(8)
```

> **Atenção:** confirme que a validação e a normalização estão aplicadas
> na versão do código distribuída antes de considerar esta regra ativa
> em produção.

### Datas de fabricação e validade

A regra de consistência definida para as datas é:

-   A data de fabricação não pode ser igual à data de validade.
-   A fabricação não pode ser posterior à validade.
-   A fabricação anterior à validade é permitida.

Trecho de referência:

``` python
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
```

A validação deve ocorrer antes da montagem e do envio do ZPL.

## Geração e visualização ZPL

O código ZPL é montado dinamicamente a partir dos valores preenchidos na
interface.

Comandos ZPL utilizados no layout:

  Comando   Descrição
  --------- ---------------------------------------
  `^XA`     Inicia uma etiqueta
  `^PW`     Define a largura da impressão
  `^LL`     Define o comprimento da etiqueta
  `^LH`     Define a origem do layout
  `^FO`     Posiciona um elemento
  `^FD`     Define o conteúdo de um campo
  `^FS`     Finaliza um campo
  `^BC`     Configura código de barras Code 128
  `^BY`     Define parâmetros do código de barras
  `^PQ`     Define a quantidade de etiquetas
  `^XZ`     Finaliza a etiqueta

A visualização prévia utiliza o serviço
[Labelary](https://labelary.com/) para converter o ZPL em uma
representação visual. Essa etapa ajuda a conferir o conteúdo e o
posicionamento antes da impressão física.

## Impressão

A impressão é realizada pelo Windows, utilizando a biblioteca `pywin32`
e o módulo `win32print`.

O fluxo de envio RAW utiliza as funções:

``` python
win32print.OpenPrinter()
win32print.StartDocPrinter()
win32print.StartPagePrinter()
win32print.WritePrinter()
win32print.EndPagePrinter()
win32print.EndDocPrinter()
```

O envio em RAW permite que os comandos ZPL sejam encaminhados à
impressora sem serem convertidos em uma imagem pelo aplicativo.

### Controle da quantidade

A aplicação possui o campo **Qtd Impressão**. A quantidade deve ser
controlada por uma única estratégia:

-   Enviar um único trabalho com `^PQ` configurado para a quantidade
    desejada; **ou**
-   Repetir os trabalhos, enviando cada um com `^PQ1`.

Não combine as duas estratégias simultaneamente, pois isso pode
multiplicar a quantidade impressa.

### Seleção da impressora

A impressora deve estar instalada e disponível no Windows. A aplicação
armazena a seleção em `self.impressora_selecionada` e mantém o botão de
impressão desabilitado até que uma impressora seja selecionada.

## Fluxo de utilização

1.  Abra o aplicativo **ZPL Boticário**.
2.  Preencha os campos do material.
3.  Informe as datas de fabricação e validade.
4.  Preencha lote, ordem e códigos de barras.
5.  Informe a quantidade de etiquetas.
6.  Gere o ZPL.
7.  Confira a visualização prévia.
8.  Selecione a impressora Zebra.
9.  Execute a impressão e confira a primeira etiqueta.

## Instalação

### Pré-requisitos

-   Windows com acesso à impressora.
-   Python instalado, caso a execução seja feita pelo código-fonte.
-   Driver da impressora Zebra instalado e configurado.
-   Acesso à internet para utilizar a visualização via Labelary, quando
    aplicável.

### Instalar dependências

No terminal, execute:

``` bash
python -m pip install customtkinter tkcalendar pywin32 requests
```

> Instale somente as dependências efetivamente importadas pelo arquivo
> da versão utilizada. A biblioteca `requests`, por exemplo, é
> necessária se a integração com o Labelary usar requisições HTTP.

### Executar pelo código-fonte

``` bash
python app_boticario.py
```

### Gerar executável

Para empacotar a aplicação:

``` bash
python -m pip install pyinstaller
pyinstaller --onefile --windowed app_boticario.py
```

O executável será gerado na pasta `dist/`.

> Caso a aplicação utilize imagens, arquivos de configuração ou outros
> recursos externos, inclua esses arquivos no empacotamento e valide a
> execução em uma máquina sem o ambiente de desenvolvimento.

## Estrutura do projeto

Estrutura sugerida para organização do repositório:

``` text
ZPL-Boticario/
├── app_boticario.py
├── README.md
├── requirements.txt
├── assets/
│   └── imagens/
└── dist/
    └── Gerador ZPL_Boticario.exe
```

A estrutura acima é uma sugestão de organização. Ajuste os diretórios
conforme os arquivos existentes no repositório.

## Impressoras

Modelos considerados no ambiente do projeto:

-   Zebra ZT411
-   Zebra ZT410
-   Zebra ZT230

A compatibilidade depende do suporte à linguagem ZPL, da configuração da
impressora, do driver instalado e do tamanho/mídia configurados. Valide
o resultado em uma etiqueta física antes de liberar alterações de
layout.

## Solução de problemas

  -----------------------------------------------------------------------
  Problema                            Verificação recomendada
  ----------------------------------- -----------------------------------
  Impressora não aparece              Verifique conexão, instalação e
                                      fila de impressão do Windows

  Botão de impressão desabilitado     Selecione uma impressora na
                                      aplicação

  Etiqueta sai cortada                Confira largura, comprimento e
                                      configuração da mídia

  Código de barras não é lido         Confira os dados, o tipo de código
                                      e a configuração do leitor

  Visualização não carrega            Verifique a conexão com a internet
                                      e o acesso ao Labelary

  Quantidade impressa incorreta       Confira se a quantidade está sendo
                                      controlada apenas pelo `^PQ` ou
                                      pelo loop de envio
  -----------------------------------------------------------------------

## Histórico de atualizações

  -----------------------------------------------------------------------
  Área                                Atualização ou regra tratada
  ----------------------------------- -----------------------------------
  Interface                           Formulário para preenchimento dos
                                      dados da etiqueta

  Campos                              Dados de material, descrição,
                                      unidade, quantidade, datas, ordem,
                                      lote e códigos

  Geração ZPL                         Montagem dinâmica dos comandos de
                                      impressão

  Visualização                        Integração com o Labelary para
                                      conferência do layout

  Impressão                           Envio RAW por meio do `win32print`

  Seleção de impressora               Armazenamento da impressora
                                      selecionada e controle do botão de
                                      impressão

  Quantidade                          Controle da quantidade solicitada

  Código do material                  Regra de preenchimento com zeros à
                                      esquerda até oito dígitos definida

  Datas                               Regra para impedir fabricação igual
                                      ou posterior à validade definida
  -----------------------------------------------------------------------

> O histórico acima reúne as funcionalidades e regras tratadas durante o
> desenvolvimento. Antes de publicar uma versão, confira o código-fonte
> para confirmar quais alterações estão efetivamente implementadas.

## Responsável

**Desenvolvimento e manutenção:** TI --- Leclair Cosméticos\
**Projeto:** ZPL Boticário\
**Linguagem:** Python\
**Formato de impressão:** ZPL\
**Plataforma:** Windows

------------------------------------------------------------------------

::: {align="center"}
**Leclair Cosméticos · Tecnologia da Informação**
:::
