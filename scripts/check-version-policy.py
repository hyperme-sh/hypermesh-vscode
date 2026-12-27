#!/usr/bin/env python3
"""Check the package declaration without a second version inventory."""

import argparse
import json
import re
from pathlib import Path


def check(root):
    manifest = json.loads((root / "package.json").read_text(encoding="utf-8"))
    version = manifest["version"]
    match = re.fullmatch(r"0\.([0-9]+)\.[0-9]+", version)
    if not match or int(match[1]) >= 24:
        raise ValueError(f"Expected 0.MINOR.PATCH below 0.24.0, got {version}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    check(parser.parse_args().root)
