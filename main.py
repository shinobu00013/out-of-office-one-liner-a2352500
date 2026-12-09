"""A pocket-sized script that leaves one friendly away message behind.

It pieces the sentence together from a few short fragments,
gives the result a quick size check, and then tucks it away
in the spot the contest looks for the finished entry.
"""

from pathlib import Path


def build_note():
    """Join the three sentence fragments into the finished line."""
    first_bit = "Out until Thursday — somewhere with "
    second_bit = "no signal and very good soup. "
    third_bit = "I'll answer when I'm back, probably sunburned."
    return first_bit + second_bit + third_bit


def save_note(message):
    """Check the length, then store the message on disk."""
    characters = len(message)
    too_short = characters < 1
    too_long = characters > 120
    if too_short or too_long:
        raise ValueError("away note must stay between 1 and 120 characters")
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(message, encoding="utf-8")
    return characters


def main():
    """Put the note together and write it out."""
    finished = build_note()
    total = save_note(finished)
    print(f"wrote {total} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
