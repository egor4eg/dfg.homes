"""Build the static site for GitHub Pages."""

import argparse
from pathlib import Path
from shutil import copytree


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New directory for the built site")
    output = parser.parse_args().output

    root = Path(__file__).resolve().parent
    source = root / "site"
    featured_works = (root / "includes" / "featured-works.html").read_text(encoding="utf-8")
    marker = "    <!-- include:featured-works -->\n"

    pages = {}
    for name in ("index.html", "custom.html"):
        template = (source / name).read_text(encoding="utf-8")
        if template.count(marker) != 1:
            raise SystemExit(f"{name}: expected exactly one featured works include")
        pages[name] = template.replace(marker, featured_works)

    copytree(source, output)
    for name, html in pages.items():
        (output / name).write_text(html, encoding="utf-8")


if __name__ == "__main__":
    main()
