"""Validate SVG security/XML, local links, profile structure and workflow YAML."""
import argparse
import re
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def check_svg(path):
    data = path.read_text(encoding="utf-8")
    root = ET.fromstring(data)
    assert root.tag == "{http://www.w3.org/2000/svg}svg", path
    assert root.get("viewBox"), path
    assert root.find("{http://www.w3.org/2000/svg}title") is not None, path
    assert not re.search(r"<(?:script|foreignObject)\b|@import|@font-face", data, re.I), path
    assert not re.search(r"\bon\w+\s*=|(?:href|src)\s*=\s*['\"](?:https?:|javascript:)", data, re.I), path


def prepare_generated(path):
    # Edit the opening tag only; reserializing the tree could alter animation selectors.
    data = path.read_text(encoding="utf-8")
    root = ET.fromstring(data)
    additions = ""
    if not root.get("viewBox"):
        width = float(root.attrib["width"].removesuffix("px"))
        height = float(root.attrib["height"].removesuffix("px"))
        additions += f' viewBox="0 0 {width:g} {height:g}"'
    if not root.get("role"):
        additions += ' role="img"'
    title = ""
    if root.find("{http://www.w3.org/2000/svg}title") is None:
        title = "<title>" + ("Contribution Snake" if "snake" in path.name else "Pac-Man Contribution Animation") + "</title>"
    data = re.sub(r"(<svg\b[^>]*)(>)", lambda m: m[1] + additions + m[2] + title, data, count=1)
    path.write_text(data, encoding="utf-8")


class ProfileHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.stack = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag not in {"img", "source", "br", "hr"}:
            self.stack.append(tag)
        if tag == "img":
            assert values.get("alt"), f"Missing image alt: {values}"
        for key in ("src", "srcset", "href"):
            if values.get(key):
                self.links.append(values[key])

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in {"img", "source", "br", "hr"}:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        assert self.stack and self.stack.pop() == tag, f"Unbalanced HTML: {tag}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--generated", action="store_true")
    args = parser.parse_args()
    if args.generated:
        paths = sorted((ROOT / "dist").glob("*.svg"))
        assert paths, "No generated SVGs"
        for path in paths:
            prepare_generated(path)
            check_svg(path)
        print(f"Validated {len(paths)} generated SVG files")
        return
    paths = sorted((ROOT / "assets").rglob("*.svg"))
    assert len(paths) >= 14
    for path in paths:
        check_svg(path)
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    sections = re.findall(r"^## (\d\d) // ", readme, re.M)
    assert sections == [f"{i:02}" for i in range(1, 10)], sections
    assert readme.count(chr(96)*3) % 2 == 0
    html = ProfileHTML()
    html.feed(readme)
    assert not html.stack, html.stack
    links = html.links + re.findall(r"\]\(([^)]+)\)", readme)
    for link in links:
        if not link.startswith(("https://", "#")):
            assert (ROOT / link).is_file(), f"Missing asset: {link}"
    identity = [
        "type=waving&height=220&color=0:0f172a,45:312e81,100:7c3aed",
        "section=footer&color=0:7c3aed,50:312e81,100:0f172a",
        "https://readme-typing-svg.demolab.com",
        "https://www.linkedin.com/in/yunus-emre-kul-8a75b82b6/",
        "https://emrebeys.github.io",
        "https://komarev.com/ghpvc/?username=EmreBEYS&color=7C3AED&style=flat-square",
        "Build • Break • Understand • Improve",
        "Engineering is not just about using technology.",
        "It is about understanding how technology works.",
    ]
    assert all(item in readme for item in identity), "Missing preserved identity"
    for filename in ("snake.yml", "pacman.yml", "profile-checks.yml"):
        source = (ROOT / ".github/workflows" / filename).read_text(encoding="utf-8")
        import yaml
        parsed = yaml.load(source, Loader=yaml.BaseLoader)
        assert parsed["on"] and parsed["jobs"], filename
        assert parsed["permissions"] == {"contents": "read"}, filename
        for action in re.findall(r"uses:\s*([^\s#]+)", source):
            assert re.search(r"@[0-9a-f]{40}$", action), f"Unpinned action: {action}"
    print(f"Validated {len(paths)} SVGs, 9 sections, {len(links)} links, identity and 3 workflows")


if __name__ == "__main__":
    main()
