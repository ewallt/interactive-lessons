# Permutation table

renderRows(body, history, roots) replaces the HTML table body. Each chronological record contains a plain-text label and an array of valid zero-based root indices in original input order. The caller supplies headers. An empty history clears the body. For [2,0,1] expect the third, first and second labels in that order. Render text literally.
