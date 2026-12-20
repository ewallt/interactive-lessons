// Column i tracks the image of ω^i x. Values are exponents modulo 3.
export const roots = ['x', 'ωx', 'ω²x']
export const identity = Object.freeze([0, 1, 2])
const actions = {
  c: i => (3 - i) % 3,
  s1: i => (i + 1) % 3,
  s2: i => (i + 2) % 3
}
export function apply(state, action) {
  if (!Object.hasOwn(actions, action)) throw Error('Unknown operation')
  return state.map(actions[action])
}
