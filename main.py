"""Write the one-line excuse entry to disk, byte-exact, no trailing newline."""

import os
import sys
from pathlib import Path

ENTRY = (
    "It works on my machine because Priya flipped "
    "FEATURE_FLAG_NEW_BILLING=true in my .env at 02:58 and updated "
    "the runbook only in her dreams."
)


def resolve_output_path() -> Path:
    """Resolve output path by priority: env dir, env path, CLI arg, /output."""
    # Earlier sources win so the harness can override the CLI default.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"

    output_path = os.environ.get("OUTPUT_PATH")
    if output_path:
        return Path(output_path)

    if len(sys.argv) > 1:
        cli_path = Path(sys.argv[1])
        if cli_path.is_dir():
            return cli_path / "entry.txt"
        return cli_path

    return Path("/output/entry.txt")


def main() -> int:
    path = resolve_output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # Raw UTF-8 bytes: exactly the entry line, no trailing newline added.
    path.write_bytes(ENTRY.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
