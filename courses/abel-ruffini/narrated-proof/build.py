"""Generate one self-contained presentation from a UTF-8 XML file."""
import argparse
import html
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

BASE = Path(__file__).resolve().parent
DEFAULTS = {
    "heading": "", "subject": "", "transition": "unfold",
    "background": "#081b35", "gold": "#efc77b", "text": "#fff6e2",
    "commentColor": "#ffe6b5", "lineMs": 850, "foldDelayMs": 610, "foldMs": 1200,
    "silent": dict(revealMs=3600, stepMs=12500),
    "narration": dict(voice="device-default", language="en-US", rate=1.0,
                      pauseAfterStatementMs=550, commentAfterRevealMs=1050,
                      pauseAfterCommentMs=1400),
    "avatar": dict(gesture="raise-pointer", cue="reveal", durationMs=1300,
                   leadMs=0, mouth="animate-while-speaking", visible="yes")
}

def settings(node, defaults):
    attrs = {} if node is None else node.attrib
    extra = attrs.keys() - defaults.keys()
    if extra:
        raise ValueError(f"Unknown presentation attributes: {extra}")
    result = {}
    for key, default in defaults.items():
        if isinstance(default, dict):
            children = [] if node is None else node.findall(key)
            if len(children) > 1 or key in attrs:
                raise ValueError(f"Use one <{key}> element")
            result[key] = settings(children[0] if children else None, default)
        else:
            value = type(default)(attrs.get(key, default))
            if key.endswith("Ms") and value < 0:
                raise ValueError(f"Negative {key}")
            result[key] = value
    if node is not None:
        for child in node:
            if not isinstance(defaults.get(child.tag), dict):
                raise ValueError(f"Unknown presentation element: {child.tag}")
    return result

def build(source, output):
    root = ET.parse(source).getroot()
    title = root.findtext("title", "").strip()
    steps = root.findall("steps/step")
    if not title or not steps or len(root.findall("presentation")) > 1:
        raise ValueError("Provide a title, steps and at most one presentation")
    film = root.findall("film/scene")
    if film:
        data = [[int(x.attrib["step"]), int(x.attrib["seconds"]), x.attrib["title"],
                 [line.text for line in x.findall("line")], x.findtext("caption")] for x in film]
        assert sorted(set(x[0] for x in data)) == [int(step.attrib["id"]) for step in steps]
        template = BASE / "film.template.html"
        if output.suffix.lower() != ".html" or output.resolve() == template.resolve():
            raise ValueError("Choose a separate HTML output")
        payload = json.dumps(data, ensure_ascii=False).replace("<", r"\u003c")
        output.write_text(template.read_text(encoding="utf-8").replace("/*FILM*/", payload), encoding="utf-8")
        return
    cfg = settings(root.find("presentation"), DEFAULTS)
    silent, speech, avatar = (cfg[k] for k in ("silent","narration","avatar"))
    for field, allowed in [
        (cfg["transition"], ("unfold","fade","instant")),
        (avatar["gesture"], ("raise-pointer","none")),
        (avatar["cue"], ("step","reveal")),
        (avatar["visible"], ("yes","no")),
        (avatar["mouth"], ("animate-while-speaking","still"))]:
        if field not in allowed:
            raise ValueError(f"Expected one of {allowed}, got {field}")
    if not 0.5 <= speech["rate"] <= 2 or not speech["language"].strip():
        raise ValueError("Set a speech language and rate between 0.5 and 2")
    if not min(cfg["lineMs"], cfg["foldMs"], avatar["durationMs"]):
        raise ValueError("Animation durations must be positive")
    animation = {"unfold":max(cfg["lineMs"],cfg["foldDelayMs"]+cfg["foldMs"]),
                 "fade":cfg["foldMs"],"instant":0}[cfg["transition"]]
    display, spoken, timing = [], [], []
    for i, step in enumerate(steps, 1):
        if step.get("id") != str(i):
            raise ValueError(f"Expected step {i}")
        parts = ("statement","comment")
        lines = [step.findtext(k,"").strip() for k in parts]
        if not all(lines) or any(len(step.findall(k))!=1 for k in parts):
            raise ValueError(f"Step {i} needs one statement and one comment")
        overrides = {}
        for say in step.findall("say"):
            key = say.get("part")
            if key not in parts or key in overrides or not (say.text or "").strip():
                raise ValueError(f"Invalid speech override at step {i}")
            overrides[key] = say.text.strip()
        display.append([html.escape(x) for x in lines])
        spoken.append([overrides.get(k,line) for k,line in zip(parts,lines)])
        reveal, end = [int(step.get(k,silent[k])) for k in ("revealMs","stepMs")]
        if reveal + speech["commentAfterRevealMs"] >= end:
            raise ValueError(f"Step {i} narration cue must precede its end")
        if reveal < 0 or end <= reveal+animation:
            raise ValueError(f"Step {i} ends before the comment can be read")
        timing.append([reveal,end])
    template = (BASE/"player.template.html").read_text(encoding="utf-8")
    for key in ("background", "gold", "text", "commentColor"):
        if not re.fullmatch(r"#[0-9A-Fa-f]{6}",cfg[key]):
            raise ValueError(f"Invalid color for {key}")
    colors = dict(zip(("#081b35","#efc77b","#fff6e2","#ffe6b5"),
                      [cfg[k] for k in ("background","gold","text","commentColor")]))
    template = re.sub("|".join(colors),lambda m:colors[m[0]],template)
    data = json.dumps([display,spoken,cfg,timing],ensure_ascii=False).replace("<",r"\u003c")
    tokens = {"<!--TITLE-->":html.escape(title),"<!--HEADING-->":html.escape(cfg["heading"] or title),
              "<!--SUBJECT-->":html.escape(cfg["subject"]),
              "<!--AVATAR-->":(BASE/"avatar.svg").read_text(encoding="utf-8"),
              "<!--BARS-->":"<i><b></b></i>"*len(steps),"/*DATA*/":data}
    for key in tokens:
        if template.count(key)!=1:
            raise ValueError(f"Template must contain {key} once")
    result = re.sub("|".join(map(re.escape,tokens)),lambda m:tokens[m[0]],template)
    if output.suffix.lower() != ".html" or output.resolve() in (source.resolve(),(BASE/"player.template.html").resolve()):
        raise ValueError("Choose a separate .html output file")
    output.write_text(result,encoding="utf-8")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source",type=Path,nargs="?",default=BASE/"proof.xml")
    parser.add_argument("-o","--output",type=Path,default=BASE/"index.html")
    args = parser.parse_args()
    build(args.source,args.output)
