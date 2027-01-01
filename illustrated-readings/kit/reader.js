(()=>{
const root=document.getElementById('illustrated-reader'),track=root.querySelector('div'),count=root.querySelector('header small'),picker=root.querySelector('select');
const total=track.children.length, groups=[], positions=families.map(()=>0);
starts.forEach((first,i)=>{
 const length=(starts[i+1]??total+1)-first;
 const views=Math.max(1,Math.round(length/4.5)), f=i%families.length;
 for(let j=0;j<views;j++){
  const id=families[f][positions[f]++ % families[f].length];
  const size=Math.floor(length/views)+(j<length%views?1:0);
  for(let k=0;k<size;k++)groups.push(id);
 }
});
// Measure support in its usual style before joining short text to the headline.
const pairs=Array.from(track.querySelectorAll('article > p'),p=>({
 p, slide:p.parentElement, h:p.previousElementSibling
}));
function fitLines(){
 for(const {slide} of pairs)slide.classList.remove('flow');
 const candidates=pairs.filter(({p})=>p.getBoundingClientRect().height < 1.5*parseFloat(getComputedStyle(p).lineHeight))
  .map(({slide,h})=>({slide,size:getComputedStyle(h).fontSize,dash:h.textContent.endsWith('—')}));
 const limit=Math.min(track.clientHeight,window.innerHeight-track.offsetTop);
 for(const {slide,size,dash} of candidates){
  slide.style.setProperty('--heading',size);
  slide.classList.toggle('dash',dash);
  slide.classList.add('flow');
 }
 const overflow=candidates.filter(({slide})=>slide.scrollHeight>limit+1 || slide.scrollWidth>slide.clientWidth+1);
 for(const {slide} of overflow)slide.classList.remove('flow');
}
fitLines();
window.addEventListener('resize',fitLines);
if(document.fonts)document.fonts.ready.then(fitLines);
const current=()=>Math.max(0,Math.min(total-1,Math.round(track.scrollLeft/track.clientWidth)));
let last=-1,painting;
function update(){
 const n=current();
 if(last===n)return;
 last=n;
 count.textContent=(n+1)+' / '+total;
 picker.value=String(n);
 const next=document.getElementById(groups[n]);
 if(next!==painting){
  if(painting)painting.hidden=true;
  next.hidden=false;
  painting=next;
 }
}
function move(d){
 const n=Math.min(total-1,Math.max(0,current()+d));
 track.scrollTo({left:n*track.clientWidth,behavior:'instant'});
 update();
}
picker.onchange=()=>move(Number(picker.value)-current());
track.onscroll=update;
let start=null;
track.onpointerdown=e=>{start=e.clientX};
track.onpointercancel=()=>{start=null};
track.onclick=e=>{
 if(start===null||Math.abs(start-e.clientX)>10)return;
 start=null;
 move(e.clientX-track.getBoundingClientRect().left<track.clientWidth/2?-1:1)
};
document.addEventListener('keydown',e=>{
 if(e.target===picker)return;
 if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();move(e.key==='ArrowRight'?1:-1)}
});
update();
})();
