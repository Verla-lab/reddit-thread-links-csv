import csv
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.href = None
        self.label = []
        self.rows = {}

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self.href = dict(attrs).get("href")
            self.label = []

    def handle_data(self, data):
        if self.href:
            self.label.append(data)

    def handle_endtag(self, tag):
        if tag != "a" or not self.href:
            return
        href, self.href = self.href, None
        try:
            url = urlsplit(urljoin("https://www.reddit.com", href))
        except ValueError:
            return
        match = re.fullmatch(r"/r/[A-Za-z0-9_]+/comments/([a-z0-9]+)(?:/[A-Za-z0-9_-]+)?/?", url.path)
        label = " ".join("".join(self.label).split())
        if match and label and url.scheme == "https" and url.netloc.lower() in {"www.reddit.com", "reddit.com"}:
            self.rows.setdefault(match[1], (label, "https://www.reddit.com" + url.path.rstrip("/") + "/"))


def extract(html):
    parser = Links()
    parser.feed(html)
    return list(parser.rows.values())


if __name__ == "__main__":
    source, output = map(Path, sys.argv[1:])
    if source.resolve() == output.resolve():
        sys.exit("Use a separate output path")
    rows = extract(source.read_text(encoding="utf-8"))
    if not rows:
        sys.exit("No supported thread links; no report written")
    with output.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream, quoting=csv.QUOTE_ALL)
        writer.writerow(("label", "url"))
        writer.writerows(("'" + label if label.startswith(("=", "+", "-", "@")) else label, url)
                         for label, url in rows)
