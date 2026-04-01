#!/usr/bin/env python3
import base64
import os
import sys
from pathlib import Path

ASSETS_DIR = Path("assets")
OUTPUT_DIR = Path("bases")

IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".svg", ".ico"}

MIME_TYPES = {
    ".png":  "image/png",
    ".jpg":  "image/jpeg",
    ".jpeg": "image/jpeg",
    ".gif":  "image/gif",
    ".webp": "image/webp",
    ".bmp":  "image/bmp",
    ".svg":  "image/svg+xml",
    ".ico":  "image/x-icon",
}

def convert_image(image_path: Path, output_dir: Path) -> None:
    ext = image_path.suffix.lower()
    mime = MIME_TYPES.get(ext, "image/png")

    with open(image_path, "rb") as f:
        raw = f.read()

    b64 = base64.b64encode(raw).decode("ascii")
    data_uri = f"data:{mime};base64,{b64}"

    out_file = output_dir / (image_path.stem + ".txt")
    out_file.write_text(data_uri, encoding="ascii")
    print(f"  {image_path.name} -> {out_file.name}  ({len(data_uri)} chars)")

def main() -> None:
    if not ASSETS_DIR.is_dir():
        print(f"Error: source folder '{ASSETS_DIR}' not found.", file=sys.stderr)
        sys.exit(1)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    images = sorted(
        p for p in ASSETS_DIR.iterdir()
        if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS
    )

    if not images:
        print(f"No supported image files found in '{ASSETS_DIR}'.")
        return

    print(f"Found {len(images)} image(s). Converting...")
    for img in images:
        convert_image(img, OUTPUT_DIR)

    print(f"\nDone. {len(images)} file(s) written to '{OUTPUT_DIR}/'.")

if __name__ == "__main__":
    main()