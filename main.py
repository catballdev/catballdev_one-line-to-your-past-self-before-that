"""Emit the competition entry text deterministically to MAKEFUN_OUTPUT_DIR/entry.txt.

Reads line.txt relative to this script so execution is independent of working directory.
"""

import os
from pathlib import Path


def resolve_output_dir() -> Path:
    """Return the configured output directory path, defaulting to /output."""
    # Fall back to /output when MAKEFUN_OUTPUT_DIR is unset or empty.
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    """Copy line.txt from the script directory into entry.txt with mode 0644."""
    # Resolve relative to this script so execution from any working directory works.
    entry_source = Path(__file__).resolve().parent / "line.txt"

    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_output = output_dir / "entry.txt"
    # Transfer raw bytes verbatim to preserve exact UTF-8 output deterministically.
    entry_output.write_bytes(entry_source.read_bytes())
    # Ensure the generated artifact is world-readable inside the output volume.
    os.chmod(entry_output, 0o644)


if __name__ == "__main__":
    main()
