from __future__ import annotations

import re
from collections.abc import Callable
from html import escape
from typing import Any

from .constants import CONFIG_LOCK_ICON, CONFIG_PUBLIC_BUILD, PRIVATE_PAGES_ATTR

HREF_RE = re.compile(
    r'(<a\b[^>]*\bhref=["\'](?P<href>[^"\']+)["\'][^>]*>)'
    r'(?P<label>.*?)'
    r'(</a>)',
    re.IGNORECASE | re.DOTALL,
)

TOC_CONTEXT_KEYS = (
    "toctree",
    "generate_toctree_html",
    "toc",
)


def _docname_from_href(href: str, pagename: str | None = None) -> str:
    """Convert a generated HTML link into a Sphinx docname-like path.
    
    Args:
        href: The href attribute value from an <a> tag
        pagename: The current page docname (used for resolving relative paths)
    """
    href = href.split("#", 1)[0].split("?", 1)[0].strip()

    if not href or href.startswith(("http://", "https://", "mailto:")):
        return ""

    # Track how many levels up we go with ../
    relative_depth = 0
    while href.startswith("../"):
        relative_depth += 1
        href = href[3:]

    href = href.lstrip("./")

    if href.endswith("/"):
        href = f"{href}index.html"

    if href.endswith(".html"):
        href = href[:-5]

    docname = href.strip("/")

    # If we have relative path depth and a pagename, resolve it correctly
    if relative_depth > 0 and pagename:
        # Remove trailing parts of pagename based on relative depth
        # +1 accounts for the file itself being one level
        parts = pagename.split("/")
        new_parts = parts[:-relative_depth-1]
        if new_parts:
            docname = "/".join(new_parts) + "/" + docname
        # else: we're at root level, docname stays as is
    elif relative_depth == 0 and pagename and "/" in pagename:
        # Same directory (no ../) - prepend current directory
        current_dir = "/".join(pagename.split("/")[:-1])
        if current_dir:
            docname = current_dir + "/" + docname

    return docname


def _doc_matches_private_page(docname: str, private_pages: set[str]) -> bool:
    """Return whether a docname corresponds to a gated page."""
    if docname in private_pages:
        return True

    if docname.endswith("/index"):
        return docname[:-6] in private_pages

    return False


def _inject_locks(html: str, app, pagename: str | None = None) -> str:
    """Add lock icons to links pointing to gated pages in public builds."""
    if not getattr(app.config, CONFIG_PUBLIC_BUILD):
        return html

    private_pages = set(getattr(app.env, PRIVATE_PAGES_ATTR, set()))
    if not private_pages:
        return html

    icon = escape(getattr(app.config, CONFIG_LOCK_ICON))

    def replace(match: re.Match[str]) -> str:
        href = match.group("href")
        label = match.group("label")
        docname = _docname_from_href(href, pagename)

        # If href is "#" (current/active page), use pagename if available
        if not docname and href == "#" and pagename is not None:
            docname = pagename

        if not _doc_matches_private_page(docname, private_pages):
            return match.group(0)

        if icon in label:
            return match.group(0)

        return f"{match.group(1)}{label} {icon}{match.group(4)}"

    return HREF_RE.sub(replace, html)


def _wrap_html_function(func: Callable[..., str], app, pagename: str | None = None) -> Callable[..., str]:
    """Wrap a Sphinx context function and inject locks into its HTML output."""

    def wrapped(*args: Any, **kwargs: Any) -> str:
        return _inject_locks(func(*args, **kwargs), app, pagename)

    return wrapped


def add_lock_context(app, pagename, templatename, context, doctree) -> None:
    """Expose gated-content context values and patch sidebar TOC HTML."""
    private_pages = set(getattr(app.env, PRIVATE_PAGES_ATTR, set()))

    context["gated_content_private_pages"] = private_pages
    context["gated_content_is_private"] = pagename in private_pages
    context["gated_content_lock_icon"] = getattr(app.config, CONFIG_LOCK_ICON)
    context["gated_content_public_build"] = getattr(app.config, CONFIG_PUBLIC_BUILD)

    for key in TOC_CONTEXT_KEYS:
        value = context.get(key)

        if callable(value):
            context[key] = _wrap_html_function(value, app, pagename)
        elif isinstance(value, str):
            context[key] = _inject_locks(value, app, pagename)