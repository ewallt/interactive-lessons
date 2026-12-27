import html as markup
"""Build a single offline presentation with Python 3, standard library only."""
from pathlib import Path
import json
import xml.etree.ElementTree as ET
base = Path(__file__).resolve().parent
def read(name):
    return (base / name).read_text(encoding="utf-8")
root = ET.fromstring(read("proof.xml"))
steps = root.findall("steps/step")
assert [int(s.attrib["id"]) for s in steps] == list(range(1, len(steps)+1))
display, spoken = [], []
for s in steps:
    fields = ("statement", "comment")
    lines = [s.findtext(k).strip() for k in fields]
    assert all(lines)
    display.append([markup.escape(x) for x in lines])
    spoken.append([s.findtext("say[@part='%s']" % k, line) for k,line in zip(fields,lines)])
avatar = read("avatar.svg")
ET.fromstring(avatar)
html = read("player.template.html")
data = json.dumps([display, spoken], ensure_ascii=False).replace("<", r"\u003c")
for key, value in [("<!--AVATAR-->",avatar), ("<!--BARS-->","<i><b></b></i>"*len(steps)), ("/*DATA*/", data)]:
    assert html.count(key) == 1
    html = html.replace(key,value)
(base / "presentation.html").write_text(html,encoding="utf-8")
