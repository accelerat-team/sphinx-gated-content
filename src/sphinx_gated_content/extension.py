from __future__ import annotations

from importlib.metadata import PackageNotFoundError, version
from sphinx.application import Sphinx

from .metadata import collect_private_pages
from .transforms import replace_private_page_content
from .html import add_lock_context
from .constants import (
    CONFIG_LOCK_ICON,
    CONFIG_PLACEHOLDER,
    CONFIG_PRIVATE_METADATA_KEY,
    CONFIG_PUBLIC_BUILD,
    DEFAULT_LOCK_ICON,
    DEFAULT_PLACEHOLDER,
    DEFAULT_PRIVATE_METADATA_KEY,
    DEFAULT_PUBLIC_BUILD,
)

def _package_version() -> str:
    """Return the installed package version."""
    try:
        return version("sphinx-gated-content")
    except PackageNotFoundError:
        return "0.0.0"


def setup(app: Sphinx) -> dict[str, object]:
    """Register the sphinx-gated-content extension with Sphinx."""
    app.add_config_value(CONFIG_PUBLIC_BUILD, DEFAULT_PUBLIC_BUILD, 'env')
    app.add_config_value(
        CONFIG_PRIVATE_METADATA_KEY,
        DEFAULT_PRIVATE_METADATA_KEY,
        'env',
    )
    app.add_config_value(CONFIG_LOCK_ICON, DEFAULT_LOCK_ICON, 'html')
    app.add_config_value(CONFIG_PLACEHOLDER, DEFAULT_PLACEHOLDER, 'html')

    app.connect("doctree-read", collect_private_pages)
    app.connect("doctree-resolved", replace_private_page_content)
    app.connect("html-page-context", add_lock_context)

    return {
        "version": _package_version(),
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }