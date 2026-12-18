#!/usr/bin/env python3
"""Convert an image to webp in assets/images/micro-blog and print an <img> tag for micro-blog.md.

Usage: add-microblog-image.py <image> [YYYY-MM-DD]
The date defaults to the date in a macOS screenshot name ("Screenshot 2026-12-17 at ...") or today.
"""
import datetime
import re
import subprocess
import sys
from pathlib import Path


def main() -> None:
    if len(sys.argv) not in (2, 3):
        sys.exit("usage: add-microblog-image.py <image> [YYYY-MM-DD]")
    src = Path(sys.argv[1]).expanduser()
    if not src.is_file():
        sys.exit(f"No such file: {src}")

    if len(sys.argv) == 3:
        date = sys.argv[2]
    elif match := re.search(r"\d{4}-\d{2}-\d{2}", src.name):
        date = match.group()
    else:
        date = datetime.date.today().isoformat()

    images_dir = Path(__file__).resolve().parents[3] / "assets/images/micro-blog"
    name, n = date, 2
    while (images_dir / f"{name}.webp").exists():
        name, n = f"{date}-{n}", n + 1
    out = images_dir / f"{name}.webp"

    subprocess.run(["magick", "-quiet", str(src), "-quality", "85", str(out)], check=True)

    size = subprocess.run(["magick", "identify", "-format", "%wx%h", str(out)],
                          check=True, capture_output=True, text=True).stdout
    print(f"Created {out} ({size}, {out.stat().st_size // 1024}K)")
    print(f'<img src="../assets/images/micro-blog/{name}.webp"/>')


if __name__ == "__main__":
    main()
