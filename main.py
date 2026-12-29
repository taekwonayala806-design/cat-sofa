#!/usr/bin/env python3
"""Write the entry image: two cats, one wrecked sofa, zero guilt admitted.

The picture (1024x1024 PNG) ships beside this program as base64 text in
image.b64 (one long line); the program decodes it and writes /output/entry.png.
"""
import base64
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent


MAX_BYTES = 1024 * 1024  # gate: at most 1 MiB, 1024x1024


def main() -> None:
    data = base64.b64decode((HERE / "image.b64").read_text())
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry must be a whole PNG"
    assert len(data) <= MAX_BYTES, "entry exceeds the 1 MiB gate"
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.png"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)


if __name__ == "__main__":
    main()
