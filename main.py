"""Validate and copy the houseplant excuse for the make.fun bounty."""

from pathlib import Path
import os
import shutil


def main():
    entry_path = Path(__file__).with_name("entry.txt")
    entry = entry_path.read_text(encoding="utf-8")
    text = entry.rstrip("\n")
    if text.count("\n") or len(text) > 160:
        raise SystemExit("Please keep entry.txt to one line of at most 160 characters.")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(entry_path, output_dir / "entry.txt")
    print(len(text))


if __name__ == "__main__":
    main()
