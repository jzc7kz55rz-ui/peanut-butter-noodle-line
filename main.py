"""Write the instant-noodle upgrade sentence for the chef judge.

One spoon of peanut butter is the whole restaurant trick.
"""

from pathlib import Path

# Ten seconds, one spoon, and a completely different bowl of noodles.
UPGRADE = (
    "Whisk a spoon of peanut butter into the hot broth: it turns thin and "
    "salty into silky, nutty, restaurant-rich in ten seconds."
)
BOUNDARY = 180


def tasted_upgrade() -> str:
    """Make sure the sentence is neither empty nor overlong."""
    sentence = UPGRADE.strip()
    assert 0 < len(sentence) <= BOUNDARY
    return sentence


def bowl_it() -> None:
    """Pour the sentence into the file the judges will read."""
    bowl = Path("/output/entry.txt")
    try:
        bowl.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        bowl = Path("entry.txt")
    bowl.write_text(tasted_upgrade(), encoding="utf-8")


if __name__ == "__main__":
    bowl_it()
