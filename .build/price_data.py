"""The published figures (rule 25) and how each language writes a sum, shared since 2026-12-03 by
/prices/'s board (gen_docs) and the service pages that repeat a figure (gen_pages: /web-design/'s
steps). A data module: importing it does nothing."""

# The figures on /prices/, in euros, and nowhere else as numbers (rule 25). docs*.py
# holds the words around them; js/prices.js reads them off data-cost and adds.
# (cost, per, from): per is how it repeats, from says it is a starting price.
PRICES = {"site": (400, 800, 1600),
          "adds": ((700, "once", False), (300, "month", False), (80, "once", True), (120, "once", False),
                   (40, "page", False), (400, "month", True))}

MONEY = {"en": ("€{n}", ","), "it": ("{n} €", "."), "sq": ("{n} €", ".")}


def money(n, lang):
    pattern, sep = MONEY[lang]
    return pattern.replace("{n}", f"{n:,}".replace(",", sep))
