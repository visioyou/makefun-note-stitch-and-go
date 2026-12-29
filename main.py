"""Note entry: Stitch & Go.

Why the note carries the work: the Half text alone looks finished,
but it would embarrass Dina (the stain), over-promise the oiled
zipper, and miss who actually collects the bag. The note holds the
invisible context — say nothing about the stain, ask for blue claim
tag 17 if her mother comes, offer a free zipper replacement next
week instead of a discount, send before 5 for the 6am class. That is
the difference between 4/10 and 9/10, and why the person took the
work done with the note.
"""

import os

ENTRY = """Job: Write the ready-for-pickup text for Dina's repaired school bag at Stitch & Go, sent before 5pm, with price and closing time.

Half: 'Hi Dina, good news — your bag is fixed and ready at Stitch & Go. The torn strap is sewn and reinforced, so it should hold your books again. Total is Rp35.000, pay at the counter. We're open until—'

Note: Dina asked at 11:20 not to mention the stain on the front pocket — she's embarrassed; say 'cleaned up' only if she asks. She pays cash, exact change ready. Her mother collects if Dina is at tutoring after 4; ask for the blue claim tag, number 17. Don't promise the zipper: we oiled it, not replaced it, and it still catches at the corner. If she complains, offer free zipper replacement next week, not a discount today — owner said no discounts on repair week. Send before 5 because she needs it for tomorrow's 6am class.

With note: 9/10. Without: 4/10.

The person took the work done with the note."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
