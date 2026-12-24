"""Check the bilingual GitHub profile offline using only Python's standard library."""
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET


ROOT = Path.cwd().resolve()
HEADER = "assets/profile/habit-header-{}.svg"
ACCOUNT = "https://github.com/Habit098"


def check(condition, message):
    if not condition:
        raise SystemExit(message)


def check_link(target):
    url = urlsplit(target)
    if url.scheme or url.netloc:
        check(url.scheme == "https" and url.netloc == "github.com", target)
    elif url.path:
        path = (ROOT / unquote(url.path)).resolve()
        check(ROOT in path.parents and path.is_file(), f"Missing or unsafe link: {target}")


class Header(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


def profile(name, translation):
    text = Path(name).read_text(encoding="utf-8")
    markup, end, body = text.partition("</picture>")
    check(end and markup.startswith("<picture>"), f"{name}: missing header")
    picture = Header()
    picture.feed(markup + end)
    check([tag for tag, _ in picture.tags] == ["picture", "source", "source", "img"],
          f"{name}: expected two sources followed by an image")
    _, dark, light, image = [attrs for _, attrs in picture.tags]
    for theme, attrs in (("dark", dark), ("light", light)):
        media = f"(prefers-color-scheme: {theme})"
        check(attrs.get("media") == media and attrs.get("srcset") == HEADER.format(theme),
              f"{name}: incorrect {theme} source")
    check(image.get("src") == HEADER.format("light") and image.get("alt", "").strip(),
          f"{name}: check fallback and alt text")
    for theme in ("dark", "light"):
        check_link(HEADER.format(theme))
    links = re.findall(r"!?\[[^\]]*\]\(([^)\s]+)", body)
    check(links[:2] == [translation, ACCOUNT], f"{name}: check language and agent links")
    for target in links + re.findall(r'(?:src|srcset)="([^"]+)"', text):
        check_link(target)
    projects = links[2:]
    check(projects and body.count("\n- ") >= 2, f"{name}: missing project entries")
    return projects


def artwork(path):
    source = path.read_text(encoding="utf-8")
    svg = ET.fromstring(source)
    check(svg.tag == "{http://www.w3.org/2000/svg}svg" and svg.get("viewBox"), path)
    check(not re.search(r"@import|@font-face|<!DOCTYPE|<\?xml-stylesheet", source, re.I), path)
    for value in re.findall(r"url\(([^)]+)\)", source, re.I):
        check(value.strip(" '\"").startswith("#"), f"{path}: external resource")
    for element in svg.iter():
        tag = element.tag.split("}")[-1]
        check(tag in {"svg", "title", "desc", "style", "g", "path", "circle"}, f"{path}: {tag}")
        for key, value in element.attrib.items():
            attr = key.split("}")[-1].lower()
            check(not attr.startswith("on") and (attr != "href" or value.startswith("#")),
                  f"{path}: unsafe {attr}")
        if tag == "style" and "animation" in (element.text or ""):
            check("@media (prefers-reduced-motion: no-preference)" in element.text,
                  f"{path}: check reduced motion")


english = profile("README.md", "README.zh-CN.md")
chinese = profile("README.zh-CN.md", "README.md")
check(english == chinese, "Project links or order differ between languages")
for asset in Path("assets/profile").glob("*.svg"):
    artwork(asset)
print("PASS: bilingual navigation, project links, theme sources and SVG checks")
