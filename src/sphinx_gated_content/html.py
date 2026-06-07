from __future__ import annotations

import re
from html import escape


HREF_RE = re.compile(
    r'(<a\b[^>]*\bhref=["\'](?P<href>[^"\']+)["\'][^>]*>)(?P<label>.*?)(</a>)',
    re.IGNORECASE | re.DOTALL,
)


def _docname_from_href(href: str) -> str:
    href = href.split("#", 1)[0].split("?", 1)[0].strip()

    if not href or href.startswith(("http://", "https://", "mailto:")):
        return ""

    href = href.lstrip("./")

    while href.startswith("../"):
        href = href[3:]

    if href.endswith("/"):
        href = href + "index.html"

    if href.endswith(".html"):
        href = href[:-5]

    return href.strip("/")


def _inject_locks(html: str, app, pagename: str | None = None) -> str:
    if not app.config.gated_content_public_build:
        return html

    private_pages = set(getattr(app.env, "gated_content_private_pages", set()))
    if not private_pages:
        return html

    icon = escape(app.config.gated_content_lock_icon)

    def replace(match: re.Match[str]) -> str:
        href = match.group("href")
        label = match.group("label")
        docname = _docname_from_href(href)

        should_lock = docname in private_pages

        # Classic theme may render the current page link differently.
        if not should_lock and pagename in private_pages:
            if "Private Page" in label:
                should_lock = True

        if not should_lock:
            return match.group(0)

        if icon in label:
            return match.group(0)

        return f"{match.group(1)}{label} {icon}{match.group(4)}"

    return HREF_RE.sub(replace, html)


def _wrap_html_function(func, app, pagename: str):
    def wrapped(*args, **kwargs):
        return _inject_locks(func(*args, **kwargs), app, pagename)

    return wrapped


def add_lock_context(app, pagename, templatename, context, doctree) -> None:
    private_pages = set(getattr(app.env, "gated_content_private_pages", set()))

    context["gated_content_private_pages"] = private_pages
    context["gated_content_is_private"] = pagename in private_pages
    context["gated_content_lock_icon"] = app.config.gated_content_lock_icon
    context["gated_content_public_build"] = app.config.gated_content_public_build

    for key in (
        "toctree",
        "generate_toctree_html",
        "toc",
    ):
        value = context.get(key)

        if callable(value):
            context[key] = _wrap_html_function(value, app, pagename)
        elif isinstance(value, str):
            context[key] = _inject_locks(value, app, pagename)