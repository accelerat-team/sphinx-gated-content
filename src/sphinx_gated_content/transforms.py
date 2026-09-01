from __future__ import annotations

from docutils import nodes

from .constants import (
    CONFIG_PLACEHOLDER,
    CONFIG_PUBLIC_BUILD,
    DEFAULT_PLACEHOLDER,
    DEFAULT_FALLBACK_TITLE,
    PRIVATE_PAGES_ATTR,
)

def _page_title(doctree) -> str:
    """Return the page title from the doctree, or a safe fallback."""
    title = doctree.next_node(nodes.title)

    if title is None:
        return DEFAULT_FALLBACK_TITLE

    return title.astext()


def replace_private_page_content(app, doctree) -> None:
    """Replace gated page content with a placeholder in public builds."""
    if not getattr(app.config, CONFIG_PUBLIC_BUILD):
        return

    docname = app.env.docname
    private_pages = getattr(app.env, PRIVATE_PAGES_ATTR, set())

    if docname not in private_pages:
        return

    title_text = _page_title(doctree)
    placeholder = getattr(app.config, CONFIG_PLACEHOLDER, DEFAULT_PLACEHOLDER)

    doctree.clear()

    section = nodes.section(ids=["gated-content"])
    section += nodes.title(text=title_text)
    section += nodes.paragraph(text=placeholder)

    doctree += section