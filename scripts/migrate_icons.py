#!/usr/bin/env python3
"""Convert <img> icon tags to theme-aware CSS mask icons."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# icon filename (without .svg) -> optional extra CSS class
ICON_FILES = {
    "dashboard", "analytics", "customers", "projects", "invoices",
    "reports", "calendar", "messages", "notifications", "team",
    "files", "settings", "help", "logout", "menu", "search",
    "sun", "moon", "stat-revenue",
}

LOGO_LIGHT = """<img src="assets/logo/insightboard-logo.svg" alt="" class="logo logo--light sidebar__logo" width="36" height="36">
          <img src="assets/logo/insightboard-logo-dark.svg" alt="" class="logo logo--dark sidebar__logo" width="36" height="36">"""

LOGO_LIGHT_SMALL = """<img src="assets/logo/insightboard-logo.svg" alt="" class="logo logo--light" width="20" height="20">
          <img src="assets/logo/insightboard-logo-dark.svg" alt="" class="logo logo--dark" width="20" height="20">"""


def img_to_icon(match: re.Match) -> str:
    full = match.group(0)
    name_match = re.search(r'assets/icons/([\w-]+)\.svg', full)
    width_match = re.search(r'width="(\d+)"', full)
    class_match = re.search(r'class="([^"]*)"', full)
    if not name_match or not width_match:
        return full
    name = name_match.group(1)
    width = width_match.group(1)
    extra_class = (class_match.group(1) if class_match else "").strip()
    if name not in ICON_FILES:
        return full
    classes = f"icon icon--{name}"
    if extra_class:
        classes += f" {extra_class}"
    return f'<span class="{classes}" style="--icon-size: {width}px" aria-hidden="true"></span>'


def migrate_file(path: Path) -> bool:
    text = path.read_text(encoding="utf-8")
    original = text

    text = re.sub(
        r'<img src="assets/icons/[\w-]+\.svg"[^>]*>',
        img_to_icon,
        text,
    )

    # Sidebar logo (36px)
    text = re.sub(
        r'<img src="assets/logo/insightboard-logo\.svg" alt="" class="sidebar__logo" width="36" height="36"\s*/?>',
        LOGO_LIGHT,
        text,
    )
    text = re.sub(
        r'<a href="index\.html" aria-label="InsightBoard home">\s*'
        r'<img src="assets/logo/insightboard-logo\.svg" alt="" class="logo logo--light sidebar__logo" width="36" height="36">\s*'
        r'<img src="assets/logo/insightboard-logo-dark\.svg" alt="" class="logo logo--dark sidebar__logo" width="36" height="36">\s*'
        r'</a>',
        f'<a href="index.html" aria-label="InsightBoard home">\n          {LOGO_LIGHT}\n        </a>',
        text,
    )

    # Workspace logo (20px) in topnav
    text = re.sub(
        r'<img src="assets/logo/insightboard-logo\.svg" alt="" width="20" height="20"\s*/?>',
        LOGO_LIGHT_SMALL,
        text,
    )

    # Footer logo (28px)
    text = re.sub(
        r'<img src="assets/logo/insightboard-logo\.svg" alt="" width="28" height="28"(?: class="[^"]*")*\s*/?>',
        '<img src="assets/logo/insightboard-logo.svg" alt="" class="logo logo--light" width="28" height="28">\n                <img src="assets/logo/insightboard-logo-dark.svg" alt="" class="logo logo--dark" width="28" height="28">',
        text,
    )

    if text != original:
        path.write_text(text, encoding="utf-8")
        return True
    return False


def main():
    updated = 0
    for html in ROOT.glob("*.html"):
        if migrate_file(html):
            print(f"Migrated {html.name}")
            updated += 1
    print(f"Done. {updated} file(s) updated.")


if __name__ == "__main__":
    main()
