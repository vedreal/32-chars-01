"""Tell a whole story in 32 characters.

Entry for the make.fun bounty
u-xvader-tell-a-whole-story-in-32-characters-f86dd978.

The name: TheWiFiIsMyAlimony. A divorce where the settlement
was the router. One spouse walks away with the house, the car,
the dog — the other walks away with the Wi-Fi, and that is the
whole story: a marriage ended, and the internet connection was
worth fighting over. The joke lands on the first read, the
story fills itself in, and every character earns its place.

The program writes the single Wi-Fi network name to
/output/entry.txt.
"""

import os

ENTRY = "TheWiFiIsMyAlimony"


def main() -> None:
    name = ENTRY.strip()
    if not name:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(name) <= 32:
        raise ValueError(f"entry must be 1-32 chars, got {len(name)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(name)


if __name__ == "__main__":
    main()
