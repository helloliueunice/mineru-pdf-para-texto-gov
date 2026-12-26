"""Dicionário da interface Gradio em inglês, chinês simplificado e português do Brasil."""

from __future__ import annotations

import html
import re

# Cada item segue a ordem inglês, chinês simplificado e português do Brasil.
MESSAGES: dict[str, tuple[str, str, str]] = {
    "header_title": ('MinerU 4: Document Extraction', 'MinerU 4：文档提取', 'MinerU 4: Extração de documentos'),
    "header_subtitle": (
        'Open-source document extraction for PDF/JPG/PNG, DOC/DOCX, PPT/PPTX, XLS/XLSX, RTF, ODT/ODS/ODP, EPUB, HTML/MHTML, OFD, CSV and TSV.',
        '开源文档提取工具，支持 PDF/JPG/PNG、DOC/DOCX、PPT/PPTX、XLS/XLSX、RTF、ODT/ODS/ODP、EPUB、HTML/MHTML、OFD、CSV 和 TSV。',
        'Ferramenta de código aberto para extrair PDF/JPG/PNG, DOC/DOCX, PPT/PPTX, XLS/XLSX, RTF, ODT/ODS/ODP, EPUB, HTML/MHTML, OFD, CSV e TSV.',
    ),
    "header_support_text": ('If you find our project helpful, please consider supporting us with a ⭐️!', '如果我们的项目对您有帮助，请点亮 ⭐️ 支持我们！', 'Se este projeto for útil, considere apoiá-lo com uma ⭐️!'),
    "stars": ('GitHub stars', 'GitHub 星标', 'Estrelas no GitHub'),
    "code": ('Code', '代码', 'Código'),
    "model": ('Models', '模型', 'Modelos'),
    "paper": ('Papers', '论文', 'Artigos'),
    "docs": ('Docs', '文档', 'Documentação'),
    "docs_url": ('https://opendatalab.github.io/MinerU/', 'https://opendatalab.github.io/MinerU/zh/', 'https://opendatalab.github.io/MinerU/'),
    "homepage": ('Homepage', '主页', 'Página inicial'),
    "download": ('Download', '下载', 'Baixar'),
    "upload": ('Select a document to parse', '请选择要解析的文件', 'Selecione um documento para analisar'),
    "upload_drop": ('Choose, drop or paste a document or image', '选择、拖放或粘贴文件或图片', 'Escolha, solte ou cole um documento ou imagem'),
    "upload_choose": ('Choose', '选择', 'Escolher'),
    "upload_drag": ('Drop', '拖放', 'Soltar'),
    "upload_paste": ('Paste', '粘贴', 'Colar'),
    "upload_document": ('Document', '文档', 'Documento'),
    "upload_image": ('Image', '图片', 'Imagem'),
    "upload_or": ('or', '或', 'ou'),
    "upload_retry": ('Retry', '重试', 'Tentar de novo'),
    "upload_clear": ('Clear file', '清除文件', 'Remover arquivo'),
    "upload_cancel": ('Cancel upload and clear file', '取消上传并清除文件', 'Cancelar envio e remover arquivo'),
    "upload_complete": ('Uploaded', '已上传', 'Enviado'),
    "upload_confirming": ('Confirming upload…', '正在确认上传…', 'Confirmando envio…'),
    "upload_failed": ('Upload failed', '上传失败', 'Falha no envio'),
    "upload_size_unknown": ('Size unavailable', '大小未知', 'Tamanho indisponível'),
    "upload_progress": ('Upload progress', '上传进度', 'Progresso do envio'),
    "uploading": ('Uploading…', '正在上传…', 'Enviando…'),
    "upload_unsupported": ('Unsupported file type', '不支持此文件类型', 'Tipo de arquivo não suportado'),
    "preparing_pdf": ('Preparing PDF preview…', '正在准备 PDF 预览…', 'Preparando a pré-visualização do PDF…'),
    "tier": ('Parsing tier', '解析等级', 'Nível de análise'),
    "tier_value": ('Parsing tier: {tier}{notice}', '解析等级：{tier}{notice}', 'Nível de análise: {tier}{notice}'),
    "tier_flash": ('flash', 'flash（极速）', 'flash'),
    "tier_basic": ('basic (medium)', 'basic（中）', 'basic (médio)'),
    "tier_standard": ('standard (high)', 'standard（高）', 'standard (alto)'),
    "tier_advanced": ('advanced (xhigh)', 'advanced（极高）', 'advanced (muito alto)'),
    "tier_compact_flash": ('flash', 'flash · 极速', 'flash'),
    "tier_compact_basic": ('basic · medium', 'basic · 中', 'basic · médio'),
    "tier_compact_standard": ('standard · high', 'standard · 高', 'standard · alto'),
    "tier_compact_advanced": ('advanced · xhigh', 'advanced · 极高', 'advanced · muito alto'),
    "tier_reset": ('Reset to default: {tier}', '恢复默认等级：{tier}', 'Restaurar o padrão: {tier}'),
    "tier_at_default": ('Already at default: {tier}', '已是默认等级：{tier}', 'Já está no padrão: {tier}'),
    "tier_locked": ('This format uses Flash', '当前格式固定使用 Flash', 'Este formato usa Flash'),
    "runtime_device_gpu": ('GPU acceleration', 'GPU 加速', 'Aceleração por GPU'),
    "runtime_device_cpu": ('CPU mode', 'CPU 模式', 'Modo CPU'),
    "runtime_device_unknown": ('Device status unknown', '设备状态未知', 'Status do dispositivo desconhecido'),
    "tier_unavailable_suffix": (' (unavailable on this server)', '（当前服务不可用）', ' (indisponível neste servidor)'),
    "force_ocr": ('Force OCR', '强制 OCR', 'Forçar OCR'),
    "force_ocr_info": ('Ignore the PDF text layer and perform OCR', '忽略 PDF 文本层并进行 OCR', 'Ignorar a camada de texto do PDF e executar OCR'),
    "page_range": ('Page range', '页码范围', 'Intervalo de páginas'),
    "start_page": ('Start page', '起始页', 'Página inicial'),
    "end_page": ('End page', '结束页', 'Página final'),
    "start_page_short": ('From', '起始', 'De'),
    "end_page_short": ('To', '结束', 'Até'),
    "page_count": ('{count} pages', '{count} 页', '{count} páginas'),
    "page_limit": ('Max {count}', '单次最多 {count} 页', 'Máx. {count}'),
    "page_first": ('First {count}', '前 {count} 页', 'Primeiras {count}'),
    "page_all": ('All', '全部', 'Todas'),
    "page_interval": ('Pages {start}–{end}', '第 {start}–{end} 页', 'Páginas {start}–{end}'),
    "page_single": ('Page {page}', '第 {page} 页', 'Página {page}'),
    "page_read_failed_short": ('Page count unavailable', '无法读取页数', 'Não foi possível ler o número de páginas'),
    "page_unlimited": ('No limit', '不限页数', 'Sem limite'),
    "reading_pages": ('Reading PDF page count…', '正在读取 PDF 页数…', 'Lendo o número de páginas do PDF…'),
    "page_read_failed": (
        'Cannot read the PDF page count. Check whether the file is damaged or password-protected.',
        '无法读取 PDF 页数，请检查文件是否损坏或需要密码。',
        'Não foi possível ler o número de páginas do PDF. Verifique se o arquivo está danificado ou protegido por senha.',
    ),
    "page_limit_exceeded": (
        'At most {limit} pages can be parsed per conversion; {count} pages are selected.',
        '单次最多解析 {limit} 页，当前选择了 {count} 页。',
        'É possível analisar no máximo {limit} páginas por conversão; {count} páginas foram selecionadas.',
    ),
    "flash_unavailable": ('This format requires Flash, which is unavailable on this server', '该格式仅支持 Flash，当前服务不可用', 'Este formato exige o nível Flash, indisponível neste servidor'),
    "convert": ('Convert', '转换', 'Converter'),
    "clear": ('Clear', '清除', 'Limpar'),
    "preview": ('Document preview', '文档预览', 'Pré-visualização do documento'),
    "pdf_loading": ('Loading PDF…', '正在加载 PDF…', 'Carregando PDF…'),
    "pdf_previous": ('Previous page', '上一页', 'Página anterior'),
    "pdf_next": ('Next page', '下一页', 'Próxima página'),
    "pdf_page": ('Page', '页码', 'Página'),
    "pdf_zoom_out": ('Zoom out', '缩小', 'Reduzir'),
    "pdf_zoom_in": ('Zoom in', '放大', 'Ampliar'),
    "trace_regions": ('Layout annotations', '版式标注', 'Anotações de layout'),
    "trace_page_sync": ('Sync pages', '翻页联动', 'Sincronizar páginas'),
    "trace_source": ('Source page', '来源页', 'Página de origem'),
    "trace_merged": ('Merged', '合并', 'Mesclado'),
    "trace_merged_description": ('Merged from {count} source blocks', '由 {count} 个原始内容块合并', 'Mesclado a partir de {count} blocos de origem'),
    "pdf_fit_width": ('Fit width', '适应宽度', 'Ajustar à largura'),
    "pdf_invalid": ('This PDF is damaged or invalid.', 'PDF 已损坏或格式无效。', 'Este PDF está danificado ou é inválido.'),
    "pdf_password": ('This PDF requires a password and cannot be previewed.', '此 PDF 需要密码，暂时无法预览。', 'Este PDF exige senha e não pode ser pré-visualizado.'),
    "pdf_load_failed": ('Could not load the PDF preview. Please upload the file again.', 'PDF 预览加载失败，请重新上传文件。', 'Não foi possível carregar a pré-visualização do PDF. Envie o arquivo novamente.'),
    "empty_preview": ('No source document preview', '暂无源文档预览', 'Nenhuma pré-visualização do documento de origem'),
    "source_preview": ('Source document preview', '源文档预览', 'Pré-visualização do documento de origem'),
    "ofd_preview_failed": ('Could not preview this OFD file. You can still try converting it.', 'OFD 预览生成失败，仍可尝试解析该文件。', 'Não foi possível pré-visualizar este arquivo OFD. Ainda é possível tentar convertê-lo.'),
    "html_preview_failed": ('Could not preview this HTML file. You can still try converting it.', 'HTML 预览生成失败，仍可尝试解析该文件。', 'Não foi possível pré-visualizar este arquivo HTML. Ainda é possível tentar convertê-lo.'),
    "mhtml_preview_failed": ('Could not preview this MHTML file. You can still try converting it.', 'MHTML 预览生成失败，仍可尝试解析该文件。', 'Não foi possível pré-visualizar este arquivo MHTML. Ainda é possível tentar convertê-lo.'),
    "epub_loading": ('Loading EPUB…', '正在加载 EPUB…', 'Carregando EPUB…'),
    "epub_previous": ('Previous section', '上一节', 'Seção anterior'),
    "epub_next": ('Next section', '下一节', 'Próxima seção'),
    "epub_spine": ('Section', '章节', 'Seção'),
    "epub_contents": ('Contents', '目录', 'Sumário'),
    "epub_preview_failed": ('Could not preview this EPUB file. You can still try converting it.', 'EPUB 预览生成失败，仍可尝试解析该文件。', 'Não foi possível pré-visualizar este arquivo EPUB. Ainda é possível tentar convertê-lo.'),
    "unsupported_preview": ('No source preview for this format', '该格式暂无源文档预览', 'Não há pré-visualização de origem para este formato'),
    "result_ready": ('Results are ready', '结果已生成', 'Os resultados estão prontos'),
    "markdown": ('Markdown', 'Markdown', 'Markdown'),
    "outline_title": ('Contents', '目录', 'Sumário'),
    "outline_expand": ('Expand section', '展开章节', 'Expandir seção'),
    "outline_collapse": ('Collapse section', '收起章节', 'Recolher seção'),
    "json_view": ('JSON', 'JSON', 'JSON'),
    "download_results": ('Download results', '下载结果', 'Baixar resultados'),
    "examples": ('Examples', '示例', 'Exemplos'),
    "preparing_download": ('Preparing…', '准备中…', 'Preparando…'),
    "download_failed": ('{format} download failed: {error}', '{format} 下载失败：{error}', 'Falha ao baixar {format}: {error}'),
    "missing_download": ('No download file was received. Please try again.', '未获得下载文件，请重试。', 'Nenhum arquivo para download foi recebido. Tente novamente.'),
    "stale_download": ('The parsing result has changed. Please download again.', '解析结果已变更，请重新下载。', 'O resultado da análise mudou. Baixe novamente.'),
    "office_loading": ('Loading document…', '正在加载文档…', 'Carregando documento…'),
    "office_error_office": ('Could not preview this document. You can still try converting it.', '文档预览失败，仍可尝试解析。', 'Não foi possível pré-visualizar este documento. Ainda é possível tentar convertê-lo.'),
    "office_prev": ('Previous slide', '上一张', 'Slide anterior'),
    "office_next": ('Next slide', '下一张', 'Próximo slide'),
    "office_slide_of": ('Slide {current} / {total}', '第 {current} / {total} 张', 'Slide {current} / {total}'),
    "office_sheets": ('Sheets', '工作表', 'Planilhas'),
    "office_zoom_fit": ('Fit to window', '适应窗口', 'Ajustar à janela'),
    "office_zoom_in": ('Zoom in', '放大', 'Ampliar'),
    "office_zoom_out": ('Zoom out', '缩小', 'Reduzir'),
    "office_fullscreen": ('Full screen', '全屏', 'Tela cheia'),
    "office_fullscreen_exit": ('Exit full screen', '退出全屏', 'Sair da tela cheia'),
    "status_idle_title": ('Waiting', '等待任务', 'Aguardando'),
    "status_idle_hint": ('Upload a file and start conversion.', '上传文件后开始转换。', 'Envie um arquivo e inicie a conversão.'),
    "status_latest": ('Latest status', '最新状态', 'Status mais recente'),
    "status_step_prepare": ('Prepare', '准备请求', 'Preparar'),
    "status_step_check": ('Check service', '检查服务', 'Verificar serviço'),
    "status_step_submit": ('Submit', '提交任务', 'Enviar'),
    "status_step_queue": ('Queue', '排队', 'Fila'),
    "status_step_process": ('Parse', '解析中', 'Analisar'),
    "status_step_download": ('Download', '下载结果', 'Baixar'),
    "status_step_outputs": ('Build outputs', '整理输出', 'Montar saídas'),
    "status_step_done": ('Done', '完成', 'Concluído'),
    "status_step_failed": ('Failed', '失败', 'Falhou'),
    "preparing_request": ('Preparing request...', '正在准备请求…', 'Preparando a solicitação...'),
    "checking_server": ('Checking server status...', '正在检查服务状态…', 'Verificando o status do servidor...'),
    "preparing_file": ('Preparing file...', '正在准备文件…', 'Preparando o arquivo...'),
    "submitting_task": ('Submitting task...', '正在提交任务…', 'Enviando a tarefa...'),
    "queued_locally": ('Queued locally', '本地排队中', 'Na fila local'),
    "queued_on_server": ('Queued on server', '服务端排队中', 'Na fila do servidor'),
    "processing_on_server": ('Processing on server...', '服务端解析中…', 'Processando no servidor...'),
    "service_recovering": ('Parse service is recovering...', '解析服务恢复中…', 'O serviço de análise está se recuperando...'),
    "service_recovery_failed": ('Parse service recovery failed', '解析服务恢复失败，请稍后重试', 'Falha na recuperação do serviço de análise'),
    "task_execution_timeout": ('Task execution timed out', '任务执行超时', 'O tempo de execução da tarefa esgotou'),
    "worker_restarted": ('Worker was replaced; please retry', '解析服务已重启，请重试本次任务', 'O processo de análise foi substituído; tente novamente'),
    "processing_elapsed": ('Processing on server ({elapsed}s)', '服务端解析中（{elapsed} 秒）', 'Processando no servidor ({elapsed}s)'),
    "downloading_result": ('Task completed, downloading result...', '任务已完成，正在下载结果…', 'Tarefa concluída, baixando o resultado...'),
    "processing_output": ('Preparing outputs...', '正在整理输出…', 'Preparando as saídas...'),
    "completed": ('Completed', '已完成', 'Concluído'),
    "completed_elapsed": ('Completed ({elapsed}s)', '已完成（{elapsed} 秒）', 'Concluído ({elapsed}s)'),
    "failed": ('Failed: {error}', '失败：{error}', 'Falhou: {error}'),
    "missing_input": ('input file does not exist', '输入文件不存在', 'o arquivo de entrada não existe'),
    "unsupported_input": ("unsupported file type '.{suffix}'", "不支持的文件类型 '.{suffix}'", "tipo de arquivo não suportado '.{suffix}'"),
    "invalid_tier": ('Invalid tier slider position', '解析档位无效', 'Posição inválida do seletor de nível'),
    "ui_language": ('Interface language', '界面语言', 'Idioma da interface'),
    "ui_language_pt": ('Português', 'Português', 'Português'),
    "ui_language_en": ('English', 'English', 'English'),
    "ui_language_zh": ('中文', '中文', '中文'),
}


