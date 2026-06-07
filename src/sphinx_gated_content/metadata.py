from __future__ import annotations

from typing import Any


TRUE_VALUES = {"1", "true", "yes", "on"}


def is_truthy(value: Any) -> bool:
    return str(value).strip().lower() in TRUE_VALUES


def collect_private_pages(app, doctree) -> None:
    docname = app.env.docname
    key = app.config.gated_content_private_metadata_key

    metadata = app.env.metadata.get(docname, {})
    is_private = is_truthy(metadata.get(key))

    if not hasattr(app.env, "gated_content_private_pages"):
        app.env.gated_content_private_pages = set()

    if is_private:
        app.env.gated_content_private_pages.add(docname)