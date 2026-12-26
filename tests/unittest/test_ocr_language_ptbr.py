"""Garante que aliases de português usem o modelo OCR latino/multilíngue padrão."""

from mineru.model.ocr.language import normalize_ocr_model_lang


def test_portuguese_ocr_aliases_map_to_default_multilingual_model() -> None:
    """pt-BR e aliases equivalentes devem resolver para o mesmo modelo padrão de documentos latinos."""
    assert normalize_ocr_model_lang(None) == "ch"
    assert normalize_ocr_model_lang("latin") == "ch"
    for alias in ("pt", "pt-BR", "pt_br", "portuguese", "por"):
        assert normalize_ocr_model_lang(alias) == "ch"
    assert normalize_ocr_model_lang("ar") == "arabic"
    assert normalize_ocr_model_lang("ru") == "east_slavic"
