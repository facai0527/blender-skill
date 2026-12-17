"""Read-only checks for a Blender parts list or a measured pair of ratios."""

import argparse
import json
import math
from pathlib import Path


def finite(value):
    return type(value) in (int, float) and math.isfinite(value)


def check_parts(data):
    if not isinstance(data, dict) or data.get("unit") != "cm":
        raise ValueError("unit must be cm")
    rows = data.get("parts")
    if not isinstance(rows, list) or not rows:
        raise ValueError("parts must be a nonempty list")
    parents = {}
    for i, part in enumerate(rows):
        if not isinstance(part, dict):
            raise ValueError(f"parts[{i}] must be an object")
        for key in ("id", "color", "source"):
            if not isinstance(part.get(key), str) or not part[key].strip():
                raise ValueError(f"parts[{i}]: missing {key}")
        name = part["id"]
        if name in parents:
            raise ValueError(f"duplicate id: {name}")
        for key in ("start_cm", "end_cm", "width_cm", "height_cm"):
            if not finite(part.get(key)):
                raise ValueError(f"{name}: missing or invalid {key}")
        if part["end_cm"] <= part["start_cm"] or min(part["width_cm"], part["height_cm"]) <= 0:
            raise ValueError(f"{name}: dimensions must be positive")
        if "attach_to" not in part:
            raise ValueError(f"{name}: declare attach_to, null for a root")
        parent = part["attach_to"]
        if parent is not None and not isinstance(parent, str):
            raise ValueError(f"{name}: invalid parent id")
        parents[name] = parent

    for name in parents:
        node, seen = name, set()
        while node is not None:
            if node in seen:
                raise ValueError(f"{name}: cycle through {node}")
            if node not in parents:
                raise ValueError(f"{name}: missing parent {node}")
            seen.add(node)
            node = parents[node]
    return {
        "example_only": data.get("example_only", False),
        "parts_checked": len(rows),
        "lengths_cm": {p["id"]: p["end_cm"] - p["start_cm"] for p in rows},
        "scope": "data only; no geometry check or user approval",
    }


def compare(values, density=False):
    a, b, c, d = values
    if (not all(finite(v) for v in values) or b <= 0 or d <= 0
            or not 0 <= a <= b or not 0 <= c <= d):
        raise ValueError("each pair requires 0 <= part <= total and total > 0")
    ref, current = a / b, c / d
    result = {"reference": ref, "render": current,
              "delta_percentage_points": round(100 * (current - ref), 8)}
    if density:
        if any(type(v) is not int for v in values):
            raise ValueError("pixel counts must be integers")
        if a == 0:
            raise ValueError("not comparable: reference has no dark pixels")
        result["render_to_reference"] = (c * b) / (d * a)
        result["below_0.8"] = 5 * c * b < 4 * d * a
    return result


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    modes = cli.add_subparsers(dest="mode", required=True)
    modes.add_parser("parts").add_argument("path", type=Path)
    for mode, field_type in (("proportion", float), ("density", int)):
        parser = modes.add_parser(mode)
        parser.add_argument("counts", nargs=4, type=field_type,
                            metavar="N", help="reference part, total, render part, total")
    args = cli.parse_args()
    try:
        if args.mode == "parts":
            result = check_parts(json.loads(args.path.read_text(encoding="utf-8-sig")))
        else:
            result = compare(args.counts, args.mode == "density")
        print(json.dumps(result, ensure_ascii=True, allow_nan=False, indent=2))
    except (ValueError, OSError, OverflowError) as err:
        cli.error(str(err))


if __name__ == "__main__":
    main()
