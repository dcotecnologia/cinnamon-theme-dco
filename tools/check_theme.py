#!/usr/bin/env python3
"""Static checks for the DCO theme: required files, well-formed XML/SVG,
icon pack licenses, GTK CSS copies and VERSION vs CHANGELOG."""

import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
errors: list[str] = []

REQUIRED = [
    "index.theme", "cinnamon/cinnamon.css", "cinnamon/thumbnail.png",
    "gtk-3.0/gtk.css", "gtk-3.0/gtk-dark.css", "gtk-4.0/gtk.css",
    "metacity-1/metacity-theme-3.xml", "applets/menu@cinnamon.org/applet.js",
    "assets/start.svg", "VERSION", "LICENSE", "THIRD_PARTY_NOTICES.md",
    "docs/panel.png", "docs/start-menu.png",
    "icons/Slot-Light-Icons/index.theme", "icons/Slot-Light-Icons/LICENSE",
    "icons/Slot-Light-Icons/NOTICE.md",
    "icons/Slot-Light-Win11-Icons/index.theme", "icons/Slot-Light-Win11-Icons/LICENSE",
    "icons/Slot-Light-Win11-Icons/NOTICE.md",
]


def check_required() -> None:
    for rel in REQUIRED:
        if not (ROOT / rel).exists():
            errors.append(f"missing file: {rel}")


def check_xml() -> None:
    paths = [ROOT / "assets/start.svg"]
    paths += (ROOT / "metacity-1").glob("*.svg")
    paths += (ROOT / "icons/Slot-Light-Win11-Icons").rglob("*.svg")
    for path in paths:
        try:
            ET.parse(path)
        except ET.ParseError as exc:
            errors.append(f"malformed XML: {path.relative_to(ROOT)}: {exc}")
    # metacity-theme-3.xml is skipped on purpose: the Mint-Y original has a
    # `version="< 3.1"` attribute that strict parsers reject.


def check_gtk_copies() -> None:
    a = ROOT / "gtk-3.0/gtk.css"
    b = ROOT / "gtk-3.0/gtk-dark.css"
    if a.read_bytes() != b.read_bytes():
        errors.append("gtk-3.0/gtk.css and gtk-dark.css differ")


def check_index() -> None:
    text = (ROOT / "index.theme").read_text()
    for key, value in (("GtkTheme", "DCO"), ("MetacityTheme", "DCO"), ("IconTheme", "Slot-Light-Win11-Icons")):
        if not re.search(rf"^{key}={re.escape(value)}$", text, re.M):
            errors.append(f"index.theme: {key} should be {value}")


def check_version() -> None:
    version = (ROOT / "VERSION").read_text().strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        errors.append(f"VERSION is not x.y.z: {version!r}")
        return
    changelog = (ROOT / "CHANGELOG.md").read_text()
    if not re.search(rf"^## \[{re.escape(version)}\]", changelog, re.M):
        errors.append(f"CHANGELOG.md has no section for {version}")
    if not re.search(rf"^\[{re.escape(version)}\]:", changelog, re.M):
        errors.append(f"CHANGELOG.md has no link reference for {version}")


def check_no_cache() -> None:
    for cache in (ROOT / "icons/Slot-Light-Win11-Icons").rglob("icon-theme.cache"):
        errors.append(f"generated cache must not be committed: {cache.relative_to(ROOT)}")


def main() -> int:
    check_required()
    if not errors:
        check_xml()
        check_gtk_copies()
        check_index()
        check_version()
        check_no_cache()
    for err in errors:
        print(f"error: {err}", file=sys.stderr)
    if not errors:
        print("theme checks passed")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
