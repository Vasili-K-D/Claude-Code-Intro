from markitdown import MarkItDown, StreamInfo
from io import BytesIO
from pathlib import Path
from pydantic import Field

SUPPORTED_EXTENSIONS = {".pdf", ".docx"}


def binary_document_to_markdown(binary_data: bytes, file_type: str) -> str:
    """Converts binary document data to markdown-formatted text."""
    md = MarkItDown()
    file_obj = BytesIO(binary_data)
    stream_info = StreamInfo(extension=file_type)
    result = md.convert(file_obj, stream_info=stream_info)
    return result.text_content


def document_path_to_markdown(
    path: str = Field(description="Absolute or relative path to a PDF or DOCX file"),
) -> str:
    """Convert a PDF or DOCX file to markdown-formatted text.

    Reads the file at the given path and converts its contents to markdown.

    When to use:
    - When you have a local file path and want its contents as markdown
    - Supports .pdf and .docx files

    Examples:
    >>> document_path_to_markdown("/docs/report.pdf")
    "# Report\\n..."
    """
    file_path = Path(path)

    extension = file_path.suffix.lower()
    if extension not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            f"Unsupported file type '{extension}'. Supported: {SUPPORTED_EXTENSIONS}"
        )

    if not file_path.exists():
        raise FileNotFoundError(f"No file found at: {path}")

    if not file_path.is_file():
        raise ValueError(f"Path is not a file: {path}")

    return binary_document_to_markdown(file_path.read_bytes(), extension.lstrip("."))
