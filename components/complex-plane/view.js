export function point(index, count = 3, radius = 98, cx = 170, cy = 140) {
  const angle = 2 * Math.PI * index / count
  return [cx + radius * Math.cos(angle), cy - radius * Math.sin(angle)]
}
