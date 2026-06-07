from __future__ import annotations

from tests.conftest import PRIVATE_SEARCH_TOKEN

def test_private_content_not_in_search_index_for_public_build(public_app):
    searchindex = (
        public_app.outdir / "searchindex.js"
    ).read_text(encoding="utf-8")

    assert PRIVATE_SEARCH_TOKEN.lower() not in searchindex.lower()


def test_private_content_in_search_index_for_gated_build(gated_app):
    searchindex = (
        gated_app.outdir / "searchindex.js"
    ).read_text(encoding="utf-8")

    assert PRIVATE_SEARCH_TOKEN.lower() in searchindex.lower()