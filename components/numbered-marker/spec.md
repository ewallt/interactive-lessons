# Numbered marker

move(marker, [x,y]) accepts an SVG group and a finite pair in viewBox coordinates. It sets only the translation, preserving numeral and fill. The caller owns identity and provides the equivalent table. Example: move(group,[268,140]) places the original marker at the rightmost root. Check that exchanging two positions preserves both numbers.
