"""Produce a static mirror of the captured Site without modifying its source."""
import argparse
import json
import posixpath
import re
import shutil
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "dist"
LEGACY = "https://visby-domkyrkas-gravstenar.salgo60.chatgpt.site"
PLATE = "https://upload.wikimedia.org/wikipedia/commons/c/c0/Plansch-20-pdfsida-297.jpg"
ATTR = re.compile(r'''(\b(?:href|src)=["'])([^"']+)''')
REFRESH = re.compile(r'(content="0;url=)(/[^"]+)')
LEGACY_SHARED = re.compile(r'new URL\("(https://[^"]+\.chatgpt\.site/[^"]*)"\)')


def relative(url, page):
    if url.startswith(LEGACY + "/"):
        url = url[len(LEGACY):]
    if not url.startswith("/") or url.startswith("//"):
        return url
    path = re.split(r"(?=[?#])", url, maxsplit=1)
    target = posixpath.relpath(path[0][1:] or "index.html", page.parent.as_posix())
    return target + "".join(path[1:])


def html_for_mirror(text, page, public_url):
    text = ATTR.sub(lambda m: m[1] + relative(m[2], page), text)
    text = REFRESH.sub(lambda m: m[1] + relative(m[2], page), text)
    text = LEGACY_SHARED.sub(
        lambda m: f"new URL({json.dumps(relative(m[1], page))}, location.href)", text
    )
    if public_url:
        text = re.sub(
            r'(<meta (?:property="og:(?:url|image)"|name="twitter:image") content=")'
            + re.escape(LEGACY) + '/',
            lambda m: m[1] + public_url, text,
        )
    if page != Path("index.html"):
        return text
    text = text.replace("https://cdn.tailwindcss.com", "assets/tailwind-3.4.17.js")
    text = text.replace(f'src="{PLATE}"', 'src="assets/plansch-20.jpg"')
    text = text.replace("new URL('/dela/", "new URL('dela/")
    text = text.replace("new URL('/?grav=", "new URL('index.html?grav=")
    text = text.replace("esc(best.row.id.split('#')[0])", "esc(localVisbyHref(best.row.id.split('#')[0]))")
    text = text.replace("esc(x.id.split('#')[0])", "esc(localVisbyHref(x.id.split('#')[0]))")
    text = text.replace("href=x['@id'].split('#')[0]", "href=localVisbyHref(x['@id'].split('#')[0])")
    helper = f"const localVisbyHref = url => url.startsWith({json.dumps(LEGACY + '/')}) ? url.slice({len(LEGACY) + 1}) : url;\n"
    return text.replace("const localGravePersonLinks=", helper + "const localGravePersonLinks=", 1)


def write_exports(dest):
    for name in ("gravstenar.json", "gravstenar.csv", "gravstenar.jsonld"):
        shutil.copy2(ROOT / "exports" / name, dest / name)


def build(dest, public_url):
    if dest.exists():
        raise SystemExit(f"Output directory already exists: {dest}")
    shutil.copytree(SOURCE, dest)
    for file in dest.rglob("*.html"):
        text = html_for_mirror(file.read_text(encoding="utf-8"), file.relative_to(dest), public_url)
        file.write_text(text, encoding="utf-8")
    assets = dest / "assets"
    assets.mkdir()
    for name in ("tailwind-3.4.17.js", "tailwind-LICENSE", "plansch-20.jpg"):
        shutil.copy2(ROOT / "vendor" / name, assets / name)
    export_dir = dest / "exports"
    export_dir.mkdir()
    write_exports(export_dir)
    if public_url:
        # IIIF HTTP resources are operational. Keep the original IIIF files in dist/
        # and the standalone JSON-LD graphs unchanged as historical references.
        for file in (dest / "iiif").rglob("*.json"):
            text = file.read_text(encoding="utf-8")
            text = text.replace(LEGACY + "/iiif/", public_url + "iiif/")
            text = text.replace(PLATE, public_url + "assets/plansch-20.jpg")
            file.write_text(text, encoding="utf-8")
        editor = dest / "iiif47-editor.js"
        text = editor.read_text(encoding="utf-8")
        canvas_path = "iiif/hamner-47/canvas.json"
        text = text.replace(f"canvas='{LEGACY}/{canvas_path}'", f"canvas={json.dumps(public_url + canvas_path)}")
        # Historical files, or files from another mirror, use the same canvas and pixel grid.
        text = text.replace("m[1]!==canvas", "!sameCanvas(m[1])")
        marker = " function tell(message)"
        helper = """ function sameCanvas(value){
  try{
   const candidate=new URL(value);
   return ['http:', 'https:'].includes(candidate.protocol) &&
     !candidate.search && !candidate.hash &&
     candidate.pathname.endsWith('/iiif/hamner-47/canvas.json');
  }catch(_){return false}
 }
"""
        editor.write_text(text.replace(marker, helper + marker, 1), encoding="utf-8")
    (dest / ".nojekyll").touch()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="new directory to create")
    parser.add_argument("--public-url", default="", help="full hosting URL, including the project prefix")
    args = parser.parse_args()
    url = args.public_url.strip().rstrip("/")
    if url:
        split = urlsplit(url)
        if (split.scheme not in {"http", "https"} or not split.hostname or
                split.username or split.password or split.query or split.fragment or
                not re.fullmatch(r"https?://[A-Za-z0-9.\-:\[\]]+(?:/[A-Za-z0-9._~%/-]*)?", url)):
            parser.error("--public-url must be an HTTP(S) base URL without credentials, query or fragment")
    build(args.output.resolve(), url + "/" if url else "")
