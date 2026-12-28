"""Lightweight reader for public news/event headings on grodnolib.by."""
import asyncio
from html.parser import HTMLParser
from urllib.request import Request, urlopen
from urllib.parse import urljoin, urlparse

from content import EVENTS_URL, NEWS_URL, WEBSITE

CACHE_SECONDS = 900
_cache = {}


class _HeadingLinks(HTMLParser):
    """Pair article headings with their own links, including event cards."""

    def __init__(self):
        super().__init__()
        self.heading_depth = 0
        self.heading_text = ""
        self.pending_heading = ""
        self.anchor = None
        self.items = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("h2", "h3", "h4"):
            self.heading_depth += 1
            self.heading_text = ""
        if tag == "a" and attrs.get("href") and (self.heading_depth or self.pending_heading):
            self.anchor = {"title": "", "url": attrs["href"], "inside_heading": bool(self.heading_depth)}

    def handle_data(self, data):
        if self.anchor is not None:
            self.anchor["title"] += data
        elif self.heading_depth:
            self.heading_text += data

    def handle_endtag(self, tag):
        if tag == "a" and self.anchor is not None:
            title = " ".join(self.anchor["title"].split())
            if not self.anchor["inside_heading"] and (
                not title or title.lower() in {"continue reading", "перайсці да падзеі"}
            ):
                title = self.pending_heading
            if title and len(title) > 5:
                self.items.append((title, self.anchor["url"]))
            self.anchor = None
            self.pending_heading = ""
        if tag in ("h2", "h3", "h4") and self.heading_depth:
            self.heading_depth -= 1
            self.pending_heading = " ".join(self.heading_text.split())


def _fetch(url):
    request = Request(url, headers={"User-Agent": "KarskiLibraryTelegramBot/1.0"})
    with urlopen(request, timeout=8) as response:
        html = response.read(1_500_000).decode("utf-8", errors="replace")
    parser = _HeadingLinks()
    parser.feed(html)
    seen, result = set(), []
    for title, link in parser.items:
        absolute = urljoin(WEBSITE, link)
        parsed = urlparse(absolute)
        trusted_host = parsed.hostname == "grodnolib.by" or (
            parsed.hostname and parsed.hostname.endswith(".grodnolib.by")
        )
        if absolute not in seen and parsed.scheme == "https" and trusted_host:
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
    except (OSError, TimeoutError, ValueError):
        items = []
    _cache[kind] = (now, items)
    return items
