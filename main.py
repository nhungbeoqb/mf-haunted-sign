#!/usr/bin/env python3
"""Funniest Sign on a Haunted Server Room Door.

Writes one funny line for the door of a haunted server room to
/output/entry.txt. The sign is written by the ghost himself: Kevin, who
died in Rack 7 in 2019 and now haunts it as a beep. The joke lands in one
line from the collision of IT life (filing tickets about a beeping rack)
and the supernatural (the beeping rack IS the ghost, and he is tired of
the tickets). Deterministic: no randomness, no time, no network.
"""

import os

LINE = (
    "I AM KEVIN. I DIED IN RACK 7 IN 2019. THE BEEPING IS ME. "
    "STOP FILING TICKETS ABOUT IT."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, f"line must be 1-120 chars, got {len(LINE)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
