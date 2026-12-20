export function renderRows(body, history, roots) {
  body.replaceChildren()
  for (const {label, state} of history) {
    const row = body.insertRow()
    row.insertCell().textContent = label
    for (const index of state) row.insertCell().textContent = roots[index]
  }
}
