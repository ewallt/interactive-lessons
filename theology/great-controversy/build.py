from pathlib import Path
import re, json, html, xml.etree.ElementTree as ET
base=Path(__file__).resolve().parent
root=ET.parse(base/'presentation.xml').getroot()
cfg=json.loads('''{"heading":"Behold Your God","subject":"How evil arose and how it is defeated","transition":"unfold","background":"#081b35","gold":"#efc77b","text":"#fff6e2","commentColor":"#ffe6b5","lineMs":850,"foldDelayMs":610,"foldMs":1200,"silent":{"revealMs":3800,"stepMs":17800},"narration":{"voice":"Daniel","language":"en-GB","rate":1,"pauseAfterStatementMs":550,"commentAfterRevealMs":1050,"pauseAfterCommentMs":1400},"avatar":{"gesture":"raise-pointer","cue":"reveal","durationMs":1300,"leadMs":0,"mouth":"animate-while-speaking","visible":"yes"}}''')
cfg['playback']=root.get('playback','silent')
if cfg['playback'] not in ('silent','choice'):
    raise ValueError('playback must be silent or choice')
cfg['narration'].update(voice=root.attrib['voice'], language=root.attrib['language'], commentaryVoice=root.attrib['commentaryVoice'], commentaryLanguage=root.attrib['commentaryLanguage'])
def narration(scene,part,value):
    custom=scene.findtext(f"say[@part='{part}']")
    if custom: return custom.strip()
    for word in root.findall('pronunciations/word'):
        value=re.sub(r'\b'+re.escape(word.get('written'))+r'\b',word.get('spoken'),value)
    return value
sections=root.findall('section')
display,spoken,timing=[],[],[]
story=['# Behold Your God','*How evil arose and how it is defeated*','Working theological interpretation. Scripture quotations use the KJV. The audio modernizes two expressions in James 1:15 and John 14:8. The displayed quotations retain the KJV wording. Notes identify passages for study, including interpretive applications.']
notes=[]
for i,section in enumerate(sections,1):
    heading=str(i)+'. '+section.attrib['title']
    story.append('## '+heading)
    for scene in section:
        point,comment,refs=[scene.findtext(k).strip() for k in ('point','comment','references')]
        assert point and comment and refs
        display.append([html.escape(point),html.escape(comment),html.escape(refs),heading])
        spoken.append([narration(scene,'point',point),narration(scene,'comment',comment)])
        reveal=max(3600,len(point.split())*440)
        timing.append([reveal,reveal+max(10500,3300+len(comment.split())*420)])
        story.append(point+' '+comment+'[^'+str(len(display))+']')
        notes.append('[^'+str(len(display))+']: '+refs)
assert len(sections)==14 and len(display)==44
story+=['## Reading notes','The Lucifer reading of Isaiah 14 and Ezekiel 28 follows Adventist typology. The contrast between angelic and human perspectives is a synthesis. The argument from risk to an outcome that was not settled beforehand, the extension of enemy love to all divine action, the interrupted development of 1888 and the relationship between the heart and the close of intercession are theological proposals for review.','PP = Patriarchs and Prophets · SC = Steps to Christ · DA = The Desire of Ages · GC = The Great Controversy · GCB = General Conference Bulletin · TM = Testimonies to Ministers and Gospel Workers · 1SM = Selected Messages, book 1 · COL = Christ’s Object Lessons · EW = Early Writings.']+notes
(base/'storyline.md').write_text('\n\n'.join(story)+'\n',encoding='utf8')
data=json.dumps([display,spoken,cfg,timing],ensure_ascii=False).replace('<',r'\u003c')
source=(base/'player.template.html').read_text(encoding='utf8')
(base/'index.html').write_text(source.replace('__DATA__',data).replace('__BARS__','<i><b></b></i>'*len(display)),encoding='utf8')
print(len(display),sum(len(x.split()) for pair in spoken for x in pair),sum(x[1] for x in timing))
