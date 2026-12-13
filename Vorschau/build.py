"""Build the offline preview from the four Shopware files. Python 3.9+, no packages."""

import argparse
import base64
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from zipfile import ZipFile, ZIP_DEFLATED

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent
SHOP = PROJECT / "Shopware"
OUTPUT = PROJECT / "PURA_Vorschau.html"
FILES = {"header": "Header.html", "footer": "Footer.html",
         "hText": "Header.txt", "fText": "Footer.txt"}


def read(path):
    return path.read_text(encoding="utf-8")


def data_uri(path, mime):
    return "data:" + mime + ";base64," + base64.b64encode(path.read_bytes()).decode("ascii")


def faces(offline):
    css = []
    for family in ("Alegreya", "Noto Sans"):
        filename = family.replace(" ", "") + "-de.woff2"
        src = (data_uri(PROJECT / "Webfonts" / filename, "font/woff2")
               if offline else "PURA_CSS_HERE/" + filename)
        css.append("@font-face{font-family:'" + family + "';font-style:normal;"
                   "font-weight:400;font-display:swap;src:url('" + src + "') format('woff2')}")
    return "<!--[if !mso]><!--><style>" + "".join(css) + "</style><!--<![endif]-->\n"


class Frame(HTMLParser):
    """Validate the assembled frame, ignoring conditional comments for Outlook."""
    def __init__(self):
        super().__init__()
        self.stack = []
        self.links = []
        self.images = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag not in {"meta", "br", "img", "hr"}:
            self.stack.append(tag)
        if tag == "a":
            self.links.append(values.get("href", ""))
        if tag == "img":
            if not values.get("alt"):
                raise ValueError("Logo ohne Alternativtext")
            self.images.append(values["src"])

    def handle_endtag(self, tag):
        if not self.stack or self.stack.pop() != tag:
            raise ValueError("Unerwartetes End-Tag " + tag)


def build():
    parts = {k: read(SHOP / v) for k, v in FILES.items()}
    text = "".join(parts.values())
    if re.search(r"<script|@import|@font-face|base64,|\b10042\b|[?&]utm_", text, re.I):
        raise ValueError("Beispieldaten, externe Schriften oder Skripte in den Standardfeldern")
    frame = Frame()
    frame.feed(parts["header"])
    if frame.stack[-1:] != ["td"]:
        raise ValueError("Nachrichtenzelle im Header fehlt")
    frame.feed("<p>Test</p>" + parts["footer"])
    frame.close()
    if frame.stack or len(frame.images) != 1 or len(frame.links) != 6:
        raise ValueError("Rahmen, Logo und sechs Verweise prüfen")
    if not all(url.startswith(("https://", "mailto:", "tel:")) for url in frame.links + frame.images):
        raise ValueError("Nur absolute HTTPS-, E-Mail- und Telefonverweise verwenden")
    for href in frame.links:
        if href.startswith("https://") and href not in parts["hText"] + parts["fText"]:
            raise ValueError("Verweis fehlt in der Textfassung " + href)
    for name in ("header", "footer"):
        families = {s.replace("'", "").strip() for s in re.findall(
                    r"font-family:([^,;]+)", parts[name])}
        if families != {"Noto Sans", "Alegreya"}:
            raise ValueError("Schriftfamilien prüfen")
    parts.update(general=read(HERE / "anfrage.html").strip(),
                 logoUrl=frame.images[0],
                 logoData=data_uri(PROJECT / "Bilder/logo-black.png", "image/png"),
                 body=read(HERE / "zahlung.html").strip(),
                 inlineCss=faces(True), faceCss=faces(False))
    keys = ("header", "footer", "general", "logoUrl", "logoData", "body",
            "hText", "fText", "inlineCss", "faceCss")
    payload = json.dumps({k: parts[k] for k in keys}, ensure_ascii=False,
                         separators=(",", ":")).replace("<", "\\u003c")
    return (read(HERE / "ansicht.html").replace("%%FACES%%", parts["inlineCss"])
            .replace("%%PAYLOAD%%", payload))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Prüfen, ohne die Vorschau zu ändern")
    parser.add_argument("--zip", type=Path, help="Nur die vier Shopware-Dateien zusätzlich als ZIP exportieren")
    args = parser.parse_args()
    rendered = build().encode("utf-8")
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_bytes() != rendered:
            raise SystemExit("Vorschau veraltet. Bitte python3 Vorschau/build.py ausführen.")
    else:
        OUTPUT.write_bytes(rendered)
    if args.zip:
        if args.zip.suffix.lower() != ".zip":
            raise SystemExit("Bitte .zip als Dateiendung verwenden.")
        with ZipFile(args.zip, "w", compression=ZIP_DEFLATED) as archive:
            for filename in FILES.values():
                archive.write(SHOP / filename, "Shopware/" + filename)
    for suffix in ("html", "txt"):
        size = sum((SHOP / f).stat().st_size for f in FILES.values() if f.endswith("." + suffix))
        print(suffix.upper(), size, "Byte")
    print("Rahmen, Links, Schriften und Offline-Vorschau OK")


if __name__ == "__main__":
    main()
