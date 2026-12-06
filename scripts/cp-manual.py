# hand patches for cp-tables.py (exec'd inside it: MANUAL is a list of (page, line, from, to, why)).  `from` is matched on the line AFTER the band strip and the removal of note calls.
# Maximus, Computus ecclesiasticus (2026-12-06).
RR = 'image-check R / plate (kt-apply NOT FOUND): '
MANUAL += [
 (618, 25, 'τὰ ιΘʹ τῆς', 'τὰ ιθʹ τῆς', RR + 'ιΘʹ → ιθʹ (lower-case θ, p0618.25 first)'),
 (618, 25, 'ἀπὸ ιΘʹ τὴν', 'ἀπὸ ιθʹ τὴν', RR + 'ιΘʹ → ιθʹ (p0618.25 second)'),
 (638, 45, 'ἐννεακαιδεκαετηρίδαψηφιζομένης', 'ἐννεακαιδεκαετηρίδα ψηφιζομένης', RR + 'lost space (the article τὸν stands at the end of p0638.44)'),
 (646, 80, 'ΗΘʹ ἐν τῷ τοῦ ἘΖεκία ἔτει', 'Ἡ θʹ ἐν τῷ τοῦ Ἐζεκία ἔτει', RR + 'Ἡ θʹ, Ἐζεκία (plate=)'),
 # p0630.50 / .52: our loss; the plate prints the lines kt-apply wrote with « / » for the line breaks (the join «πρώ- / την» ends where p0630.51 opens with «την»)
 (630, 50, 'Καὶ ταύτας τὰς / εἰρημένας τῆς σελήνης ἐπακτάς· ἃς ἔχουσα, καθὼς / ἔφην, εὑρίσκεται κατὰ τὴν εἰρημένην τριακάδα πρώ- / την',
           'Καὶ ταύτας τὰς εἰρημένας τῆς σελήνης ἐπακτάς· ἃς ἔχουσα, καθὼς ἔφην, εὑρίσκεται κατὰ τὴν εἰρημένην τριακάδα πρώ-', RR + 'the plate prints the text our Kraken lost (IMAGE-CHECK-B sheet 24 plate=); line breaks closed'),
 (630, 52, 'καὶ τὰς ἀπομενούσας τὴν / σελήνην γινώσκομεν. Ταῦτα καὶ περὶ τῆς τῶν ἐπ- / ακτῶν', 'καὶ τὰς ἀπομενούσας τὴν σελήνην γινώσκομεν. Ταῦτα καὶ περὶ τῆς τῶν ἐπ-', RR + 'the plate prints the text our Kraken lost; the word «ἐπ-|ακτῶν» continues on p0630.53'),
(644, 57, 'ὐχοσίας', 'Ὑχοσίας', RR + 'the plate prints a capital Υ with breathing (IMAGE-CHECK p0644.57, M: Migne misprint for Ὀχοζίας, cruces page); Kraken had a lower-case initial'),
]
MANUAL = [m for m in MANUAL if m is not None]
