from __future__ import annotations

from docutils import nodes


def replace_private_page_content(app, doctree, docname) -> None:
    if not app.config.gated_content_public_build:
        return

    private_pages = getattr(app.env, "gated_content_private_pages", set())

    if docname not in private_pages:
        return

    original_title = doctree.next_node(nodes.title)
    title_text = original_title.astext() if original_title else "Gated content"

    doctree.clear()

    section = nodes.section(ids=["gated-content"])
    section += nodes.title(text=title_text)
    section += nodes.paragraph(text=app.config.gated_content_placeholder)

    doctree += section