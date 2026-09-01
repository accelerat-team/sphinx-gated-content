from __future__ import annotations

from sphinx.testing.util import SphinxTestApp

from tests.conftest import PRIVATE_BODY


def _build_latex(srcdir, public: bool) -> SphinxTestApp:
    app = SphinxTestApp(
        buildername="latex",
        srcdir=srcdir,
        confoverrides={"gated_content_public_build": public},
    )
    app.build()
    return app


def test_public_latex_build_replaces_private_content(sphinx_project):
    app = _build_latex(sphinx_project, public=True)
    try:
        latex = (app.outdir / "testproject.tex").read_text(encoding="utf-8")
    finally:
        app.cleanup()

    assert "Private Page" in latex
    assert "Subscribe to read this page." in latex
    assert PRIVATE_BODY not in latex


def test_gated_latex_build_keeps_private_content(sphinx_project):
    app = _build_latex(sphinx_project, public=False)
    try:
        latex = (app.outdir / "testproject.tex").read_text(encoding="utf-8")
    finally:
        app.cleanup()

    assert "Private Page" in latex
    assert PRIVATE_BODY in latex
    assert "Subscribe to read this page." not in latex