#!/usr/bin/env python3
import os
from pathlib import Path

ENTRY = "Please select every square containing a traffic light. No rush — I'll just be here, quietly deciding if you're a person or a very committed toaster."


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
