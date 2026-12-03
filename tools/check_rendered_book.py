#!/usr/bin/env python3
"""Check local links, image paths, fragments, and stray fences in an mdBook build."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
import sys


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.urls = []
        self.in_pre = False
        self.pre_text = []
        self.stray_fences = 0

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if attributes.get("id"):
            self.ids.add(attributes["id"])
        for key in ("href", "src"):
            if key in attributes:
                self.urls.append(attributes[key])
        if tag == "pre":
            self.in_pre = True
            self.pre_text = []

    def handle_endtag(self, tag):
        if tag == "pre":
            if "```" in "".join(self.pre_text):
                self.stray_fences += 1
            self.in_pre = False

    def handle_data(self, data):
        if self.in_pre:
            self.pre_text.append(data)


def main():
    book = Path(sys.argv[1] if len(sys.argv) > 1 else "book").resolve()
    if not book.is_dir():
        print(f"Book output not found: {book}; run mdbook build first.", file=sys.stderr)
        return 1
    pages = {p.resolve(): Page() for p in book.rglob("*.html")}
    if not pages:
        print(f"No HTML pages found in {book}.", file=sys.stderr)
        return 1
    for path, page in pages.items():
        page.feed(path.read_text(encoding="utf-8"))

    errors = []
    # mdBook emits the introduction both as index.html and as a chapter.
    # Keep the figure copies used by those two locations in sync.
    landing_figure = book / "images" / "cicd-workflow.svg"
    chapter_figure = book / "chapters" / "images" / "cicd-workflow.svg"
    if landing_figure.exists() and chapter_figure.exists():
        if landing_figure.read_bytes() != chapter_figure.read_bytes():
            errors.append("The landing-page and chapter copies of the CI/CD figure differ")
    for path, page in pages.items():
        if page.stray_fences:
            errors.append(f"{path.relative_to(book)}: {page.stray_fences} code block(s) contain a Markdown fence")
        for url in page.urls:
            parsed = urlsplit(url)
            if parsed.scheme or parsed.netloc or url.startswith("//"):
                continue
            target_path = unquote(parsed.path)
            if target_path.startswith("/"):
                target = book / target_path.lstrip("/")
            elif target_path:
                target = path.parent / target_path
            else:
                target = path
            if target.is_dir():
                target /= "index.html"
            target = target.resolve()
            if not target.exists():
                errors.append(f"{path.relative_to(book)}: missing {url}")
            elif parsed.fragment and target in pages and unquote(parsed.fragment) not in pages[target].ids:
                errors.append(f"{path.relative_to(book)}: missing fragment {url}")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"Checked {len(pages)} HTML pages: local links, assets, fragments, and code fences are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
