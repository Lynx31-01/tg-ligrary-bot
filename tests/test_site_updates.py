import unittest

from site_updates import _HeadingLinks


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


if __name__ == "__main__":
    unittest.main()
