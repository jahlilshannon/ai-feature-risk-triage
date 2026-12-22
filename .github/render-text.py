"""Print a file's text as a reader sees it, on one line.

Tags become spaces, entities such as &nbsp; are decoded and runs of
whitespace collapse, so a banned phrase can't hide behind a line break,
an inline tag or an entity.
"""
import html
import re
import sys

text = open(sys.argv[1], encoding="utf-8").read()
text = re.sub(r"<[^>]*>", " ", text)
print(re.sub(r"\s+", " ", html.unescape(text)))
