from __future__ import annotations

import pytest

from tests.conftest import build_sphinx


THEMES = [
    "alabaster",
    "sphinx_rtd_theme",
    "shibuya",
]

PRIVATE_TOKEN = "PRIVATE_UNIQUE_SEARCH_TOKEN_12345"

@pytest.mark.parametrize("theme", THEMES)
@pytest.mark.parametrize("public", [True, False])
def test_private_page_behavior_across_themes(
    sphinx_project,
    theme,
    public,
):
    app = build_sphinx(
        sphinx_project,
        public=public,
        theme=theme,
    )

    try:
        private_html = (
            app.outdir / "private.html"
        ).read_text(encoding="utf-8")

        searchindex = (
            app.outdir / "searchindex.js"
        ).read_text(encoding="utf-8")

        index_html = (
            app.outdir / "index.html"
        ).read_text(encoding="utf-8")

        if public:
            assert "Subscribe to read this page." in private_html
            assert "This content is private and should not appear" not in private_html
            assert PRIVATE_TOKEN.lower() not in searchindex.lower()
            assert "🔒" in index_html
        else:
            assert "Subscribe to read this page." not in private_html
            assert "This content is private and should not appear" in private_html
            assert PRIVATE_TOKEN.lower() in searchindex.lower()
            assert "🔒" not in index_html

    finally:
        app.cleanup()