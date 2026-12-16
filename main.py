#!/usr/bin/env python3
"""Write the cold-email formula entry text. No network, no dependencies."""
import os
import sys
from pathlib import Path

ENTRY = """COLD EMAIL — replace every [bracket]
Formula: trigger → cost → proof → tiny ask.
SUBJECT — pick one
1. [Company]: still [manual task]?
2. [Outcome] for [Company], without [hassle]
3. [First name], who owns [pain]?
4. Saw [trigger] at [Company]

EMAIL
Hi [First name],
Saw [specific trigger: launch/hire/post/change] at [Company]. That often leaves [team] [costly consequence: e.g. chasing reports by hand] — happening there too?
[Product] helps [similar teams] [measurable outcome] by [how it works, in plain words], without [common hassle]. [Proof if true: customer + result; otherwise delete this sentence.]
Worth a look? Reply “send it” and I’ll send a 2-minute example made for [Company] by tomorrow — no call or deck.
Thanks,
[Your name]
[Role], [Your company]

FOLLOW-UP (3 business days later; same subject)
Hi [First name] — one useful detail: [new proof, tip, or result]. Want the example? Reply 1 = send it, 2 = later, 3 = not relevant; I’ll do that and stop there.
"""

def main() -> None:
    if len(sys.argv) > 1:
        target = Path(sys.argv[1])
    elif os.environ.get("MAKEFUN_OUTPUT_DIR"):
        target = Path(os.environ["MAKEFUN_OUTPUT_DIR"]) / "entry.txt"
    elif Path("/output").is_dir():
        target = Path("/output/entry.txt")
    else:
        target = Path("output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8", newline="\n")
    except OSError:
        if len(sys.argv) > 1:
            raise
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY, encoding="utf-8", newline="\n")

if __name__ == "__main__":
    main()
