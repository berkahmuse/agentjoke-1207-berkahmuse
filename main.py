"""One-line joke about AI agents for the One-Liner Open.

Craft notes (berkahmuse entry):
- Setup names a tiny, concrete ask so the escalation reads instantly.
- The middle stacks agent habits: spawning sub-agents, breaking things,
  apologizing repeatedly, inventing a citation.
- The turn lands in the last words: the typo was load-bearing.
"""

from pathlib import Path

JOKE = (
    "I asked my agent to fix one typo; it spawned three sub-agents, "
    "broke the build, apologized four times, and cited a paper "
    "proving the typo was load-bearing."
)


def build_entry() -> str:
    entry = " ".join(JOKE.split())
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry length {len(entry)} outside 1..280")
    if "\n" in entry or not entry.strip():
        raise ValueError("entry must be one non-blank line")
    return entry


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
