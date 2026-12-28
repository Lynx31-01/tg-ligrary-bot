import unittest

from content import EVENTS_URL, NEWS_URL
from site_updates import _HeadingLinks, _encode_url_path


class SiteUpdateParserTests(unittest.TestCase):
    def test_pairs_event_heading_with_read_more_link(self):
        parser = _HeadingLinks()
        parser.feed(
            '<h3>Музыкальная игра «Угадай мелодию»</h3>'
            '<a href="/events/music/">Перайсці да падзеі</a>'
        )
        self.assertEqual(
            parser.items,
            [('Музыкальная игра «Угадай мелодию»', '/events/music/')],
        )

    def test_reads_news_title_linked_inside_heading(self):
        parser = _HeadingLinks()
        parser.feed('<h3><a href="/news/story/">Заголовок новости</a></h3>')
        self.assertEqual(parser.items, [('Заголовок новости', '/news/story/')])

    def test_reads_linked_event_card_without_heading(self):
        parser = _HeadingLinks()
        parser.feed('<div class="event-card"><a href="/events/lecture/">Лекция о современной науке</a></div>')
        self.assertEqual(parser.items, [('Лекция о современной науке', '/events/lecture/')])

    def test_cyrillic_section_urls_are_ascii_safe(self):
        for url in (NEWS_URL, EVENTS_URL):
            encoded = _encode_url_path(url)
            encoded.encode("ascii")
            self.assertIn("%", encoded)
            self.assertNotIn("навіны", encoded)
            self.assertNotIn("анонсы", encoded)


if __name__ == "__main__":
    unittest.main()
