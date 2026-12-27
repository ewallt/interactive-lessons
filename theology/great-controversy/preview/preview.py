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
    p.write_text(s)
    subprocess.run([sys.executable,str(b),str(here/'scenes.xml'),'-o',str(here/'index.html')],check=True)
