from unittest.mock import patch

from getmelearned.cli import main
from getmelearned.db import add_card, connect


def _mock_connect(db_path):
    def factory():
        return connect(db_path)
    return factory


def test_add_card(tmp_path, capsys):
    with patch("getmelearned.cli.connect", return_value=connect(tmp_path / "test.db")):
        main(["add", "Capital of France", "Paris"])
    captured = capsys.readouterr()
    assert "Added card 1" in captured.out


def test_list_cards(tmp_path, capsys):
    db_path = tmp_path / "test.db"
    conn = connect(db_path)
    add_card(conn, "Q1", "A1")
    conn.close()

    with patch("getmelearned.cli.connect", return_value=connect(db_path)):
        main(["list"])
    captured = capsys.readouterr()
    assert "Q1" in captured.out
    assert "A1" in captured.out


def test_delete_card(tmp_path, capsys):
    db_path = tmp_path / "test.db"
    conn = connect(db_path)
    add_card(conn, "Q1", "A1")
    conn.close()

    with patch("getmelearned.cli.connect", return_value=connect(db_path)):
        main(["delete", "1"])
    captured = capsys.readouterr()
    assert "Deleted card 1" in captured.out


def test_update_card(tmp_path, capsys):
    db_path = tmp_path / "test.db"
    conn = connect(db_path)
    add_card(conn, "old", "old")
    conn.close()

    with patch("getmelearned.cli.connect", return_value=connect(db_path)):
        main(["update", "1", "--front", "new"])
    captured = capsys.readouterr()
    assert "Updated card 1" in captured.out
