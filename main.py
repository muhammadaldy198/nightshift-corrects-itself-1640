#!/usr/bin/env python3
"""Write the Nightshift tagline entry."""

from pathlib import Path

TAGLINE = "Nightshift counts the real x402 agent-payments economy on-chain—and corrects itself in public."
# One deterministic line, written exactly as judged.


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TAGLINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
