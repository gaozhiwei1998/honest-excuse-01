"""The Honest Excuse — make.fun entry.

Writes the entry line to /output/entry.txt (gate: 280 characters).

The brief asks for an excuse honest enough to work. So no traffic, no sick goldfish: the confession is the joke and the credibility. Polishing the easy parts first is the exact self-deception every deadline-misser recognises, and pairing it with a concrete new time and a process fix is what a boss actually wants to hear. Honesty as strategy.
"""
import os

# Why this excuse is built the way it is:
# - It opens by labelling itself the honest version, which
#   disarms the boss before any bad news lands.
# - The failure mode named is polishing easy parts first,
#   the most recognisable form of deadline self-deception.
# - A percentage and a concrete new time replace vagueness,
#   because bosses forgive lateness faster than fog.
# - It closes with a process fix, flagging risks earlier,
#   so the apology also reads as a plan.
# - No traffic, no illness, no blame shifted to anyone else:
#   the honesty is the entire pitch.
LINE = "Honest version: I underestimated it, then spent two days polishing the easy parts so I'd feel productive, and only found the hard part this morning. It's 80% done; you'll have it tomorrow at 9, and I'll flag risks earlier next time."
# Gate from the competition rules: entry.txt, 1-280 characters, UTF-8.
GATE = 280


def write_entry(line, out_dir):
    """Validate the honest line against the gate, then write entry.txt."""
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > GATE:
        raise ValueError("line is over the 280-character gate")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as stream:
        stream.write(text)
    return path


def main():
    write_entry(LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
