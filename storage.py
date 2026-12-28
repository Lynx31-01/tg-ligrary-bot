import sqlite3


class Storage:
    def __init__(self, path: str):
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self.conn.execute("CREATE TABLE IF NOT EXISTS users (chat_id INTEGER PRIMARY KEY, language TEXT NOT NULL DEFAULT 'be', subscribed INTEGER NOT NULL DEFAULT 0)")
        self.conn.execute("CREATE TABLE IF NOT EXISTS feedback_state (chat_id INTEGER PRIMARY KEY, pending INTEGER NOT NULL DEFAULT 0)")
        self.conn.commit()

    def get_language(self, chat_id):
        self.conn.execute("INSERT OR IGNORE INTO users (chat_id) VALUES (?)", (chat_id,))
        self.conn.commit()
        return self.conn.execute("SELECT language FROM users WHERE chat_id=?", (chat_id,)).fetchone()[0]

    def set_language(self, chat_id, language):
        self.conn.execute("INSERT INTO users (chat_id, language) VALUES (?, ?) ON CONFLICT(chat_id) DO UPDATE SET language=excluded.language", (chat_id, language))
        self.conn.commit()

    def is_subscribed(self, chat_id):
        self.get_language(chat_id)
        return bool(self.conn.execute("SELECT subscribed FROM users WHERE chat_id=?", (chat_id,)).fetchone()[0])

    def set_subscribed(self, chat_id, subscribed):
        self.conn.execute("INSERT INTO users (chat_id, subscribed) VALUES (?, ?) ON CONFLICT(chat_id) DO UPDATE SET subscribed=excluded.subscribed", (chat_id, int(subscribed)))
        self.conn.commit()

    def subscribers(self):
        return self.conn.execute("SELECT chat_id, language FROM users WHERE subscribed=1").fetchall()

    def set_feedback_pending(self, chat_id, pending=True):
        self.conn.execute("INSERT INTO feedback_state(chat_id,pending) VALUES(?,?) ON CONFLICT(chat_id) DO UPDATE SET pending=excluded.pending", (chat_id, int(pending)))
        self.conn.commit()

    def is_feedback_pending(self, chat_id):
        row = self.conn.execute("SELECT pending FROM feedback_state WHERE chat_id=?", (chat_id,)).fetchone()
        return bool(row and row[0])

    def close(self):
        self.conn.close()
