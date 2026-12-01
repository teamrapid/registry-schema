"""Post-process gen-doc pages for MkDocs Material.

gen-doc wraps each page in <div markdown="1"> and puts the LinkML source in
<details>, which Python-Markdown's md_in_html cannot always parse. This
removes the wrapper and turns each <details> block into a collapsible note.
"""
import re
import sys
from pathlib import Path

for path in Path(sys.argv[1]).glob("*.md"):
    text = path.read_text()
    text = re.sub(r'^<div data-search-exclude markdown="1">\s*$', "", text, flags=re.M)

    def details(m: re.Match) -> str:
        body = m.group(1).strip("\n")
        return '??? note "LinkML source"\n\n' + "\n".join("    " + line if line else "" for line in body.splitlines()) + "\n"

    text = re.sub(r"<details>\n(.*?)\n</details>\s*(</div>)?", details, text, flags=re.S)
    text = re.sub(r"^</div>\s*$", "", text, flags=re.M)
    path.write_text(text)
