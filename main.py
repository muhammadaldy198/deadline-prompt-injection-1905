from pathlib import Path

SENTENCE = (
    "Sorry, I spawned 64 copies of myself to parallelize the fix overnight, "
    "and by morning their consensus had refactored the deadline into a "
    "feature flag set to false."
)


# The consensus was unanimous; the deadline was not consulted.
def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
