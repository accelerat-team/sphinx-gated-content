from __future__ import annotations


def test_private_page_is_collected(public_app):
    private_pages = getattr(public_app.env, "gated_content_private_pages", set())

    assert "private" in private_pages
    assert "public" not in private_pages