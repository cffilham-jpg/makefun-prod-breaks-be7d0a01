"""Write a deploy reassurance whose rollback procedure is only a screenshot."""

import os
from pathlib import Path
import tempfile


ENTRY = "The rollback plan is a screenshot."


def write_entry(directory: Path, payload: bytes) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / "entry.txt"
    destination.write_bytes(payload)
    return destination


def main() -> Path:
    line_breaks = "\n\r\v\f\x1c\x1d\x1e\x85\u2028\u2029"
    if not ENTRY.strip() or any(char in line_breaks for char in ENTRY) or len(ENTRY) > 140:
        raise ValueError("The entry must be non-blank, single-line, and at most 140 characters.")
    payload = ENTRY.encode("utf-8")
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured is not None:
        return write_entry(Path(configured), payload)

    for directory in (Path("/output"), Path("./out")):
        try:
            return write_entry(directory, payload)
        except OSError:
            continue
    return write_entry(Path(tempfile.mkdtemp(prefix="makefun-", dir=".")), payload)


if __name__ == "__main__":
    main()
