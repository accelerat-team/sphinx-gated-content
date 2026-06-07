from __future__ import annotations

from typing import Any

from .constants import CONFIG_PRIVATE_METADATA_KEY, PRIVATE_PAGES_ATTR

TRUE_VALUES: set[str] = {
    "1",
    "true",
    "yes",
    "on",
}

def is_truthy(value: Any) -> bool:
    """Return whether a metadata value should be treated as enabled."""
    return str(value).strip().lower() in TRUE_VALUES

def collect_private_pages(app, doctree) -> None:
    """Collect document names marked as gated through page metadata."""
    docname = app.env.docname
    key = getattr(app.config, CONFIG_PRIVATE_METADATA_KEY)

    metadata = app.env.metadata.get(docname, {})
    is_private = is_truthy(metadata.get(key))

    if not hasattr(app.env, PRIVATE_PAGES_ATTR):
        setattr(app.env, PRIVATE_PAGES_ATTR, set())

    private_pages = getattr(app.env, PRIVATE_PAGES_ATTR)

    if is_private:
        private_pages.add(docname)