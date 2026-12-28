import unittest

from content import EVENTS_URL, NEWS_URL
from site_updates import _encode_url_path, _extract_events, _extract_news


class SiteUpdateParserTests(unittest.TestCase):
    def test_extracts_only_news_cards_from_main_news_block(self):
        html = """
        <nav><a href="/kontakty/">Кантакты</a><a href="/structure/">Структура</a></nav>
        <article id="post-378">
          <div class="entry-content">
            <h2 class="title-page">Навіны</h2>
            <div class="all-news-block">
              <div class="post">
                <div class="post-date">28.12</div>
                <h3><a href="/2026/12/28/book/">Книжный гардероб: примерь свою историю!</a></h3>
              </div>
              <div class="post">
                <div class="post-date">27.12</div>
                <h3><a href="/2026/12/27/snow/">Секреты уникальных снежинок</a></h3>
              </div>
            </div>
          </div>
        </article>
        <div class="other-post">
          <h3>Раім пазнаёміцца:</h3>
          <div class="custom-page-post">
            <a href="/2026/12/28/book/"><h4>Книжный гардероб: примерь свою историю!</h4></a>
          </div>
        </div>
        """
        self.assertEqual(
            _extract_news(html),
            [
                ("Книжный гардероб: примерь свою историю!", "/2026/12/28/book/"),
                ("Секреты уникальных снежинок", "/2026/12/27/snow/"),
            ],
        )

    def test_extracts_event_title_and_permalink_from_event_card(self):
        html = """
        <nav><a href="/kontakty/">Кантакты</a></nav>
        <article id="post-310">
          <div class="entry-content">
            <h2 class="title-page">Анонсы падзей</h2>
            <div class="post-anons">
              <h3 class="anons-name">Музыкальная игра «Угадай мелодию»</h3>
              <div class="other-desc">
                <div class="post-desc"><p>28 декабря в 11.00. Для детей.</p></div>
                <div class="footer-post">
                  <div class="link-more">
                    <a href="/2026/12/28/music/">Перайсці да падзеі</a>
                  </div>
                  <div class="post-date"><a href="/2026/12/28/music/">28 декабря 11.00</a></div>
                </div>
              </div>
            </div>
          </div>
        </article>
        """
        self.assertEqual(
            _extract_events(html),
            [("Музыкальная игра «Угадай мелодию»", "/2026/12/28/music/")],
        )

    def test_cyrillic_section_urls_are_ascii_safe(self):
        for url in (NEWS_URL, EVENTS_URL):
            encoded = _encode_url_path(url)
            encoded.encode("ascii")
            self.assertIn("%", encoded)
            self.assertNotIn("навіны", encoded)
            self.assertNotIn("анонсы", encoded)


if __name__ == "__main__":
    unittest.main()
