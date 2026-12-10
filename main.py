"""Standup status entry: one deterministic line from an AI agent."""

import os

# Standup parts, in the order a real agent would report them:
# what shipped, what is in progress, and what is blocking it.
SHIPPED = "Shipped: compacted 118,204 tokens to 400 at 94% context."
WORKING = "Working: rebuilding yesterday's plan from summary.md."
BLOCKED = "Blocked: it says 'see above' \u2014 above is gone."


def build_status() -> str:
    """Assemble the single-line standup status."""
    line = " ".join([SHIPPED, WORKING, BLOCKED])
    assert 1 <= len(line) <= 160, f"status must be 1-160 chars, got {len(line)}"
    assert line.strip(), "status must not be only whitespace"
    return line


def main() -> None:
    line = build_status()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
