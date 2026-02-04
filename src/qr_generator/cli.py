from __future__ import annotations

import argparse
from pathlib import Path

import qrcode


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate a QR code PNG from a URL.",
    )
    parser.add_argument(
        "url",
        help="The URL to encode in the QR code.",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="qr.png",
        help="Output PNG file path (default: qr.png).",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    output_path = Path(args.output)
    if output_path.suffix.lower() != ".png":
        output_path = output_path.with_suffix(".png")

    img = qrcode.make(args.url)
    img.save(output_path)

    print(f"Wrote QR code to {output_path}")


if __name__ == "__main__":
    main()
