from __future__ import annotations

import shutil
import zlib
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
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
    PRIVATE_PAGES_ATTR,
)

def _package_version() -> str:
    """Return the installed package version."""
    try:
        return version("sphinx-gated-content")
    except PackageNotFoundError:
        return "0.0.0"


def _remove_sources_folder(app: Sphinx, exception: Exception | None) -> None:
    """Remove _sources folder in public builds to prevent source exposure.
    
    The _sources folder contains the original source files (.txt format),
    which would expose gated content even if HTML pages are properly gated.
    This handler removes it after the build completes for public builds.
    """
    if exception is not None:
        return
    
    if not getattr(app.config, CONFIG_PUBLIC_BUILD):
        return
    
    sources_dir = Path(app.outdir) / "_sources"
    if sources_dir.exists():
        shutil.rmtree(sources_dir)


def _filter_objects_inventory(app: Sphinx, exception: Exception | None) -> None:
    """Remove private page entries from objects.inv in public builds.
    
    The objects.inv file contains cross-reference information for all pages,
    including gated pages. This leaks information about private pages even if
    the HTML content is properly gated. This handler removes entries for
    private pages from the inventory.
    """
    if exception is not None:
        return
    
    if not getattr(app.config, CONFIG_PUBLIC_BUILD):
        return
    
    inv_path = Path(app.outdir) / "objects.inv"
    if not inv_path.exists():
        return
    
    private_pages = set(getattr(app.env, PRIVATE_PAGES_ATTR, set()))
    if not private_pages:
        return
    
    # Read the inventory file
    with open(inv_path, "rb") as f:
        # Read header (4 lines)
        header_lines = [f.readline() for _ in range(4)]
        
        # Read and decompress the rest
        compressed = f.read()
    
    # Decompress content
    decompressed = zlib.decompress(compressed).decode("utf-8")
    
    # Filter out lines for private pages
    # Each line format: "pagename std:doc -1 path.html Label"
    filtered_lines = []
    for line in decompressed.strip().split("\n"):
        if not line.strip():
            continue
        
        # Extract the docname (first field before the space)
        docname = line.split()[0]
        
        # Check if this docname is private
        is_private = False
        if docname in private_pages:
            is_private = True
        elif docname.endswith("/index") and docname[:-6] in private_pages:
            is_private = True
        
        if not is_private:
            filtered_lines.append(line)
    
    # Recompress and write back
    filtered_content = "\n".join(filtered_lines)
    recompressed = zlib.compress(filtered_content.encode("utf-8"))
    
    with open(inv_path, "wb") as f:
        for line in header_lines:
            f.write(line)
        f.write(recompressed)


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
    app.connect("build-finished", _remove_sources_folder)
    app.connect("build-finished", _filter_objects_inventory)

    return {
        "version": _package_version(),
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }