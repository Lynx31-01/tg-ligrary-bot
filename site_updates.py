"""Lightweight reader for public news/event cards on grodnolib.by."""
import asyncio
from html.parser import HTMLParser
from urllib.parse import quote, urljoin, urlsplit, urlunsplit
from urllib.request import Request, urlopen

from content import EVENTS_URL, NEWS_URL, WEBSITE

CACHE_SECONDS = 300
_cache = {}
_VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr",
}


class _Node:
    def __init__(self, tag, attrs=None):
        self.tag = tag
        self.attrs = dict(attrs or ())
        self.children = []


class _TreeParser(HTMLParser):
    """Build a small HTML tree so cards can be selected by their real containers."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = _Node("document")
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = _Node(tag, attrs)
        self.stack[-1].children.append(node)
        if tag not in _VOID_TAGS:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.stack[-1].children.append(_Node(tag, attrs))

    def handle_endtag(self, tag):
        for index in range(len(self.stack) - 1, 0, -1):
            if self.stack[index].tag == tag:
                del self.stack[index:]
                break

    def handle_data(self, data):
        self.stack[-1].children.append(data)


def _classes(node):
    return set(node.attrs.get("class", "").split())


def _has_class(node, name):
    return name in _classes(node)


def _walk(node):
    for child in node.children:
        if isinstance(child, _Node):
            yield child
            yield from _walk(child)


def _find_all(node, predicate):
    return [item for item in _walk(node) if predicate(item)]


def _text(node):
    parts = []
    for child in node.children:
        parts.append(_text(child) if isinstance(child, _Node) else child)
    return " ".join(" ".join(parts).split())


def _first(node, predicate):
    return next(iter(_find_all(node, predicate)), None)


def _extract_news(html):
    parser = _TreeParser()
    parser.feed(html)
    container = _first(parser.root, lambda node: _has_class(node, "all-news-block"))
    if container is None:
        return []

    items = []
    for card in _find_all(container, lambda node: _has_class(node, "post")):
        heading_link = _first(
            card,
            lambda node: node.tag == "a"
            and any(parent.tag == "h3" for parent in _ancestors(card, node)),
        )
        if heading_link is None:
            heading = _first(card, lambda node: node.tag == "h3")
            heading_link = _first(heading, lambda node: node.tag == "a") if heading else None
        if heading_link is None:
            continue
        title = _text(heading_link)
        href = heading_link.attrs.get("href", "")
        if title and href:
            items.append((title, href))
    return items


def _ancestors(root, target):
    """Yield ancestors between root and target, excluding root and target."""
    path = []

    def visit(node):
        for child in node.children:
            if child is target:
                return True
            if isinstance(child, _Node):
                path.append(child)
                if visit(child):
                    return True
                path.pop()
        return False

    visit(root)
    return path


def _extract_events(html):
    parser = _TreeParser()
    parser.feed(html)
    article = _first(
        parser.root,
        lambda node: node.tag == "article" and node.attrs.get("id") == "post-310",
    )
    if article is None:
        return []

    items = []
    for card in _find_all(article, lambda node: _has_class(node, "post-anons")):
        title_node = _first(card, lambda node: _has_class(node, "anons-name"))
        footer = _first(card, lambda node: _has_class(node, "footer-post"))
        link = _first(footer, lambda node: node.tag == "a") if footer else None
        if link is None:
            link = _first(card, lambda node: node.tag == "a" and _has_class(node, "more-link"))
        title = _text(title_node) if title_node else ""
        href = link.attrs.get("href", "") if link else ""
        if title and href:
            items.append((title, href))
    return items


def _encode_url_path(url):
    """Percent-encode non-ASCII URL path characters before building an HTTP request."""
    parts = urlsplit(url)
    path = quote(parts.path, safe="/%:@!$&'()*+,;=-._~")
    return urlunsplit((parts.scheme, parts.netloc, path, parts.query, parts.fragment))


def _fetch(url, kind=None):
    request = Request(
        _encode_url_path(url),
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; KarskiLibraryTelegramBot/1.1)",
            "Accept": "text/html,application/xhtml+xml",
        },
    )
    with urlopen(request, timeout=12) as response:
        html = response.read(2_000_000).decode("utf-8", errors="replace")

    if kind is None:
        kind = "events" if urlsplit(url).path.rstrip("/") == urlsplit(EVENTS_URL).path.rstrip("/") else "news"
    raw_items = _extract_events(html) if kind == "events" else _extract_news(html)

    seen, result = set(), []
    for title, link in raw_items:
        absolute = urljoin(WEBSITE, link)
        parsed = urlsplit(absolute)
        trusted_host = parsed.hostname == "grodnolib.by" or (
            parsed.hostname and parsed.hostname.endswith(".grodnolib.by")
        )
        path = parsed.path.rstrip("/")
        if (
            absolute not in seen
            and parsed.scheme == "https"
            and trusted_host
            and path
            and path != "/"
            and not path.startswith(("/wp-content/", "/wp-admin/"))
            and len(title) <= 240
        ):
            seen.add(absolute)
            result.append({"title": title, "url": absolute})
    return result[:8]


async def get_updates(kind):
    url = EVENTS_URL if kind == "events" else NEWS_URL
    now = asyncio.get_running_loop().time()
    cached = _cache.get(kind)
    if cached and now - cached[0] < CACHE_SECONDS:
        return cached[1]
    try:
        items = await asyncio.to_thread(_fetch, url, kind)
    except Exception:
        # The static official-section button in the bot remains available.
        items = []
    _cache[kind] = (now, items)
    return items
