import argparse
import sys

from getmelearned.db import add_card, connect, delete_card, list_cards, update_card


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="GetMeLearned — flashcard manager")
    sub = parser.add_subparsers(dest="command")

    add_p = sub.add_parser("add", help="Add a new card")
    add_p.add_argument("front", help="Front of the card")
    add_p.add_argument("back", help="Back of the card")

    ls_p = sub.add_parser("list", help="List all cards")

    up_p = sub.add_parser("update", help="Update a card")
    up_p.add_argument("id", type=int, help="Card ID")
    up_p.add_argument("--front", help="New front text")
    up_p.add_argument("--back", help="New back text")

    rm_p = sub.add_parser("delete", help="Delete a card")
    rm_p.add_argument("id", type=int, help="Card ID")

    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        sys.exit(1)

    conn = connect()

    if args.command == "add":
        card_id = add_card(conn, args.front, args.back)
        print(f"Added card {card_id}")

    elif args.command == "list":
        cards = list_cards(conn)
        if not cards:
            print("No cards yet.")
        for card in cards:
            print(f"  [{card['id']}] {card['front']} → {card['back']}")

    elif args.command == "update":
        if args.front is None and args.back is None:
            print("Provide --front and/or --back to update.", file=sys.stderr)
            sys.exit(1)
        if update_card(conn, args.id, front=args.front, back=args.back):
            print(f"Updated card {args.id}")
        else:
            print(f"Card {args.id} not found.", file=sys.stderr)
            sys.exit(1)

    elif args.command == "delete":
        if delete_card(conn, args.id):
            print(f"Deleted card {args.id}")
        else:
            print(f"Card {args.id} not found.", file=sys.stderr)
            sys.exit(1)

    conn.close()
