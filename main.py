"""Your Wallet's One-Line Yelp Review of Your Spending.

Joke construction: the wallet reviews its owner like a disappointed
restaurant customer. It opens with a one-star rating and the fond-but-fed-up
verdict "Love him, would not be emptied again", then proves it with two
specifics only a wallet would know: a $14.99/mo meditation app opened only
to cancel it, and a $89 "emergency" air fryer bought at 2:13am. The sting
lands last: after funding all of that, the wallet's tip is lint and an
expired coupon. Warm, put-upon, and specific rather than generic: the
star rating gives the Yelp framing, the two purchases give the evidence,
and the lint tip is the punchline only a wallet could deliver.
"""

import os

ENTRY = (
    "★☆☆☆☆ Love him, would not be emptied again: I fund a $14.99/mo "
    "meditation app he opens only to cancel, plus a $89 'emergency' "
    "air fryer at 2:13am. My tip? Lint and an expired coupon."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, f"entry must be 1-199 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be only whitespace"
    print(ENTRY)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)


if __name__ == "__main__":
    main()
