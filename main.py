"""Write one fictional Christmas gift tag to /output/entry.txt.

The tag is a tiny confession: the cat admits it knocked over the
Christmas tree, the dog took the blame, and the gift itself (a ham)
is the apology. Keeping the gift reveal for the last sentence makes
the tag read as a complete micro-story in under 120 characters.
"""

import os

TAG = (
    "To: The dog. From: The cat. I knocked over the tree and you "
    "took the blame. This ham is my apology."
)


def main() -> None:
    assert 1 <= len(TAG) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TAG)


if __name__ == "__main__":
    main()
