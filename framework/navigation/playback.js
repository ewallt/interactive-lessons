// One active transition per view. Replaying never advances the model.
export function playback(duration = 1600) {
  let frame
  return (paint, animate) => {
    cancelAnimationFrame(frame)
    if (!animate || matchMedia('(prefers-reduced-motion: reduce)').matches) return paint(1)
    const start = performance.now()
    function tick(now) {
      const t = Math.max(0, Math.min(1, (now - start) / duration))
      paint((1 - Math.cos(Math.PI * t)) / 2)
      if (t < 1) frame = requestAnimationFrame(tick)
    }
    tick(start)
  }
}
