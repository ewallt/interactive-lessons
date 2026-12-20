import {point} from '../../../../../components/complex-plane/view.js'
import {move} from '../../../../../components/numbered-marker/view.js'
import {renderRows} from '../../../../../components/permutation-table/view.js'
import {playback} from '../../../../../framework/navigation/playback.js'
import {roots} from '../../models/cubic.js'

export const el = id => document.getElementById(id)
const dots = ['white','yellow','red'].map(el)
const play = playback()

function path(j, op, t) {
  if (op === 's1') return point(j + t)
  if (op === 's2') return point(j - t)
  if (!j || !op) return point(j)
  const [x,y] = point(j)
  return [x + (j === 1 ? -24 : 24) * Math.sin(Math.PI*t), 140 + (y-140)*Math.cos(Math.PI*t)]
}

export function render(history, free, animate, total) {
  const k = history.length - 1
  const step = history[k]
  const images = step.state.map((v,i) => (i+1)+' ↦ '+roots[v]).join('　')
  el('guided').hidden = free
  el('free').hidden = !free
  el('study').setAttribute('aria-pressed', String(!free))
  el('explore').setAttribute('aria-pressed', String(free))
  el('count').textContent = free ? 'Moves · '+k : (k+1)+' / '+total
  el('title').textContent = free ? 'Try a sequence' : step.title
  el('desc').textContent = free ? 'Each operation acts on the current positions. Try c, then s₁, then c. Compare the result with s₂ from a fresh start.' : step.description
  el('eq').textContent = free ? images : step.equation
  el('formula').hidden = free
  el('next').textContent = step.next || 'Continue'
  el('again').disabled = el('back').disabled = el('undo').disabled = el('reset').disabled = !k
  el('axis').setAttribute('opacity', step.action === 'c' ? 1 : 0)
  document.querySelectorAll('#formula span').forEach((s,i) => s.className = k === 3-i ? 'active' : '')
  el('result').textContent = k === total-1 ? ' = s₂' : ''
  renderRows(el('rows'), history, roots)
  document.querySelector('caption').textContent = free ? 'Images after each move' : 'Images by original root'
  play(t => dots.forEach((dot,i) => move(dot,t===1 ? point(step.state[i]) : path(step.from[i],step.action,t))), animate)
}
