const {JSDOM}=require('jsdom'),assert=require('assert'),fs=require('fs');
const html=fs.readFileSync('index.html','utf8')
const {window:w}=new JSDOM(html,{runScripts:'dangerously',url:'https://example.org/'}),d=w.document,$=x=>d.getElementById(x),t=$('track')
Object.defineProperty(t,'clientWidth',{value:390});
function check(i){assert.equal($('count').textContent,i+' / 144');assert.equal(+$('picker').value,i);assert.equal(+$('part').querySelector('b').textContent,+t.children[i-1].dataset.section)}
for(let i=1;i<=144;i++){check(i);$('next').click()}
for(let i=144;i>=1;i--){check(i);$('prev').click()}
for(let o of $('sections').options){let v=+o.value;$('sections').value=v;$('sections').onchange();check(v)}
for(let i=1;i<=144;i++){$('picker').value=i;$('picker').onchange();check(i)}
for(let x of [30,350]){let e={clientX:x,clientY:200};t.onpointerdown(e);t.onclick(e);check(x===30?143:144)}
t.scrollLeft=390*10;t.onscroll();check(11);
d.dispatchEvent(new w.KeyboardEvent('keydown',{key:'ArrowRight'}));check(12);assert.equal(w.localStorage.getItem('abel-ruffini-144-v1'),'12')
console.log('controls pass')
