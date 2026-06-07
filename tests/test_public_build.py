from __future__ import annotations

def test_public_build_replaces_private_content(public_app):
    html = (public_app.outdir / "private.html").read_text(encoding="utf-8")

    assert "Private Page" in html
    assert "Subscribe to read this page." in html
    assert "This content is private and should not appear" not in html


def test_public_build_keeps_public_content(public_app):
    html = (public_app.outdir / "public.html").read_text(encoding="utf-8")

    assert "Public Page" in html
    assert "This content is public." in html