# MinerU em português do Brasil

O MinerU converte PDFs, documentos digitalizados, imagens e arquivos de escritório em Markdown e JSON estruturado. Esta distribuição mantém o projeto original [opendatalab/MinerU](https://github.com/opendatalab/MinerU) e oferece a interface web (`mineru-webui`) em português do Brasil.

A licença, os avisos de direitos autorais e a atribuição do upstream permanecem os mesmos. Consulte [LICENSE.md](LICENSE.md).

## O que a interface faz

Na interface Gradio você pode:

- enviar PDF, imagem, Word, PowerPoint, Excel e outros formatos suportados;
- escolher o nível de análise (`flash`, `basic`, `standard` ou `advanced`);
- forçar OCR quando o PDF tiver camada de texto ruim ou for um documento escaneado;
- acompanhar o andamento, revisar o resultado e baixar Markdown, JSON e outros formatos.

O idioma padrão da interface é o português do Brasil. O seletor no topo permite alternar para English ou 中文.

## Instalação

Use Python `>=3.11,<3.15` em um ambiente virtual:

```bash
pip install uv
uv venv .mineru --python 3.12

# Linux/macOS
source .mineru/bin/activate
# Windows (PowerShell)
.\.mineru\Scripts\Activate.ps1
```

Instale o pacote com a interface web:

```bash
uv pip install -U "mineru[webui]"
```

Para desenvolvimento a partir deste repositório:

```bash
uv pip install -e ".[test,webui]" -e ./webui
```

Na primeira execução, o MinerU baixa os modelos necessários.

## Subir a interface web

```bash
mineru-kit webui
```

O comando equivalente é:

```bash
mineru-webui
```

Abra o endereço local indicado no terminal, em geral `http://127.0.0.1:7860`.

Para conectar a um servidor já em execução:

```bash
mineru-kit webui --api-url http://127.0.0.1:8000
```

## Uso com documentos em português

1. Abra a interface e envie o PDF, a imagem ou o arquivo de escritório.
2. Se o arquivo for digitalizado, tiver acentos reconhecidos de forma incorreta ou não tiver texto selecionável, marque **Forçar OCR**.
3. Escolha o nível de análise. Para a maioria dos documentos administrativos, `standard` equilibra qualidade e tempo; `flash` é mais rápido para formatos nativos.
4. Clique em **Converter**, revise o Markdown e baixe o resultado.

Esta versão do MinerU não exibe um seletor separado de idioma de OCR na interface web. O modelo padrão de OCR é o multilíngue usado para escrita latina, o mesmo caminho de `latin`. Ele cobre português do Brasil, inclusive acentos e cedilha, e continua atendendo outros idiomas. Os aliases `pt`, `pt-BR`, `portuguese` e `por` também apontam para esse modelo padrão.

Tabelas e layouts complexos dependem do nível de análise e da qualidade da digitalização. Prefira `standard` ou `advanced` em ofícios, processos, formulários e relatórios com várias colunas.

## Atribuição

Este repositório parte do MinerU publicado por [opendatalab/MinerU](https://github.com/opendatalab/MinerU). A documentação original em inglês permanece em [README.md](README.md).
