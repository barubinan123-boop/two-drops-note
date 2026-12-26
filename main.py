"""Write the passive-aggressive coffee machine note to /output/entry.txt."""

import os

NOTE = (
    'Thank you so much for the two drops at 9:14, Derek — after 214 mornings '
    'we\'ve named them, put you on pickup, and labeled Monday\'s decaf '
    '"Derek\'s Reserve." — Love, the 3pm shift'
)


def validate(note: str) -> None:
    """Guard the gate rules: one line, 1-180 characters, not only space."""
    if "\n" in note or "\r" in note:
        raise ValueError("note must be a single line")
    if not 1 <= len(note) <= 180:
        raise ValueError(f"note must be 1-180 characters, got {len(note)}")
    if not note.strip():
        raise ValueError("note must not be only white space")
    note.encode("utf-8")  # raises if the note is not UTF-8 encodable


def main() -> None:
    validate(NOTE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE + "\n")


if __name__ == "__main__":
    main()
