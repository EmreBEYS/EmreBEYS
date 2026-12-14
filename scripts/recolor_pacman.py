"""Recolor known GitHub graph colors while preserving animation selectors and keyframes."""
import re
from pathlib import Path
from xml.etree import ElementTree as ET

COLORS = {
    "#ebedf0": "#161B22", "#9be9a8": "#312E81", "#40c463": "#5B21B6",
    "#30a14e": "#7C3AED", "#216e39": "#A78BFA", "#161b22": "#161B22",
    "#0e4429": "#312E81", "#006d32": "#5B21B6", "#26a641": "#7C3AED",
    "#39d353": "#A78BFA", "#0d1117": "#0D1117", "#ffffff": "#F8FAFC",
    "#c9d1d9": "#94A3B8", "#57606a": "#94A3B8", "#ffd700": "#A78BFA",
    "#ffff00": "#A78BFA", "#ffcc00": "#A78BFA",
}
for suffix in ("", "-dark"):
    path = Path(f"dist/pacman-contribution-graph{suffix}.svg")
    if not path.is_file():
        raise RuntimeError(f"Missing generated animation: {path}")
    svg = path.read_text(encoding="utf-8")
    svg = re.sub(r"#[0-9a-fA-F]{6}\b", lambda m: COLORS.get(m[0].lower(), m[0]), svg)
    ET.fromstring(svg)
    path.write_text(svg, encoding="utf-8")
