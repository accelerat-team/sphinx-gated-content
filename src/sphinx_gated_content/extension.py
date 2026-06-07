from __future__ import annotations

from sphinx.application import Sphinx

from .metadata import collect_private_pages
from .transforms import replace_private_page_content
from .html import add_lock_context


def setup(app: Sphinx) -> dict[str, object]:
    app.add_config_value("gated_content_public_build", True, "env")
    app.add_config_value("gated_content_private_metadata_key", "private", "env")
    app.add_config_value("gated_content_lock_icon", "🔒", "html")
    app.add_config_value(
        "gated_content_placeholder",
        "This page is available with a paid subscription.",
        "html",
    )

    app.connect("doctree-read", collect_private_pages)
    app.connect("doctree-resolved", replace_private_page_content)
    app.connect("html-page-context", add_lock_context)

    return {
        "version": "0.1.0",
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }