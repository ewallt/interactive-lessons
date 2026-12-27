"""Run beside scenes.xml with Python 3.9+. Uses the repository's existing player."""
from pathlib import Path
from tempfile import TemporaryDirectory
import shutil, subprocess, sys
here=Path(__file__).resolve().parent
engine=here.parents[2]/"courses/abel-ruffini/narrated-proof"
with TemporaryDirectory() as temp:
    out=Path(temp)
    for name in ['avatar.svg','build.py','player.template.html']:
        shutil.copy(engine/name,out/name)
    b=out/'build.py'
    b.write_text(b.read_text().replace('for x in lines])','for x in lines]+[html.escape(step.findtext("references",""))])'))
    p=out/'player.template.html'
    s=p.read_text()
    s=s[:s.index("article.innerHTML='<svg")]+"""article.innerHTML='<label>SCENE """+s[s.index("'+String(n+1).padStart"):]
    s=s.replace("steps[n][1]+'</p>", """steps[n][1]+'<span class="refs">'+steps[n][2]+'</span></p>""")
    s=s.replace('</style>',"""#mode{background:#efc77b;color:#081b35;padding:9px 18px;font-weight:650}
header{flex-direction:column;gap:6px;font-size:24px}
header small{text-transform:uppercase;text-align:center;letter-spacing:1.5px}
article{margin-top:4svh}h1{font-size:clamp(27px,5vw,44px)}
.refs{display:block;font:14px/1.5 system-ui;color:var(--gold);margin-top:16px}
@media(max-width:500px){main{padding:12px 0}p{font-size:19px}article{margin-top:18px}#prof{height:12svh}}
</style>""")
    s=s.replace("function voices(){\n const old=voice.value;\n voice.length=1;\n const language=voiceCfg.language.toLowerCase().split('-')[0];\n const available=synth.getVoices().filter(v=>v.lang.toLowerCase().split('-')[0]===language);\n for(const v of available)voice.add(new Option(v.name+' · '+v.lang,v.voiceURI));\n const choice=available.find(v=>v.name===voiceCfg.voice&&v.lang===voiceCfg.language)||available.find(v=>v.name===voiceCfg.voice);\n if(prefer&&choice){voice.value=choice.voiceURI;return}\n voice.value=old;if(voice.selectedIndex<0)voice.selectedIndex=0\n}\nif(supported){voices();synth.addEventListener('voiceschanged',voices)}\n","function voices(){\n const old=voice.value;\n const available=synth.getVoices().filter(v=>/^en([-_]|$)/i.test(v.lang));\n if(!available.length)return;\n voice.length=1;\n for(const v of available)voice.add(new Option(v.name+' · '+v.lang,v.voiceURI));\n const matches=available.filter(v=>/\\bdaniel\\b/i.test(v.name+' '+v.voiceURI));\n const choice=matches.find(v=>v.name==='Daniel'&&/^en[-_]gb$/i.test(v.lang))||matches[0];\n voice.value=prefer&&choice?choice.voiceURI:old;\n if(voice.selectedIndex<0)voice.selectedIndex=0;\n}\nif(supported){voices();synth.addEventListener('voiceschanged',voices);\n for(const delay of [300,1200,3000])setTimeout(()=>{if(prefer)voices()},delay);\n window.addEventListener('pageshow',()=>{if(prefer)voices()})}\n")
    s=s.replace("const v=synth.getVoices().find","if(prefer)voices();\n const v=synth.getVoices().find")
    p.write_text(s)
    subprocess.run([sys.executable,str(b),str(here/'scenes.xml'),'-o',str(here/'index.html')],check=True)
