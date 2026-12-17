"""Final boarding call from the smart fridge.

The fridge borrows an airport announcement for the family group chat:
the fourth 2 AM opening gets a boarding call, and the barefoot
passenger standing in the cold glow still has not picked anything.
The last word is the punchline, so nothing follows it.
"""

import hashlib
import os

LINE = (
    "Family, final boarding call: fourth 2 AM opening, and the "
    "barefoot passenger in my cold glow still hasn't picked a snack, "
    "a drink, or a reason."
)

# Pinned so a stray edit to the line fails loudly instead of shipping
# a different joke than the one that was judged-ready: 143 bytes,
# inside the 180-character gate, no trailing newline.
EXPECTED_BYTES = 143
EXPECTED_SHA256 = (
    "765447716785467f841356011223b56f5182749d2e981d4ce9d7a46405c9896f"
)


def main() -> None:
    data = LINE.encode("utf-8")
    assert len(data) == EXPECTED_BYTES, len(data)
    assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as fh:
        fh.write(data)


if __name__ == "__main__":
    main()
