from pathlib import Path

from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions, RapidOcrOptions
from docling.document_converter import DocumentConverter, PdfFormatOption

from .llm import md_to_json
from .schema import Resume

_converters: dict[bool, DocumentConverter] = {}


def _get_converter(ocr: bool) -> DocumentConverter:
    if ocr not in _converters:
        pipeline_options = PdfPipelineOptions()
        pipeline_options.do_ocr = ocr
        pipeline_options.ocr_options = RapidOcrOptions(backend="onnxruntime")
        pipeline_options.do_table_structure = True
        _converters[ocr] = DocumentConverter(
            format_options={
                InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)
            }
        )
    return _converters[ocr]


def pdf_to_md(file_path: str | Path, ocr: bool = False) -> str:
    """
    Takes a PDF file path (and optional ocr flag) and returns the markdown.
    """
    converter = _get_converter(ocr)
    result = converter.convert(str(file_path))
    return result.document.export_to_markdown()


def parse_resume(file_path: str | Path, ocr: bool = False, model: str | None = None) -> Resume:
    """
    Full pipeline: converts a PDF resume to markdown, then structures and validates it.
    """
    markdown = pdf_to_md(file_path, ocr=ocr)
    return md_to_json(markdown, schema=Resume.model_json_schema(), model=model)
