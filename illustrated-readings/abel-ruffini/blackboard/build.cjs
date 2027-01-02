const fs = require('node:fs'), assert = require('node:assert/strict');
const katex = require('katex'), book = require('./boards.json');
const read = f => fs.readFileSync(__dirname+'/'+f,'utf8');
const esc = s => s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
assert.equal(katex.version,'0.16.22');
assert.match(book.key,/^[a-z0-9-]+$/);
const dist = __dirname+'/node_modules/katex/dist/';
const css = fs.readFileSync(dist+'katex.min.css','utf8').replace(/src:url\((fonts\/[^)]+woff2)\)[^}]+/g,
  (_,p)=>'src:url(data:font/woff2;base64,'+fs.readFileSync(dist+p).toString('base64')+') format("woff2")');
function render(tokens) {
  assert(tokens.length);
  return tokens.map(t=>{
    if(typeof t==='string') return esc(t);
    if(t.em) return '<em>'+esc(t.em)+'</em>';
    assert(t.tex && t.raw);
    const formula=katex.renderToString(t.tex,{strict:'ignore',throwOnError:true,trust:false});
    return '<span class="'+(t.display?'eq':'m')+'" data-raw="'+esc(t.raw)+'">'+formula+'</span>';
  }).join('');
}
let n=0, id=0, cards='', parts='', options='';
book.parts.forEach((part,j)=>{
  assert(part.boards.length && part.name);
  parts+='<option value="'+n+'">'+String(j+1).padStart(2,'0')+' · '+esc(part.name)+'</option>';
  for(const board of part.boards){
    assert(['','airy','dense'].includes(board.density));
    const label=board.blocks[0].head.map(t=>typeof t==='string'?t:t.em||t.raw).join('').slice(0,52);
    options+='<option value="'+n+'">'+(++n)+'. '+esc(label)+'</option>';
    cards+='<article data-part="'+j+'" aria-label="Board '+n+'" class="'+board.density+'"><div class="notes">';
    for(const b of board.blocks){
      assert.equal(b.id,++id);
      cards+='<section data-slide="'+id+'"><h2>'+render(b.head)+'</h2>';
      if(b.support) cards+='<p>'+render(b.support)+'</p>';
      cards+='</section>';
    }
    cards+='</div></article>';
  }
});
const lines=book.underline.map(i=>{
  assert(Number.isInteger(i)&&i>=1&&i<=id);
  return '[data-slide="'+i+'"] .eq';
}).join(',') || '.no-underline-target';
const values={CSS:css,TITLE:esc(book.title),BROWSER:esc(book.browserTitle),KEY:book.key,
  FIRST:esc(book.parts[0].name),TOTAL:n,PARTS:parts,CARDS:cards,OPTIONS:options,LINES:lines};
const result=read('reader.template').replace(/@@([A-Z]+)/g,(_,name)=>{assert(name in values);return values[name]});
fs.writeFileSync(process.argv[2] || 'preview.html',result);
console.log(book.parts.length+' sections, '+n+' boards, '+id+' blocks');
