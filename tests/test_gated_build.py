from __future__ import annotations

from tests.conftest import PRIVATE_BODY

def test_gated_build_keeps_private_content(gated_app):
    html = (gated_app.outdir / "private.html").read_text(encoding="utf-8")

    assert "Private Page" in html
    assert PRIVATE_BODY in html
    assert "Subscribe to read this page." not in html