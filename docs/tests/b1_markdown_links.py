"""Check local B1 links, including same-page and cross-file heading fragments."""
import re
from urllib.parse import unquote


def check_markdown_link(document, href, resolve_file):
    path, _, fragment = href.partition("#")
    target = resolve_file(unquote(path) or document.name, document.parent)
    if fragment:
        # B1 uses plain ATX headings (English and Chinese) as link targets.
        headings = re.findall(r"^#{1,6}[ \t]+(.+)$", target.read_text(), re.MULTILINE)
        anchors = {re.sub(r"[^\w -]", "", h.strip().lower()).replace(" ", "-")
                   for h in headings}
        assert unquote(fragment) in anchors, f"Missing heading: {href} in {document.name}"
