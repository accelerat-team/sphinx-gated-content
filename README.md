# sphinx-gated-content

Build public and "gated" versions of Sphinx documentation from the same source tree.

`sphinx-gated-content` lets you mark pages as private with page metadata. In public builds, private pages are replaced with a placeholder instead of publishing the real content.

```rst
:private: true

Advanced API
============

This content is subscription-only.
```

## Installation

```bash
pip install sphinx-gated-content
```

For local development:

```bash
pip install -e ".[test,docs]"
```

## Usage

In `conf.py`:

```python
import os

extensions = [
    "sphinx_gated_content",
]

gated_content_public_build = os.getenv("SPHINX_GATED_PUBLIC", "1") == "1"
```

Build the public version:

```bash
SPHINX_GATED_PUBLIC=1 sphinx-build -b html docs docs/_build/public
```

Build the "gated" version:

```bash
SPHINX_GATED_PUBLIC=0 sphinx-build -b html docs docs/_build/gated
```

## Configuration

```python
gated_content_public_build = True
gated_content_private_metadata_key = "private"
gated_content_lock_icon = "🔒"
gated_content_placeholder = "This page is available with a subscription."
```

## Security note

This extension is designed to prevent private page content from being emitted in public HTML builds.

You should still verify that public build artifacts do not include private content in:

- generated HTML
- search indexes
- downloadable source files
- static assets
- PDFs or other extra builders

## Development Setup

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it:

Linux/macOS:

```bash
source .venv/bin/activate
```

Windows:

```powershell
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install --upgrade pip
pip install -r requirements.txt
pip install -e .
```

Run tests:

```bash
pytest
```

Build the documentation:

```bash
sphinx-build -b html docs docs/_build/html
```

## Demo

Build the example documentation:

```bash
SPHINX_GATED_PUBLIC=1 python -m sphinx -b html docs docs/_build/public
```

or

```bash
SPHINX_GATED_PUBLIC=0 python -m sphinx -b html docs docs/_build/gated
```

## License

MIT