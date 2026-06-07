from __future__ import annotations

import pytest
from pathlib import Path
from sphinx.testing.util import SphinxTestApp

PRIVATE_BODY = "This content is private and should not appear in public builds."
PRIVATE_SEARCH_TOKEN = "PRIVATE_UNIQUE_SEARCH_TOKEN_12345"

@pytest.fixture()
def sphinx_project(tmp_path: Path) -> Path:
    srcdir = tmp_path / "src"
    srcdir.mkdir()

    (srcdir / "conf.py").write_text(
        """
extensions = ["sphinx_gated_content"]

master_doc = "index"
project = "Test Project"

gated_content_private_metadata_key = "private"
gated_content_lock_icon = "🔒"
gated_content_placeholder = "Subscribe to read this page."
""".strip(),
        encoding="utf-8",
    )

    (srcdir / "index.rst").write_text(
        """
Test Project
============

.. toctree::
   :maxdepth: 2

   public
   private
""".strip(),
        encoding="utf-8",
    )

    (srcdir / "public.rst").write_text(
        """
Public Page
===========

This content is public.
""".strip(),
        encoding="utf-8",
    )

    (srcdir / "private.rst").write_text(
        f"""
:private: true

Private Page
============

{PRIVATE_BODY}

{PRIVATE_SEARCH_TOKEN}
""".strip(),
        encoding="utf-8",
    )

    return srcdir


def build_sphinx(
    srcdir: Path,
    *,
    public: bool,
    theme: str = "alabaster",
) -> SphinxTestApp:
    """Build a temporary Sphinx project for extension tests."""
    confoverrides = {
        "html_theme": theme,
        "gated_content_public_build": public,
    }

    app = SphinxTestApp(
        buildername="html",
        srcdir=srcdir,
        confoverrides=confoverrides,
    )
    app.build()
    return app


@pytest.fixture()
def public_app(sphinx_project: Path) -> SphinxTestApp:
    app = build_sphinx(sphinx_project, public=True)
    yield app
    app.cleanup()


@pytest.fixture()
def gated_app(sphinx_project: Path) -> SphinxTestApp:
    app = build_sphinx(sphinx_project, public=False)
    yield app
    app.cleanup()