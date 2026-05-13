import os
import pytest
from tools.document import document_path_to_markdown


class TestDocumentPathToMarkdown:
    FIXTURES_DIR = os.path.join(os.path.dirname(__file__), "fixtures")
    DOCX_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.docx")
    PDF_FIXTURE = os.path.join(FIXTURES_DIR, "mcp_docs.pdf")

    def test_converts_pdf(self):
        result = document_path_to_markdown(self.PDF_FIXTURE)
        assert isinstance(result, str)
        assert len(result) > 0

    def test_converts_docx(self):
        result = document_path_to_markdown(self.DOCX_FIXTURE)
        assert isinstance(result, str)
        assert len(result) > 0

    def test_pdf_content_is_correct(self):
        result = document_path_to_markdown(self.PDF_FIXTURE)
        assert "#" in result or "-" in result or "*" in result

    def test_docx_content_is_correct(self):
        result = document_path_to_markdown(self.DOCX_FIXTURE)
        assert "#" in result or "-" in result or "*" in result

    def test_file_not_found_raises_error(self):
        with pytest.raises(FileNotFoundError):
            document_path_to_markdown("/nonexistent/path/file.pdf")

    def test_unsupported_extension_raises_error(self):
        with pytest.raises(ValueError):
            document_path_to_markdown(os.path.join(self.FIXTURES_DIR, "file.jpg"))

    def test_directory_path_raises_error(self):
        with pytest.raises((IsADirectoryError, ValueError)):
            document_path_to_markdown(self.FIXTURES_DIR)
