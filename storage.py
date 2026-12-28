import sqlite3
from datetime import datetime, timezone


class Storage:
    def __init__(self, path: str):
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self.conn.execute(
            "CREATE TABLE IF NOT EXISTS users (chat_id INTEGER PRIMARY KEY, language TEXT NOT NULL DEFAULT 'be', subscribed INTEGER NOT NULL DEFAULT 0)"
        )
        self.conn.execute(
            "CREATE TABLE IF NOT EXISTS feedback_state (chat_id INTEGER PRIMARY KEY, pending INTEGER NOT NULL DEFAULT 0, mode TEXT NOT NULL DEFAULT 'librarian')"
        )
        # Migrate databases created by earlier bot versions.
        columns = {row[1] for row in self.conn.execute("PRAGMA table_info(feedback_state)")}
        if "mode" not in columns:
            self.conn.execute(
                "ALTER TABLE feedback_state ADD COLUMN mode TEXT NOT NULL DEFAULT 'librarian'"
            )
        self.conn.execute(
            """CREATE TABLE IF NOT EXISTS reviews (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                chat_id INTEGER NOT NULL,
                username TEXT,
                display_name TEXT,
                message TEXT NOT NULL,
                created_at TEXT NOT NULL,
                is_read INTEGER NOT NULL DEFAULT 0
            )"""
        )
        self.conn.execute(
            """CREATE TABLE IF NOT EXISTS update_subscriptions (
                chat_id INTEGER NOT NULL,
                kind TEXT NOT NULL,
                last_url TEXT NOT NULL DEFAULT '',
                PRIMARY KEY (chat_id, kind)
            )"""
        )
        self.conn.commit()

    def get_language(self, chat_id):
        self.conn.execute("INSERT OR IGNORE INTO users (chat_id) VALUES (?)", (chat_id,))
        self.conn.commit()
        return self.conn.execute(
            "SELECT language FROM users WHERE chat_id=?", (chat_id,)
        ).fetchone()[0]

    def set_language(self, chat_id, language):
        self.conn.execute(
            "INSERT INTO users (chat_id, language) VALUES (?, ?) "
            "ON CONFLICT(chat_id) DO UPDATE SET language=excluded.language",
            (chat_id, language),
        )
        self.conn.commit()

    def is_subscribed(self, chat_id):
        self.get_language(chat_id)
        return bool(
            self.conn.execute(
                "SELECT subscribed FROM users WHERE chat_id=?", (chat_id,)
            ).fetchone()[0]
        )

    def set_subscribed(self, chat_id, subscribed):
        self.conn.execute(
            "INSERT INTO users (chat_id, subscribed) VALUES (?, ?) "
            "ON CONFLICT(chat_id) DO UPDATE SET subscribed=excluded.subscribed",
            (chat_id, int(subscribed)),
        )
        self.conn.commit()

    def subscribers(self):
        return self.conn.execute(
            "SELECT chat_id, language FROM users WHERE subscribed=1"
        ).fetchall()

    def set_update_subscription(self, chat_id, kind, enabled, last_url=""):
        if kind not in ("news", "events"):
            raise ValueError("Unsupported update subscription kind")
        if enabled:
            self.get_language(chat_id)
            self.conn.execute(
                "INSERT INTO update_subscriptions(chat_id, kind, last_url) VALUES(?,?,?) "
                "ON CONFLICT(chat_id, kind) DO UPDATE SET last_url=excluded.last_url",
                (chat_id, kind, last_url),
            )
        else:
            self.conn.execute(
                "DELETE FROM update_subscriptions WHERE chat_id=? AND kind=?",
                (chat_id, kind),
            )
        self.conn.commit()

    def is_update_subscribed(self, chat_id, kind):
        row = self.conn.execute(
            "SELECT 1 FROM update_subscriptions WHERE chat_id=? AND kind=?",
            (chat_id, kind),
        ).fetchone()
        return bool(row)

    def update_subscribers(self, kind):
        if kind not in ("news", "events"):
            raise ValueError("Unsupported update subscription kind")
        return self.conn.execute(
            "SELECT s.chat_id, u.language, s.last_url "
            "FROM update_subscriptions s JOIN users u ON u.chat_id=s.chat_id "
            "WHERE s.kind=? ORDER BY s.chat_id",
            (kind,),
        ).fetchall()

    def set_last_update_url(self, chat_id, kind, url):
        self.conn.execute(
            "UPDATE update_subscriptions SET last_url=? WHERE chat_id=? AND kind=?",
            (url, chat_id, kind),
        )
        self.conn.commit()

    def remove_update_subscriber(self, chat_id, kind):
        self.set_update_subscription(chat_id, kind, False)

    def set_feedback_pending(self, chat_id, pending=True, mode="librarian"):
        self.conn.execute(
            "INSERT INTO feedback_state(chat_id,pending,mode) VALUES(?,?,?) "
            "ON CONFLICT(chat_id) DO UPDATE SET pending=excluded.pending, mode=excluded.mode",
            (chat_id, int(pending), mode),
        )
        self.conn.commit()

    def is_feedback_pending(self, chat_id):
        row = self.conn.execute(
            "SELECT pending FROM feedback_state WHERE chat_id=?", (chat_id,)
        ).fetchone()
        return bool(row and row[0])

    def get_feedback_mode(self, chat_id):
        row = self.conn.execute(
            "SELECT mode FROM feedback_state WHERE chat_id=? AND pending=1",
            (chat_id,),
        ).fetchone()
        return row[0] if row else None

    def add_review(self, chat_id, username, display_name, message):
        cursor = self.conn.execute(
            "INSERT INTO reviews(chat_id,username,display_name,message,created_at) "
            "VALUES(?,?,?,?,?)",
            (
                chat_id,
                username,
                display_name,
                message,
                datetime.now(timezone.utc).isoformat(timespec="seconds"),
            ),
        )
        self.conn.commit()
        return cursor.lastrowid

    def list_reviews(self, limit=20, unread_only=False):
        where = "WHERE is_read=0" if unread_only else ""
        return self.conn.execute(
            f"SELECT id,chat_id,username,display_name,message,created_at,is_read "
            f"FROM reviews {where} ORDER BY id DESC LIMIT ?",
            (limit,),
        ).fetchall()

    def mark_review_read(self, review_id):
        self.conn.execute("UPDATE reviews SET is_read=1 WHERE id=?", (review_id,))
        self.conn.commit()

    def close(self):
        self.conn.close()
