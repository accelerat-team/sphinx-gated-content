from __future__ import annotations


def test_extension_imports():
    import sphinx_gated_content

    assert sphinx_gated_content.setup is not None