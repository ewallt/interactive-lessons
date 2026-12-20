import test from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
const steps=JSON.parse(readFileSync('courses/abel-ruffini/course.json'))
test('all 14 proof steps lead to the conclusion without cycles',()=>{
  assert.equal(steps.length,14)
  const seen=new Set()
  function visit(i){
    seen.add(i)
    const row=steps[i-1]
    assert.equal(row.length,6)
    assert.ok(row.slice(0,5).every(s=>s.trim()))
    for(const dep of row[5]){assert.ok(dep>0 && dep<i);visit(dep)}
  }
  visit(14)
  assert.equal(seen.size,14)
  assert.deepEqual(steps[13][5],[10,12,13])
})
test('quintic signs and possible normal subgroup sizes',()=>{
  assert.deepEqual([-2,-1,0,1,2].map(x=>Math.sign(x**5-4*x+2)),[-1,1,1,-1,1])
  const sizes=[20,15,12,12].reduce((s,k)=>s.concat(s.map(n=>n+k)),[1])
  assert.deepEqual(sizes.filter(n=>60%n===0),[1,60])
})
