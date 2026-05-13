# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands

```bash
# Create virtual environment
uv venv

# Install package in development mode
uv pip install -e .

# Start the MCP server
uv run main.py

# Run all tests
uv run pytest

# Run a single test file
uv run pytest tests/test_document.py

# Run a single test by name
uv run pytest tests/test_document.py::TestBinaryDocumentToMarkdown::test_binary_document_to_markdown_with_pdf
```

## Architecture

`main.py` is the MCP server entry point. It instantiates a `FastMCP` server, registers tool functions with `mcp.tool()(fn)`, and calls `mcp.run()`.

Tool implementations live in `tools/`. Each tool is a plain Python function — no MCP-specific imports needed in the tool file itself. Registration happens in `main.py`.

`tools/document.py` contains `binary_document_to_markdown`, which wraps the `markitdown` library to convert binary document bytes (PDF, DOCX, etc.) to markdown text via a `BytesIO` stream.

Tests live in `tests/` with binary fixture files under `tests/fixtures/`. Tests read fixtures from disk as bytes and pass them directly to tool functions.

## Defining MCP Tools

Tools are plain Python functions registered via `mcp.tool()(fn)` in `main.py`. Use `pydantic.Field` for parameter descriptions — MCP exposes these to the AI client as the parameter schema.

```python
from pydantic import Field

def my_tool(
    param1: str = Field(description="Detailed description of this parameter"),
    param2: int = Field(description="Explain what this parameter does"),
) -> ReturnType:
    """One-line summary.

    Detailed explanation of functionality.

    When to use:
    - Use case A
    - Use case B (and when NOT to use it)

    Examples:
    >>> my_tool("foo", 42)
    "expected output"
    """
    # implementation
```

Register the tool in `main.py`:

```python
from tools.my_module import my_tool
mcp.tool()(my_tool)
```

The docstring drives the tool description shown to the AI client — write it as if instructing an AI when and how to call this function.

## Code Style

All function parameters and return values must have explicit Python type annotations.
