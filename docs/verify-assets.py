#!/usr/bin/env python3
"""Verify the manifest's SHA-256, dimensions, mode, alpha statistics, and SVG parsing."""
import hashlib
import json
from pathlib import Path
from xml.etree import ElementTree
from PIL import Image

root = Path(__file__).resolve().parent.parent
manifest = json.loads((root / "docs/asset-manifest.json").read_text())
assert {x["path"] for x in manifest} == {
    p.relative_to(root).as_posix() for p in (root / "assets").rglob("*") if p.is_file()
}, "Asset inventory mismatch"
for item in manifest:
    path = root / item["path"]
    raw = path.read_bytes()
    assert len(raw) == item["bytes"], path
    assert hashlib.sha256(raw).hexdigest() == item["sha256"], path
    if path.suffix == ".svg":
        ElementTree.fromstring(raw)
        continue
    with Image.open(path) as im:
        im.load()
        assert list(im.size) == [item["width"], item["height"]], path
        assert im.mode == item["mode"], path
        if im.mode == "RGBA":
            a = im.getchannel("A")
            hist = a.histogram()
            assert hist[0] > 0 and sum(hist[1:]) > 0, path
            assert hist[0] == item["alpha_zero_pixels"], path
            assert sum(hist[1:255]) == item["alpha_partial_pixels"], path
            assert hist[255] == item["alpha_opaque_pixels"], path
print(f"PASS: {len(manifest)} assets; checksums, decoding, alpha and SVG syntax.")
