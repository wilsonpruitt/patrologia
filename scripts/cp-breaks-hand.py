# hand-placed paragraph starts: BREAKS_EXTRA += [((page, line), 'para')]
BREAKS_EXTRA += [((633, 43), 'para')]      # the closing address of Part I («Ἀλλ᾿ ἔχων, θεοφύλακτε δέσποτα …»: its own paragraph in the English)
BREAKS_EXTRA += [((643, 44), 'para')]      # «Χρόνων ἀρίθμησις καὶ ὁμάς.» (the heading of the list)
BREAKS_EXTRA += [((639, 3), 'para')]      # the closing address of Part II
BREAKS_EXTRA += [((631, 1), 'para')]      # heading of ch. 29 (the previous page's last line does not end with a stop)
BREAKS_EXTRA += [(k, 'para') for k in [(646, 88), (646, 90), (646, 94), (646, 98), (646, 101), (646, 104), (646, 107), (647, 1), (647, 5), (647, 9), (647, 14), (647, 18), (647, 21), (647, 24), (647, 27), (647, 30), (647, 33)]]      # the closing heading and the dated events: one paragraph each
