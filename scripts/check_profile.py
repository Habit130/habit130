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


class ProfileHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append((tag, attrs))
        if tag == "img":
            check(attrs.get("src") and (attrs.get("alt") or "").strip(),
                  "Each image needs a source and alternative text")
        for key in ("href", "src", "srcset"):
            if key in attrs:
                check(attrs[key], f"Empty {key}")
                check_link(attrs[key])


def profile(name, translation):
    text = Path(name).read_text(encoding="utf-8")
    markup, end, body = text.partition("</picture>")
    check(end and markup.startswith("<picture>"), f"{name}: missing header")
    picture = ProfileHTML()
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
    picture.feed(body)
    picture.close()
    links = re.findall(r"!?\[[^\]]*\]\(([^)\s]+)", body)
    check(links[:2] == [translation, ACCOUNT], f"{name}: check language and agent links")
    for target in links:
        check_link(target)

    # The numbered public project list is the source of truth for both languages.
    context = Path("CONTEXT.md").read_text(encoding="utf-8")
    section = context.split("## Related repositories", 1)[1].split("\n## ", 1)[0]
    expected = re.findall(r"\]\((https://github\.com/Habit130/[^)]+)\)", section)
    count = len(re.findall(r"^\d+\. ", section, re.M))
    projects = links[2:]
    upstream = "https://github.com/rime/squirrel"
    check(count and body.count("\n- ") == count, f"{name}: check the project count")
    check(expected and [url for url in projects if url != upstream] == expected,
          f"{name}: project links differ from CONTEXT.md")
    check(projects.count(upstream) == 1, f"{name}: check Squirrel attribution")
    return projects


def artwork(path):
    source = path.read_text(encoding="utf-8")
    check(not re.search(r"<!DOCTYPE|<\?xml-stylesheet", source, re.I), path)
    svg = ET.fromstring(source)
    check(svg.tag == "{http://www.w3.org/2000/svg}svg" and svg.get("viewBox"), path)
    # Inspect decoded XML so character references cannot hide CSS resources.
    decoded = ET.tostring(svg, encoding="unicode")
    check(not re.search(r"@import|@font-face|\\|xml:base", decoded, re.I), path)
    for value in re.findall(r"url\(([^)]+)\)", decoded, re.I):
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
