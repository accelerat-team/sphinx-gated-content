from __future__ import annotations

import pytest

from tests.conftest import build_sphinx


THEMES = [
    "alabaster",
    "sphinx_rtd_theme",
    "shibuya",
]


@pytest.mark.parametrize("theme", THEMES)
def test_public_build_adds_lock_to_sidebar_for_theme(
    sphinx_project,
    theme,
):
    app = build_sphinx(sphinx_project, public=True, theme=theme)

    try:
        html = (app.outdir / "index.html").read_text(encoding="utf-8")

        assert "Private Page" in html
        assert "🔒" in html
    finally:
        app.cleanup()


@pytest.mark.parametrize("theme", THEMES)
def test_gated_build_does_not_add_lock_to_sidebar_for_theme(
    sphinx_project,
    theme,
):
    app = build_sphinx(sphinx_project, public=False, theme=theme)

    try:
        html = (app.outdir / "index.html").read_text(encoding="utf-8")

        assert "Private Page" in html
        assert "🔒" not in html
    finally:
        app.cleanup()