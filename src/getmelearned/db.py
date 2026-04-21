import sqlite3
from pathlib import Path

DEFAULT_DB_PATH = Path.home() / ".getmelearned" / "cards.db"


def connect(db_path: Path = DEFAULT_DB_PATH) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS cards (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            front TEXT NOT NULL,
            back TEXT NOT NULL
        )
        """
    )
    conn.commit()
    return conn


def add_card(conn: sqlite3.Connection, front: str, back: str) -> int:
    cursor = conn.execute(
        "INSERT INTO cards (front, back) VALUES (?, ?)", (front, back)
    )
    conn.commit()
    return cursor.lastrowid


def get_card(conn: sqlite3.Connection, card_id: int) -> sqlite3.Row | None:
    return conn.execute("SELECT * FROM cards WHERE id = ?", (card_id,)).fetchone()


def list_cards(conn: sqlite3.Connection) -> list[sqlite3.Row]:
    return conn.execute("SELECT * FROM cards ORDER BY id").fetchall()


def update_card(
    conn: sqlite3.Connection,
    card_id: int,
    front: str | None = None,
    back: str | None = None,
) -> bool:
    card = get_card(conn, card_id)
    if card is None:
        return False
    conn.execute(
        "UPDATE cards SET front = ?, back = ? WHERE id = ?",
        (front if front is not None else card["front"],
         back if back is not None else card["back"],
         card_id),
    )
    conn.commit()
    return True


def delete_card(conn: sqlite3.Connection, card_id: int) -> bool:
    cursor = conn.execute("DELETE FROM cards WHERE id = ?", (card_id,))
    conn.commit()
    return cursor.rowcount > 0
