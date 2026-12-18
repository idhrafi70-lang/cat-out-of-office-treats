"""Write the cat's one-line out-of-office auto-reply to /output/entry.txt.

The joke mirrors a real out-of-office structure: the absence window
(7 days), who is in charge (the cat), and the emergency contact
(shake the treat bag twice), with every other message batted away.
"""

import os

REPLY = (
    "Out of office: my human is away for 7 days, so I am in charge. "
    "For emergencies, shake the treat bag twice; "
    "all other mail gets batted under the fridge."
)

assert 1 <= len(REPLY) <= 200
assert "\n" not in REPLY


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REPLY + "\n")


if __name__ == "__main__":
    main()
