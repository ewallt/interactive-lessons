import {identity, apply} from '../../models/cubic.js'

export function sequence(steps) {
  let state = identity
  return steps.map(step => {
    const from = step.reset ? identity : state
    state = step.action ? apply(from, step.action) : from
    return {...step, from, state}
  })
}
