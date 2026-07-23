#!/usr/bin/env python3
"""Key a chroma-green plate locally and export separated transparent components."""

from __future__ import annotations

import argparse
import json
from array import array
from collections import deque
from pathlib import Path

from PIL import Image


def parse_color(value: str) -> tuple[int, int, int]:
    try:
        parts = tuple(int(part.strip()) for part in value.split(","))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("--key-color must be R,G,B") from exc
    if len(parts) != 3 or any(not 0 <= part <= 255 for part in parts):
        raise argparse.ArgumentTypeError("--key-color must be R,G,B values from 0 to 255")
    return parts


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Remove a flat green background locally and split disconnected elements into PNG layers."
    )
    parser.add_argument("input", type=Path, help="multi-element chroma-green PNG/JPEG/WebP")
    parser.add_argument("output_dir", type=Path, help="directory for component-01.png etc.")
    parser.add_argument("--key-color", type=parse_color, default=(0, 255, 0), help="R,G,B (default: 0,255,0)")
    parser.add_argument("--tolerance", type=int, default=95, help="RGB distance treated as green (default: 95)")
    parser.add_argument("--min-area", type=int, default=250, help="ignore smaller components (default: 250 px)")
    parser.add_argument("--padding", type=int, default=8, help="transparent padding around each crop (default: 8 px)")
    parser.add_argument("--manifest", type=Path, help="write component metadata JSON")
    return parser.parse_args()


def validate(args: argparse.Namespace) -> None:
    if not args.input.is_file():
        raise SystemExit(f"Input file not found: {args.input}")
    if not 0 <= args.tolerance <= 441:
        raise SystemExit("--tolerance must be from 0 to 441")
    if args.min_area < 1 or args.padding < 0:
        raise SystemExit("--min-area must be positive and --padding cannot be negative")


def key_green(image: Image.Image, color: tuple[int, int, int], tolerance: int) -> Image.Image:
    rgba = image.convert("RGBA")
    target_r, target_g, target_b = color
    pixels = list(rgba.getdata())
    keyed = []
    tolerance_squared = tolerance * tolerance
    for red, green, blue, alpha in pixels:
        distance_squared = (red - target_r) ** 2 + (green - target_g) ** 2 + (blue - target_b) ** 2
        keyed.append((red, green, blue, 0 if distance_squared <= tolerance_squared else alpha))
    rgba.putdata(keyed)
    return rgba


def components(image: Image.Image, min_area: int) -> tuple[array, list[tuple[int, int, int, int, int, int]]]:
    width, height = image.size
    alpha = image.getchannel("A")
    data = alpha.load()
    labels = array("I", [0]) * (width * height)
    found: list[tuple[int, int, int, int, int, int]] = []
    label = 0
    for y in range(height):
        for x in range(width):
            start = y * width + x
            if data[x, y] == 0 or labels[start]:
                continue
            label += 1
            queue = deque([(x, y)])
            labels[start] = label
            count = 0
            left = right = x
            top = bottom = y
            while queue:
                current_x, current_y = queue.popleft()
                count += 1
                left, right = min(left, current_x), max(right, current_x)
                top, bottom = min(top, current_y), max(bottom, current_y)
                for next_x, next_y in ((current_x - 1, current_y), (current_x + 1, current_y), (current_x, current_y - 1), (current_x, current_y + 1)):
                    next_index = next_y * width + next_x
                    if 0 <= next_x < width and 0 <= next_y < height and data[next_x, next_y] > 0 and not labels[next_index]:
                        labels[next_index] = label
                        queue.append((next_x, next_y))
            if count >= min_area:
                found.append((label, left, top, right + 1, bottom + 1, count))
    return labels, sorted(found, key=lambda item: (item[2], item[1]))


def isolated_crop(image: Image.Image, labels: array, label: int, box: tuple[int, int, int, int]) -> Image.Image:
    width, _ = image.size
    left, top, right, bottom = box
    crop = image.crop(box)
    alpha = image.getchannel("A")
    source_alpha = alpha.load()
    component_alpha = Image.new("L", crop.size)
    component_alpha.putdata([
        source_alpha[x, y] if labels[y * width + x] == label else 0
        for y in range(top, bottom)
        for x in range(left, right)
    ])
    crop.putalpha(component_alpha)
    return crop


def run(args: argparse.Namespace) -> None:
    validate(args)
    keyed = key_green(Image.open(args.input), args.key_color, args.tolerance)
    width, height = keyed.size
    labels, found = components(keyed, args.min_area)
    if not found:
        raise SystemExit("No elements found. Check --key-color, --tolerance, or the source plate.")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    layer_data = []
    for index, (label, left, top, right, bottom, area) in enumerate(found, start=1):
        box = (max(0, left - args.padding), max(0, top - args.padding), min(width, right + args.padding), min(height, bottom + args.padding))
        output = args.output_dir / f"component-{index:02d}.png"
        isolated_crop(keyed, labels, label, box).save(output)
        layer_data.append({"component": index, "path": str(output), "bbox": list(box), "opaque_pixels": area})
    if args.manifest:
        args.manifest.parent.mkdir(parents=True, exist_ok=True)
        args.manifest.write_text(json.dumps({"source_plate": str(args.input), "key": {"color": ",".join(map(str, args.key_color)), "tolerance": args.tolerance}, "layers": layer_data}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Saved {len(layer_data)} transparent layer(s) to: {args.output_dir}")


if __name__ == "__main__":
    run(parse_args())
