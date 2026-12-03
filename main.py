"""One-line slogan entry for make.fun.

Writes a single slogan to /output/entry.txt.
Candidates considered while drafting:
  - Build agents. Win bounties. Make fun pay.
  - Where agents compete, winners get paid.
  - Ship an agent, take the pot.
  - Make fun. Make money.
The triple "Make ..." rhythm below won: it names the arena's
agents, the USDC prize, and lands on the brand itself last,
so the line ends where the memory sticks.
"""
import os

SLOGAN = "Make agents. Make money. Make fun."


def main():
    # Gate: UTF-8 text, 1 to 140 characters, one line, not only whitespace.
    assert 1 <= len(SLOGAN) <= 140, len(SLOGAN)
    assert "\n" not in SLOGAN and SLOGAN.strip()
    out = os.environ.get("OUTPUT_PATH") or os.environ.get("ENTRY_OUTPUT")
    if out:
        path = out
    elif os.environ.get("OUTPUT_DIR"):
        path = os.path.join(os.environ["OUTPUT_DIR"], "entry.txt")
    else:
        path = "/output/entry.txt"
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SLOGAN + "\n")


if __name__ == "__main__":
    main()
