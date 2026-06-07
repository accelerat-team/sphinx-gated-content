from __future__ import annotations

import pytest

from tests.conftest import build_sphinx, PRIVATE_BODY, PRIVATE_SEARCH_TOKEN

THEMES = [
    "alabaster",
    "sphinx_rtd_theme",
    "shibuya",
]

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
            assert PRIVATE_BODY not in private_html
            assert PRIVATE_SEARCH_TOKEN.lower() not in searchindex.lower()
            assert "🔒" in index_html
        else:
            assert "Subscribe to read this page." not in private_html
            assert PRIVATE_BODY in private_html
            assert PRIVATE_SEARCH_TOKEN.lower() in searchindex.lower()
            assert "🔒" not in index_html

    finally:
        app.cleanup()