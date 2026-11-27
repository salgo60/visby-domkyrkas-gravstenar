"""Check an HTTP restoration against the captured source and tabular exports."""
import csv
import json
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = set()

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in {"href", "src"} and value:
                self.links.add(value)
            if tag == "meta" and key == "content" and value and value.startswith("0;url="):
                self.links.add(value.split("=", 1)[1])


def get(url):
    with urlopen(url, timeout=20) as response:
        assert response.status == 200, (url, response.status)
        return response.read()


def main(base, webroot):
    base = base.rstrip("/") + "/"
    get(base)
    source = ROOT / "dist"
    paths = sorted(p.relative_to(source).as_posix() for p in source.rglob("*") if p.is_file())
    json_rows = json.loads(get(base + "exports/gravstenar.json"))
    assert {d["hamner_number"] for d in json_rows} == set(range(1, 415)) and len(json_rows) == 414
    csv_rows = list(csv.DictReader(get(base + "exports/gravstenar.csv").decode().splitlines()))
    assert len(csv_rows) == len(json_rows)
    for row, flat in zip(json_rows, csv_rows, strict=True):
        for key, value in row.items():
            assert (json.loads(flat[key]) if isinstance(value, dict) else flat[key]) == (
                str(value) if isinstance(value, int) else value
            ), (row["hamner_number"], key)
    assert get(base + "exports/gravstenar.jsonld") == (source / "visby-gravstenar-lankade-data.jsonld").read_bytes()

    def check(path):
        served = get(urljoin(base, path))
        assert served == (webroot / unquote(path)).read_bytes(), path
        if not path.endswith(".html"):
            if not path.startswith("iiif/") and path != "iiif47-editor.js":
                assert served == (source / unquote(path)).read_bytes(), path
            return set()
        parsed = Links()
        parsed.feed(served.decode("utf-8"))
        internal = set()
        for ref in parsed.links:
            if ref.startswith(("data:", "blob:")):
                continue
            if urlsplit(ref).scheme or ref.startswith("//"):
                assert ".chatgpt.site" not in urlsplit(ref).netloc, (path, ref)
                continue
            url = urljoin(base + path, ref).split("#")[0].split("?")[0]
            assert url.startswith(base), (path, ref)
            internal.add(unquote(url[len(base):]).rstrip("/") or "index.html")
        return internal

    internal = set().union(*(check(path) for path in paths))
    missing = sorted(name for name in internal if not (webroot / name).exists())
    if missing:
        raise AssertionError(f"Missing local link paths: {missing}")
    for name in ("assets/plansch-20.jpg", "assets/tailwind-3.4.17.js"):
        assert get(base + name) == (webroot / name).read_bytes()
    manifest = json.loads(get(base + "iiif/hamner-47/manifest.json"))
    assert manifest["id"] == base + "iiif/hamner-47/manifest.json"
    canvas = manifest["items"][0]
    assert canvas["id"] == base + "iiif/hamner-47/canvas.json"
    assert canvas["items"][0]["items"][0]["body"]["id"] == base + "assets/plansch-20.jpg"
    print(f"{len(paths)} source URLs returned HTTP 200; {len(internal)} distinct local HTML link paths")
    print("414 complete grave records in JSON and CSV; original JSON-LD is byte-identical.")


if __name__ == "__main__":
    main(sys.argv[1], Path(sys.argv[2]))
