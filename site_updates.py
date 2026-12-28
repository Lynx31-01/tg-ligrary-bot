"""Lightweight reader for public news/event links on grodnolib.by."""
import asyncio
from html.parser import HTMLParser
from urllib.parse import quote, urljoin, urlsplit, urlunsplit
from urllib.request import Request, urlopen

from content import EVENTS_URL, NEWS_URL, WEBSITE

CACHE_SECONDS = 300
_cache = {}
_READ_MORE = {
    "continue reading",
    "read more",
    "перайсці да падзеі",
    "чытаць далей",
    "далей",
    "подробнее",
    "читать далее",
    "więcej",
}


class _HeadingLinks(HTMLParser):
    """Extract linked headings and event-card links from varied CMS markup."""

    def __init__(self):
        super().__init__()
        self.heading_depth = 0
        self.heading_text = ""
        self.pending_heading = ""
        self.anchor = None
        self.items = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("h1", "h2", "h3", "h4", "h5"):
            self.heading_depth += 1
            self.heading_text = ""
        if tag == "a" and attrs.get("href"):
            self.anchor = {
                "title": "",
                "url": attrs["href"],
                "inside_heading": bool(self.heading_depth),
            }

    def handle_data(self, data):
        if self.anchor is not None:
            self.anchor["title"] += data
        if self.heading_depth:
            self.heading_text += data

    def handle_endtag(self, tag):
        if tag == "a" and self.anchor is not None:
            title = " ".join(self.anchor["title"].split())
            if not title or title.casefold() in _READ_MORE:
                title = " ".join(self.heading_text.split()) or self.pending_heading
            if title and len(title) > 5:
                self.items.append((title, self.anchor["url"]))
            self.anchor = None
        if tag in ("h1", "h2", "h3", "h4", "h5") and self.heading_depth:
            self.heading_depth -= 1
            self.pending_heading = " ".join(self.heading_text.split())


def _encode_url_path(url):
    """Percent-encode non-ASCII URL path characters before building an HTTP request."""
    parts = urlsplit(url)
    path = quote(parts.path, safe="/%:@!$&'()*+,;=-._~")
    return urlunsplit((parts.scheme, parts.netloc, path, parts.query, parts.fragment))


def _fetch(url):
    request = Request(
        _encode_url_path(url),
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; KarskiLibraryTelegramBot/1.1)",
            "Accept": "text/html,application/xhtml+xml",
        },
    )
    with urlopen(request, timeout=12) as response:
        html = response.read(2_000_000).decode("utf-8", errors="replace")

    parser = _HeadingLinks()
    parser.feed(html)
    seen, result = set(), []
    for title, link in parser.items:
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
        items = await asyncio.to_thread(_fetch, url)
    except Exception:
        # The static official-section button in the bot remains available.
        items = []
    _cache[kind] = (now, items)
    return items
