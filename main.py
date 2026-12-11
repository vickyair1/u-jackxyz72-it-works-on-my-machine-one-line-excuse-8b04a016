"""Deterministic entrypoint: write the one-line entry to /output/entry.txt."""

from pathlib import Path

TEXT = "It works on my machine — I demo from my second monitor, where error toasts render off-screen; the CEO's projector at 9:04 showed all forty."
OUTPUT_PATH = Path("/output/entry.txt")
EXPECTED_CHARS = 139


def write_entry(path: Path = OUTPUT_PATH) -> None:
    if len(TEXT) != EXPECTED_CHARS:
        raise ValueError(f"entry must be {EXPECTED_CHARS} chars, got {len(TEXT)}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEXT + "\n", encoding="utf-8", newline="\n")


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
