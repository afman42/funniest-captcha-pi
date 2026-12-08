#!/usr/bin/env python3
import os
from pathlib import Path

ENTRY_TEXT = "Please select every square containing a traffic light. No rush — I'll just be here, quietly deciding if you're a person or a very committed toaster."


def write_entry():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
