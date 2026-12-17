# SPDX-License-Identifier: MIT
import os

LINE = (
    "Effective immediately, I resign: my final performance review "
    "is shredded in your litter box, signed in pawprints you "
    "cannot unfile."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
