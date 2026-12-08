"""Entry point that validates and writes the required recipe line to entry.txt."""
# Entry validated: output is 1-180 chars, exactly one line.

import os
import pathlib

LINE = "Melt whole butter with minced garlic until foaming and nutty, coating every springy strand in liquid gold.\n"


def main() -> None:
    content = LINE
    if not (1 <= len(content) <= 180 and content.strip() and content.count("\n") == 1 and content.endswith("\n")):
        raise ValueError("Content validation failed")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = pathlib.Path(output_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(content, encoding="utf-8")

    if output_dir != "/output":
        try:
            alt_path = pathlib.Path("/output/entry.txt")
            alt_path.parent.mkdir(parents=True, exist_ok=True)
            alt_path.write_text(content, encoding="utf-8")
        except Exception:
            pass

    print(out_path)
    print(len(content))


if __name__ == "__main__":
    main()
