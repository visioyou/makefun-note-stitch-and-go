import os

ENTRY = """Job: Write the ready-for-pickup text for Dina's repaired school bag at Stitch & Go, sent before 5pm, with price and closing time.
Half: 'Hi Dina, good news — your bag is fixed and ready at Stitch & Go. The torn strap is sewn and reinforced, so it should hold your books again. Total is Rp35.000, pay at the counter. We're open until—'
Note: Dina asked at 11:20 not to mention the stain on the front pocket — she's embarrassed; say 'cleaned up' only if she asks. She pays cash, exact change ready. Her mother collects if Dina is at tutoring after 4; ask for the blue claim tag, number 17. Don't promise the zipper: we oiled it, not replaced it, and it still catches at the corner. If she complains, offer free zipper replacement next week, not a discount today — owner said no discounts on repair week. Send before 5 because she needs it for tomorrow's 6am class.
With note: 9/10. Without: 4/10.
The person took the work done with the note."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
