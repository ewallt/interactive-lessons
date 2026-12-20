import test from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {identity, apply} from '../subjects/mathematics/galois/models/cubic.js'
import {sequence} from '../subjects/mathematics/galois/lessons/conjugating-a-rotation/model.js'
import {point} from '../components/complex-plane/view.js'

const base = 'subjects/mathematics/galois/lessons/conjugating-a-rotation/'
const steps = JSON.parse(readFileSync(base+'lesson.json'))
const expected = [[0,1,2],[0,2,1],[1,0,2],[2,0,1],[2,0,1]]
test('guided sequence, comparison starts from identity', () => {
  const rows = sequence(steps)
  assert.deepEqual(rows.map(r=>r.state),expected)
  assert.deepEqual(rows.at(-1).from,identity)
})
test('every state of S3 respects the group relations', () => {
  const states = new Map([['012',identity]])
  for(const s of states.values()) {
    for(const op of ['c','s1','s2']) {
      const next = apply(s,op)
      assert.deepEqual([...next].sort(),identity)
      states.set(next.join(''),next)
    }
    assert.deepEqual(['c','c'].reduce(apply,s),s)
    assert.deepEqual(['s1','s1','s1'].reduce(apply,s),s)
    assert.deepEqual(['c','s1','c'].reduce(apply,s),apply(s,'s2'))
  }
  assert.equal(states.size,6)
})
test('actual controller and views with a minimal DOM',async () => {
  const html = readFileSync(base+'index.html','utf8')
  const nodes = {}
  for(const [,id] of html.matchAll(/ id="([^"]+)"/g)) {
    nodes[id] = {setAttribute(key,value){this[key]=value}}
  }
  const ops = ['c','s1','s2'].map(op=>({dataset:{op},textContent:op}))
  let table = []
  nodes.rows.replaceChildren = ()=>{table=[]}
  nodes.rows.insertRow = ()=>{
    const cells = []
    table.push(cells)
    return {insertCell(){const cell={};cells.push(cell);return cell}}
  }
  global.document = {getElementById:id=>nodes[id],querySelector:()=>({}),
    querySelectorAll:q=>q==='[data-op]'?ops:[{},{},{}]}
  global.fetch = async ()=>({ok:true,json:async()=>steps})
  global.matchMedia = ()=>({matches:false})
  global.cancelAnimationFrame = ()=>{}
  global.requestAnimationFrame = cb=>cb(performance.now()+2000)
  await import('../'+base+'controller.js')
  await new Promise(resolve=>setImmediate(resolve))
  function check(k){
    assert.deepEqual(['white','yellow','red'].map(id=>nodes[id].transform),
      expected[k].map(i=>'translate('+point(i).join(' ')+')'))
    const images=expected[k].map(i=>['x','ωx','ω²x'][i])
    assert.deepEqual(table.at(-1).slice(1).map(cell=>cell.textContent),images)
  }
  check(0)
  for(let k=1;k<=4;k++){nodes.next.onclick();check(k);nodes.again.onclick();check(k)}
  nodes.back.onclick();check(3)
  nodes.explore.onclick();check(0)
  for(const i of [0,1,0]) ops[i].onclick()
  check(3)
  nodes.undo.onclick();check(2)
  nodes.reset.onclick();check(0)
  ops[2].onclick();check(4)
  nodes.study.onclick();check(3)
  nodes.next.onclick();nodes.next.onclick();check(0)
})
