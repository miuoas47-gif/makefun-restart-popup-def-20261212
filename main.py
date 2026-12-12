#!/usr/bin/env python3
"""Print the one honest restart-required popup this program exists for."""

import os

# The joke is the contradiction: the fix for nagging can only be
# installed by obeying the nag, right now, on pain of more nagging.
POPUP = (
    "Good news: 'Remind me tomorrow' finally means tomorrow. "
    "Restart now to install it, or we'll remind you again in 15 minutes."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    try:
        os.chmod("/output", 0o755)
    except OSError:
        pass
    try:
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(POPUP + "\n")
    except OSError:
        pass
    print(POPUP)


if __name__ == "__main__":
    main()
