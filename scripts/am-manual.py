# hand lists for am-tables.py (exec'd inside it)
# drops: whole lines that are junk by a plate verdict or a high-confidence OCR-table row the generic rule does not catch
EXTRA_DROPS.update({(742, 12): 'Latin-column leak, no Greek lost (IMAGE-CHECK p0742.12 verdict R, BIM HARV continuous)',
                    (674, 55): 'noise at the foot of the column (OCR table am-025, high)', (674, 56): 'noise at the foot of the column (OCR table am-025, high)',
                    (711, 51): 'leaked marks at the foot of the page (OCR table am-033 p0711.51, high); the word κατανόησιν continues on p712'})