DEFAULT_LOCALE = "pt"
LOCALE_INDEX = {"en": 0, "zh": 1, "pt": 2}
HTML_LANG = {"en": "en", "zh": "zh-CN", "pt": "pt-BR"}


def translations() -> dict[str, dict[str, str]]:
    """Fornece o dicionário nomeado para os componentes nativos do Gradio."""
    english = {f"mineru.{key}": pair[0] for key, pair in MESSAGES.items()}
    chinese = {f"mineru.{key}": pair[1] for key, pair in MESSAGES.items()}
    portuguese = {f"mineru.{key}": pair[2] for key, pair in MESSAGES.items()}
    return {
        "en": english,
        "zh": chinese,
        "zh-CN": chinese,
        "zh-TW": chinese,
        "pt": portuguese,
        "pt-BR": portuguese,
        "pt-PT": portuguese,
    }


def localized_text(key: str, **values: object) -> str:
    """Gera marcação trilíngue; os parâmetros entram só como texto escapado."""
    english, chinese, portuguese = (template.format(**values) for template in MESSAGES[key])
    return _localized_span(key, english, chinese, portuguese)


def _localized_span(key: str, english: str, chinese: str, portuguese: str) -> str:
    """Escapa atributos e texto visível para que detalhes de erro não virem HTML ativo."""
    return (
        f'<span data-mineru-i18n-key="{html.escape(key, quote=True)}"'
        f' data-mineru-i18n-en="{html.escape(english, quote=True)}"'
        f' data-mineru-i18n-zh="{html.escape(chinese, quote=True)}"'
        f' data-mineru-i18n-pt="{html.escape(portuguese, quote=True)}">{html.escape(portuguese)}</span>'
    )


