const page = document.querySelector('#page')
const groups = [[1,10,'What radicals would imply'],[11,12,'Why S₅ is nonsolvable'],[13,13,'Where S₅ occurs'],[14,14,'The conclusion']]
const modes = {map:'Proof map',study:'Study',review:'Review'}
const drill = '../../subjects/mathematics/galois/lessons/conjugating-a-rotation/'
async function start(){
  const data = await (await fetch('./course.json')).json()
  function render(){
    const [raw, id] = location.hash.slice(1).split('/')
    const mode = Object.hasOwn(modes, raw) ? raw : 'map'
    const n = data[Number(id)-1] ? Number(id) : 1
    const link = (m,i,label) => '<a href="#'+m+'/'+i+'">'+label+'</a>'
    document.querySelector('nav').innerHTML = Object.entries(modes).map(([m,label])=>
      '<a '+(m===mode?'aria-current="page"':'')+' href="#'+m+'/'+n+'">'+label+'</a>').join('')
    if(mode==='map'){
      page.innerHTML = '<p>A radical formula forces a solvable group. One quintic has the nonsolvable group S₅. Select a step to see why it follows.</p>'+
        groups.map(([lo,hi,label])=>'<section><h3>'+label+'</h3>'+
          data.slice(lo-1,hi).map(([title],i)=>link('study',lo+i,'<b>'+(lo+i)+'</b>'+title)).join('')+'</section>').join('')
    }else{
      const [title,question,hint,how,result,needs] = data[n-1]
      const uses = data.flatMap((s,i)=>s[5].includes(n)?[i+1]:[])
      const refs = (label,list)=>list.length?'<h3>'+label+'</h3>'+list.map(i=>link('study',i,i+' · '+data[i-1][0])).join(''):''
      const answer = '<article><h3>Reasoning</h3>'+how+'<h3>What this gives us</h3>'+result+'</article>'+
        '<aside>'+refs('Builds on',needs)+refs('Used in',uses)+
        ([7,11,13].includes(n)?'<h3>Related cubic example</h3><a href="'+drill+'">Conjugating a rotation</a>':'')+'</aside>'
      page.innerHTML = '<small>Step '+n+' of 14 · '+groups.find(([a,b])=>n>=a&&n<=b)[2]+'</small>'+
        (mode==='study'?'<h2>'+title+'</h2><p>'+question+'</p>'+answer:
        '<h2>'+question+'</h2><details><summary>Hint</summary><p>'+hint+'</p></details><button>Reveal reasoning</button><div hidden>'+answer+'</div>')+
        '<footer>'+(n>1?link(mode,n-1,'Previous'):'')+(n<data.length?link(mode,n+1,'Next step'):link('map',1,'Return to map'))+'</footer>'
      const reveal = page.querySelector('button')
      if(reveal) reveal.onclick = () => {
        const panel = reveal.nextElementSibling
        panel.hidden = !panel.hidden
        reveal.textContent = panel.hidden?'Reveal reasoning':'Hide reasoning'
      }
    }
    window.scrollTo(0,0)
    page.focus({preventScroll:true})
  }
  window.addEventListener('hashchange',render)
  render()
}
start().catch(()=>{page.textContent='Unable to load this proof. Reload the page to try again.'})
