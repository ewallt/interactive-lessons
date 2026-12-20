export function move(marker, [x, y]) {
  marker.setAttribute('transform', 'translate(' + x + ' ' + y + ')')
}
