"""Remove the language pie chart from profile-3d-contrib SVGs.

The action always draws a language pie at translate(40, <y>) in the full
layouts; there is no setting to disable it, so we cut that <g> out.
"""
import re
import sys
from pathlib import Path

START = re.compile(r'<g transform="translate\(40, [0-9.]+\)">')


def strip(svg: str) -> str:
    m = START.search(svg)
    if not m:
        return svg
    i, depth = m.end(), 1
    tag = re.compile(r'<g[\s>]|</g>')
    while depth:
        t = tag.search(svg, i)
        if not t:
            return svg  # malformed; leave untouched
        depth += 1 if t.group().startswith('<g') else -1
        i = t.end()
    return svg[: m.start()] + svg[i:]


for path in sys.argv[1:] or Path('profile-3d-contrib').glob('*.svg'):
    p = Path(path)
    before = p.read_text(encoding='utf-8')
    after = strip(before)
    if after != before:
        p.write_text(after, encoding='utf-8')
        print(f'stripped pie: {p}')
