"""Check generated presentations with a simulated browser clock and speech."""
from pathlib import Path
import subprocess
import tempfile
from build import BASE, build

before = r"""
const assert=require('node:assert/strict');
const el=()=>({style:{setProperty(){}},classList:{add(){},remove(){},toggle(){}},removeAttribute(){},querySelector:el,setAttribute(){},options:[{value:'1'},{value:'.9'}],value:'',add(){}});
const document={body:el(),querySelector:el,querySelectorAll:()=>[el(),el()],getElementById:el},restart=el(),toggle=el(),next=el(),requestAnimationFrame=()=>{},matchMedia=()=>({matches:false});
class SpeechSynthesisUtterance{constructor(x){this.text=x}}
const window={SpeechSynthesisUtterance,speechSynthesis:{speak(u){u.onstart()},cancel(){},getVoices:()=>[],addEventListener(){},pause(){},resume(){}}};
"""
after = r"""
talk.onclick();
for(let k=0;k<steps.length;k++){
 assert.equal(n,k);assert.equal(current.text,speech[k][0]);assert.equal(current.rate,voiceCfg.rate);
 tick(last+3000);assert(!shown);current.onend();tick(last+voiceCfg.pauseAfterStatementMs);assert(shown);
 tick(last+voiceCfg.commentAfterRevealMs+1);assert.equal(current.text,speech[k][1]);
 tick(last+4000);current.onend();tick(last+voiceCfg.pauseAfterCommentMs+1);
}
assert(!active);silent.onclick();
for(let k=0;k<steps.length;k++){
 assert.equal(n,k);tick(last+reveal+1);assert(shown);tick(last+end)
}
assert(!active);restart.onclick();assert.equal(n,0);console.log(steps.length,'steps passed')
"""
with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp) / "test.html"
    for name, count in [("proof.xml", 12), ("example.xml", 2)]:
        build(BASE / name, out)
        page = out.read_text(encoding="utf-8")
        assert page.count("<i><b></b></i>") == count
        script = page.split("<script>")[1].split("</script>")[0]
        subprocess.run(["node"], input=before+script+after, encoding="utf-8", check=True)
    assert "#9be8dc" in page and "Restriction" in page
    invalid = Path(tmp) / "invalid.xml"
    invalid.write_text((BASE/"example.xml").read_text(encoding="utf-8").replace('stepMs="15000"', 'stepMs="50"'), encoding="utf-8")
    try:
        build(invalid, out)
    except ValueError as error:
        assert "Step 2" in str(error)
    else:
        raise AssertionError("Invalid timing was accepted")
