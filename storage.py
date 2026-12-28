import sqlite3


class Storage:
    def __init__(self, path: str):
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self.conn.execute(
            "CREATE TABLE IF NOT EXISTS users ("
            "chat_id INTEGER PRIMARY KEY, "
            "language TEXT NOT NULL DEFAULT 'be', "
            "subscribed INTEGER NOT NULL DEFAULT 0)"
        )
        self.conn.commit()

    def get_language(self, chat_id: int) -> str:
        self.conn.execute("INSERT OR IGNORE INTO users (chat_id) VALUES (?)", (chat_id,))
        self.conn.commit()
        row = self.conn.execute(
            "SELECT language FROM users WHERE chat_id = ?", (chat_id,)
        ).fetchone()
        return row[0]

    def set_language(self, chat_id: int, language: str) -> None:
        self.conn.execute(
            "INSERT INTO users (chat_id, language) VALUES (?, ?) "
            "ON CONFLICT(chat_id) DO UPDATE SET language = excluded.language",
            (chat_id, language),
        )
        self.conn.commit()

    def is_subscribed(self, chat_id: int) -> bool:
        self.get_language(chat_id)
        row = self.conn.execute(
            "SELECT subscribed FROM users WHERE chat_id = ?", (chat_id,)
        ).fetchone()
        return bool(row[0])

    def set_subscribed(self, chat_id: int, subscribed: bool) -> None:
        self.conn.execute(
            "INSERT INTO users (chat_id, subscribed) VALUES (?, ?) "
            "ON CONFLICT(chat_id) DO UPDATE SET subscribed = excluded.subscribed",
            (chat_id, int(subscribed)),
        )
        self.conn.commit()

    def subscribers(self) -> list[tuple[int, str]]:
        return self.conn.execute(
            "SELECT chat_id, language FROM users WHERE subscribed = 1"
        ).fetchall()

    def close(self) -> None:
        self.conn.close()
