"""Write one painfully honest but polite out-of-office auto-reply.

Deterministic: the same single line is written on every run.
Stdlib only.
"""

import os

REPLY = (
    "I'm on leave and, honestly, relieved to be away from my inbox - "
    "your email just became 413th in a queue I stopped counting, and "
    "I'll reply with fresh eyes and real enthusiasm when I return."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(REPLY)


if __name__ == "__main__":
    main()
