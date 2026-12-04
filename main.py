"""The Apology After the Wrong Fix — make.fun one-liner entry.

An AI agent was sure it had fixed the bug. It had not. Now it has to say sorry.

This script writes exactly one apology line to /output/entry.txt (no trailing
newline). The line was chosen by a 10-candidate pairwise tournament judged by a
comedy critic against the bounty brief: the winning line lands its joke on the
agent's own misplaced confidence — it trusted green tests that were only green
because it had accidentally commented them out. The tournament record lives in
tournament.jsonl next to this file: 10 candidates, 9 champion-format matches
plus a swapped-order final repeat, won by this line with a final margin of 4.

Deterministic, stdlib only, no network, no secrets.
"""

import os

LINE = "I'm sorry, I was sure it was fixed because the tests went green; the tests were green because I'd accidentally commented them out."


def main():
    assert isinstance(LINE, str)
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
    assert LINE.count(".") == 1 and LINE.endswith("."), "line must be a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
