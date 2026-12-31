#!/usr/bin/env python3
"""Smoke test: the single-file app ships its core pieces.

Run from the repository root: python3 tests/smoke_test.py
No dependencies beyond the standard library, so it runs anywhere,
including a fresh cloud sandbox.
"""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
html = (ROOT / "index.html").read_text(encoding="utf-8", errors="replace")

checks = {
    "page title mentions QR": "qr" in html.lower()[:2000],
    "qrcode-generator library loaded": "qrcode-generator" in html,
    "gifenc library loaded": "gifenc" in html,
    "download/export controls present": "download" in html.lower(),
    "app is a single self-contained file": len(html) > 50_000,
    "README present": (ROOT / "README.md").exists(),
    "LICENSE present": (ROOT / "LICENSE").exists(),
    "llms.txt present": (ROOT / "llms.txt").exists(),
    "English default + language toggle": 'lang="en"' in html and "langToggle" in html and "qr-lang" in html,
}

failed = [name for name, ok in checks.items() if not ok]
for name, ok in checks.items():
    print(("PASS" if ok else "FAIL"), name)
if failed:
    print(f"{len(failed)} check(s) failed")
    sys.exit(1)
print(f"All {len(checks)} smoke checks passed")
