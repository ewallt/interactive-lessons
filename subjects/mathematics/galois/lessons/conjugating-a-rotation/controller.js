import {sequence} from './model.js'
import {render, el} from './view.js'

async function start() {
  const response = await fetch('./lesson.json')
  if (!response.ok) throw Error('Lesson unavailable')
  const steps = sequence(await response.json())
  const moves = [{label:'Start'}]
  let k = 0, free = false
  function show(animate = false) {
    render(free ? sequence(moves) : steps.slice(0,k+1),free,animate,steps.length)
  }
  el('study').onclick = () => { free = false; show() }
  el('explore').onclick = () => { free = true; show() }
  el('next').onclick = () => { k = (k+1)%steps.length; show(k>0) }
  el('back').onclick = () => { k = Math.max(0,k-1); show() }
  el('again').onclick = () => show(true)
  for (const button of document.querySelectorAll('[data-op]')) {
    button.onclick = () => {
      moves.push({action:button.dataset.op, label:button.textContent})
      show(true)
    }
  }
  el('undo').onclick = () => { if (moves.length>1) moves.pop(); show() }
  el('reset').onclick = () => { moves.length=1; show() }
  show()
}
start().catch(error => {
  el('desc').textContent = 'Could not load the lesson. Open it through the local web server described in README.md.'
  console.error(error)
})
