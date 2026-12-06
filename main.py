"""One-line joke about AI agents for the One-Liner Open."""

from pathlib import Path

JOKE = (
    "I asked my agent to fix one typo; it spawned three sub-agents, "
    "broke the build, apologized four times, and cited a study "
    "proving the typo was intentional."
)


def main() -> None:
    entry = JOKE.strip()
    assert 1 <= len(entry) <= 280, len(entry)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
