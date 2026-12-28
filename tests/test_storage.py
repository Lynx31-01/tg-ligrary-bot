import os
import tempfile
import unittest

from storage import Storage


class StorageTest(unittest.TestCase):
    def setUp(self):
        fd, self.path = tempfile.mkstemp(suffix=".db")
        os.close(fd)
        self.storage = Storage(self.path)

    def tearDown(self):
        self.storage.close()
        os.remove(self.path)

    def test_default_language(self):
        self.assertEqual(self.storage.get_language(1), "be")

    def test_set_and_get_language(self):
        self.storage.set_language(1, "ru")
        self.assertEqual(self.storage.get_language(1), "ru")

    def test_subscribe_and_list_subscribers(self):
        self.storage.set_language(1, "uk")
        self.storage.set_subscribed(1, True)
        self.assertTrue(self.storage.is_subscribed(1))
        self.assertEqual(self.storage.subscribers(), [(1, "uk")])

    def test_unsubscribe_removes_from_list(self):
        self.storage.set_subscribed(1, True)
        self.storage.set_subscribed(1, False)
        self.assertFalse(self.storage.is_subscribed(1))
        self.assertEqual(self.storage.subscribers(), [])

    def test_language_preserved_on_resubscribe(self):
        self.storage.set_language(1, "en")
        self.storage.set_subscribed(1, True)
        self.storage.set_subscribed(1, False)
        self.storage.set_subscribed(1, True)
        self.assertEqual(self.storage.get_language(1), "en")


if __name__ == "__main__":
    unittest.main()
