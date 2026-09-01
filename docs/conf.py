from __future__ import annotations

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"

sys.path.insert(0, str(SRC))

project = "sphinx-gated-content"
author = "Gabriele Serra"
copyright = "2026, Accelerat"

extensions = [
    "sphinx_gated_content",
]

templates_path = ["_templates"]
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

html_title = "sphinx-gated-content"

gated_content_public_build = os.getenv("SPHINX_GATED_PUBLIC", "1") == "1"
gated_content_private_metadata_key = "private"
gated_content_lock_icon = "🔒"
gated_content_placeholder = "This page is available with a subscription."

# Replace Unicode emoji with a "lock" when building with Latex builder
latex_elements = {
    'preamble': r'''
        \DeclareUnicodeCharacter{1F512}{[lock]}
    ''',
}

# Prevent copying source files (.txt) in public builds to avoid exposing gated content
html_copy_source = not gated_content_public_build

html_theme = os.getenv("SPHINX_THEME", "alabaster")