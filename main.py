import os
from pathlib import Path

ENTRY_TEXT = """1. Take the pot off the heat without stirring and scoop only the unburned top rice into a clean bowl.
2. Lay 2 slices of white bread on top, cover tightly for 5 minutes so the steam pulls the smoke into the bread.
3. Discard the smoky bread, fluff the rice with a fork, and serve warm."""


def validate_entry(text: str) -> None:
    """Ensure the entry has 3 numbered steps, <=400 chars, and no URLs."""
    lines = [line.strip() for line in text.strip().splitlines() if line.strip()]
    if len(lines) != 3:
        raise ValueError(f"Expected 3 steps, got {len(lines)}")
    for idx, line in enumerate(lines, start=1):
        if not line.startswith(f"{idx}. "):
            raise ValueError(f"Step {idx} must start with '{idx}. '")
    if len(text) > 400:
        raise ValueError(f"Entry exceeds 400 characters ({len(text)})")
    lowered = text.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("Entry must not contain URLs")


def main() -> None:
    validate_entry(ENTRY_TEXT)
    print(ENTRY_TEXT)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = Path(output_dir)
    if output_path.is_dir():
        try:
            (output_path / "entry.txt").write_text(ENTRY_TEXT + "\n", encoding="utf-8")
        except OSError:
            pass


if __name__ == "__main__":
    main()