def _message_pair(message: str) -> tuple[str, str, str]:
    """Traduz mensagens fixas e modelos conhecidos; detalhes desconhecidos permanecem originais."""
    for pair in MESSAGES.values():
        if message in pair:
            return pair
    if message.startswith("Failed: "):
        detail = _message_pair(message[8:])
        return tuple(template.format(error=item) for template, item in zip(MESSAGES["failed"], detail))
    for prefix in ("tier_unavailable: ", "page_range_invalid: "):
        if message.startswith(prefix):
            return tuple(prefix + detail for detail in _message_pair(message[len(prefix) :]))
    patterns = (
        (r"Processing on server \((?P<elapsed>[\d.]+)s\)", "processing_elapsed"),
        (r"Completed \((?P<elapsed>[\d.]+)s\)", "completed_elapsed"),
        (r"unsupported file type '\.(?P<suffix>[^']*)'", "unsupported_input"),
        (r"单次最多解析 (?P<limit>\d+) 页，当前选择了 (?P<count>\d+) 页。", "page_limit_exceeded"),
        (
            r"É possível analisar no máximo (?P<limit>\d+) páginas por conversão; (?P<count>\d+) páginas foram selecionadas\.",
            "page_limit_exceeded",
        ),
        (r"At most (?P<limit>\d+) pages can be parsed per conversion; (?P<count>\d+) pages are selected\.", "page_limit_exceeded"),
    )
    for pattern, key in patterns:
        if match := re.fullmatch(pattern, message):
            return tuple(template.format(**match.groupdict()) for template in MESSAGES[key])
    for key in ("queued_locally", "queued_on_server"):
        english, chinese, portuguese = MESSAGES[key]
        for source, replacements in (
            (english, (english, chinese, portuguese)),
            (chinese, (english, chinese, portuguese)),
            (portuguese, (english, chinese, portuguese)),
        ):
            if message.startswith(source) and set(message[len(source) :]) <= {"."}:
                suffix = message[len(source) :]
                return tuple(item + suffix for item in replacements)
    return message, message, message


def localized_message(message: str) -> str:
    """Mantém o protocolo de status do backend e só acrescenta a exibição trilíngue no HTML."""
    return _localized_span("status_message", *_message_pair(message))


def preview_placeholder(key: str) -> str:
    """Mantém o contêiner de pré-visualização e localiza apenas o texto interno."""
    return f'<div class="mineru-kit-empty-preview">{localized_text(key)}</div>'


__all__ = [
    "DEFAULT_LOCALE",
    "HTML_LANG",
    "LOCALE_INDEX",
    "MESSAGES",
    "localized_message",
    "localized_text",
    "preview_placeholder",
    "translations",
]
