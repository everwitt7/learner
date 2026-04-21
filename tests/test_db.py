from getmelearned.db import add_card, delete_card, get_card, list_cards, update_card


def test_add_and_get(conn):
    card_id = add_card(conn, "Capital of France", "Paris")
    card = get_card(conn, card_id)
    assert card["front"] == "Capital of France"
    assert card["back"] == "Paris"


def test_list_cards(conn):
    add_card(conn, "Q1", "A1")
    add_card(conn, "Q2", "A2")
    cards = list_cards(conn)
    assert len(cards) == 2


def test_update_card_front_only(conn):
    card_id = add_card(conn, "old front", "old back")
    update_card(conn, card_id, front="new front")
    card = get_card(conn, card_id)
    assert card["front"] == "new front"
    assert card["back"] == "old back"


def test_update_card_back_only(conn):
    card_id = add_card(conn, "old front", "old back")
    update_card(conn, card_id, back="new back")
    card = get_card(conn, card_id)
    assert card["front"] == "old front"
    assert card["back"] == "new back"


def test_update_nonexistent_card(conn):
    assert update_card(conn, 999, front="x") is False


def test_delete_card(conn):
    card_id = add_card(conn, "Q", "A")
    assert delete_card(conn, card_id) is True
    assert get_card(conn, card_id) is None


def test_delete_nonexistent_card(conn):
    assert delete_card(conn, 999) is False
