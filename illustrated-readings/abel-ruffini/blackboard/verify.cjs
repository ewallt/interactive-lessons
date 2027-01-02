const assert=require('node:assert/strict'), fs=require('node:fs'), {JSDOM}=require('jsdom');
const read=f=>fs.readFileSync(f,'utf8');
const page=read('preview.html');
assert.equal(page===read('index.html'),true,'Rebuild differs from frozen HTML');
const source=new JSDOM(read('../Abel-Ruffini.xml'),{contentType:'text/xml'}).window.document;
const win=new JSDOM(page,{runScripts:'dangerously',url:'https://example.org/'}).window;
const d=win.document, byId=s=>d.getElementById(s);
const blocks=[...d.querySelectorAll('section')], original=[...source.querySelectorAll('slide')];
assert.equal(blocks.length,144);
assert.equal(original.length,144);
assert.equal(d.querySelectorAll('.katex').length,382);
assert.equal(d.querySelectorAll('.katex-error').length,0);
blocks.forEach((b,i)=>{
  const copy=b.cloneNode(true);
  copy.querySelectorAll('[data-raw]').forEach(e=>e.replaceWith(e.dataset.raw));
  assert.deepEqual([...copy.children].map(t=>t.textContent),[...original[i].children].map(t=>t.textContent));
  assert.equal(+b.closest('article').dataset.part,[...source.querySelectorAll('section')].indexOf(original[i].parentElement));
});
const count=i=>assert.equal(byId('num').textContent,i+' / 73');
assert.equal(byId('sections').length,14);
assert.equal(byId('picker').length,73);
for(let i=1;i<=73;i++){count(i);byId('next').click()}
for(let i=73;i>=1;i--){count(i);byId('prev').click()}
for(const id of ['sections','picker']){
  const picker=byId(id);
  for(const opt of picker.options){picker.value=opt.value;picker.onchange();count(1+Number(opt.value))}
}
console.log('Exact rebuild, original text and section order, math count and controls passed.');
