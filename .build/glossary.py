"""One word per concept, in 3 languages. A module, not a document.

Gate check 39 imports this, and every translator's brief is generated from it,
so the rule and the enforcement cannot drift apart. Banning a variant is one
line here, and it immediately fails every page that carries it.

The failure this exists to stop: 7 agents translating 7 files independently
produce 7 words for "audit". Each is defensible on its own and the site reads
like 7 people wrote it, which is exactly what a studio with one voice cannot look
like.

Register is INFORMAL throughout: tu in Italian, ti in Albanian. The English is
direct and so are the translations. watch.al, by the same author, uses voi in
Italian, and /work/iglisi-watch/ links straight there, so the difference is
visible: it is deliberate, because these are different brands and minarank's
English is the more direct of the 2.
"""

# The word we use, per concept. A translator reads this as the answer, and
# check 39 reads BANNED below as the enforcement.
TERMS = {
    #  concept                    en                   it                      sq
    "audit":            ("audit",              "audit",                "auditim"),
    "free audit":       ("free audit",         "audit gratuito",       "auditim falas"),
    "search":           ("search",             "ricerca",              "kërkim"),
    "AI search":        ("AI search",          "ricerca AI",           "kërkimi me AI"),
    "ranking":          ("ranking",            "posizionamento",       "renditje"),
    "map listing":      ("map listing",        "scheda Google",        "profili në Google"),
    "business profile": ("Google Business Profile",
                         "Profilo dell'attività su Google",
                         "Profili i Biznesit në Google"),
    "click rate":       ("click rate",         "percentuale di clic",  "përqindja e klikimeve"),
    "clicks":           ("clicks",             "clic",                 "klikime"),
    "times shown":      ("times shown",        "volte mostrato",       "herë e shfaqur"),
    "custom software":  ("custom software",    "software su misura",   "software me porosi"),
    "website":          ("website",            "sito",                 "faqe interneti"),
    "shop":             ("shop",               "negozio",              "dyqan"),
    "Durres":           ("Durres",             "Durazzo",              "Durrës"),
    "Albania":          ("Albania",            "Albania",              "Shqipëri"),
}

# Stays English in all 3. Half of these are the trade's own words in Italian and
# Albanian too, and translating them would make the page harder to read for the
# person who would buy this, not easier.
KEEP_ENGLISH = [
    "SEO", "GEO", "AI", "Meta ads", "on-page", "off-page", "CRM", "PDF",
    "Google", "ChatGPT", "Gemini", "Perplexity", "Claude", "WhatsApp",
    "Search Console", "Web3Forms", "llms.txt", "Iglisi Watch",
    "Victoria Boutique", "Intimo Bruna", "ProAffy", "watch.al",
    # The 5th and 6th clients, here for the same reason as the 4 above: a
    # business name is spelled one way in every language. Their hosts need no
    # entry, because _NOT_COPY's first alternative takes any name with a dot
    # in it whole.
    "Census Properties", "Vila Flamuri", "Toni Konstruksion",
    "Rruga Aleksander Goga", "minarank studio",
    # Our own audit engine. A product name, so it is the same word in all 3
    # languages for the same reason "Iglisi Watch" is, and check 35 would
    # otherwise read it on /sq/audit/ as English somebody forgot to translate.
    "Minafy",
]

# (language, pattern, why). Check 39 fails the build on a match. Every entry is
# a word somebody would reasonably reach for and that we have decided against,
# so the message has to say what to use instead.
BANNED = [
    # -- Italian ------------------------------------------------------------
    ("it", r"\banalisi del sito\b",
     "the deliverable is an audit, and audit is standard in Italian marketing. "
     "analisi is vaguer and does not name a product"),
    ("it", r"\brevisione del sito\b", "same: use audit"),
    ("it", r"\bIA\b",
     "the trade writes AI in Italian too. IA reads as a translation artefact "
     "to the audience that would buy this"),
    ("it", r"\bpersonalizzato\b",
     "CRM-vendor language. Custom software is software su misura, which "
     "carries the tailoring sense"),
    ("it", r"\bCTR\b", "rule 9: use percentuale di clic"),
    ("it", r"\bimpression[ie]\b", "use volte mostrato"),
    ("it", r"\bDurres\b",
     "the Italian name is Durazzo, and Italian readers know the city by it"),

    # -- Albanian -----------------------------------------------------------
    ("sq", r"\bauditim i faqes\b", "use auditim on its own, or auditim falas"),
    ("sq", r"\bpershtypje\b", "use herë e shfaqur"),
    ("sq", r"\bi posaçëm\b",
     "custom software is software me porosi. Pick one and never the other"),
    ("sq", r"\bDurres\b", "Albanian spells it Durrës, with the ë"),
    ("sq", r"\bShqiperi\b", "Shqipëri, with the ë"),

    # -- register, both -----------------------------------------------------
    # The politeness forms. These are the markers a translator falls back into
    # when a sentence gets formal, and one Lei in the middle of a tu page reads
    # worse than a page that was formal throughout.
    ("it", r"\b(?:La invitiamo|Le consigliamo|Vi invitiamo|Vi consigliamo)\b",
     "register is tu: use ti invitiamo, ti consigliamo"),
    ("it", r"\bil [Ss]uo sito\b", "register is tu: il tuo sito"),
    ("it", r"\bla [Ss]ua attività\b", "register is tu: la tua attività"),
    ("sq", r"\bfaqja juaj\b", "register is ti: faqja jote"),
    ("sq", r"\bbiznesi juaj\b", "register is ti: biznesi yt"),
]


# Strings that are legitimately byte-identical in all 3 languages. Check 35
# fails an English chrome string found on a translated page, and without this
# it would fail 3 correct files on day one. Every entry has a reason:
# "Menu" is what Italian and Albanian interface copy both say; "Studio" is
# native Italian and an accepted loan in Albanian; "Home" is a loan Italian has
# fully taken and is what an Italian breadcrumb says; the rest are proper nouns
# or markup. i18n.AUTONYM is kept out of this file for the same reason.
IDENTICAL_BY_DESIGN = {
    # Three product names, added when the comparison tables put them in a
    # <th> on their own. A brand is spelled the same in every language and
    # translating one would be an error, not a translation: nobody in Milan
    # or Durres calls it anything else.
    # The four reviewers quoted on the homepage from 2026-10-23. A person's
    # name is the same in every language, and translating one would not be a
    # translation. Check 35 is right to ask: these are the answer.
    "Klajdi Gjuzi", "Deni Tabaku", "Redina Koca", "Brunilda Boraj",
    "Google Ads", "Instagram", "WordPress",
    "Menu", "Studio", "Home", "404", "Meta ads", "SEO", "AI search",
    # TERMS itself says the Italian for "audit" is "audit": Italian took the
    # word whole. It only became visible when /glossary/ put the bare term in
    # a <dt> with nothing around it, and check 35 correctly asked whether a
    # word identical in both languages had ever been translated. It had.
    "audit", "GEO",
    # /sap/ (2026-12-03): SAP's own product, module and tool names. An Italian or
    # Albanian SAP team says them in English, so a translation would be the error.
    "S/4HANA", "ECC", "CDS", "RAP", "OData", "IDoc", "EDI", "ALV", "ATC", "Clean ABAP",
    # Italian took this one whole too. The trade says "hosting" in Milan
    # and in Durres, and the alternatives ("spazio web") name a product
    # nobody sells any more. Albanian declines it (hostingu) so only the
    # Italian pages ever match.
    "hosting",
    # The trade posts' service sections (2026-12-04) link the bare word. Italian and
    # Albanian both say "logo" (Albanian declines it, logoja, only with the article),
    # and Italian says "brochure" for a printed property leaflet; "opuscolo" is a
    # pamphlet nobody in an agency would ask for.
    "logo", "brochure",
    # /privacy/ (2026-12-04): the processors are named as their companies call themselves,
    # and the Italian authority by its official name, which is what a reader searches for
    # to complain. Italian says "privacy" for the notice and its footer link.
    "Cloudflare", "GitHub", "Garante per la protezione dei dati personali", "Privacy",
    # The nav label, in all 3 languages. Italian and Albanian both take the
    # loanword whole, and it is the word that matches the /blog/ URL, which is
    # why chrome_it.py and chrome_sq.py each reversed a documented decision to
    # get here. Without this, check 35 fails 3 correct files.
    "Blog",
    # The directories' names, in the footer trust line on every page. Company
    # names, like Iglisi Watch and ProAffy above them.
    "TechBehemoths", "GoodFirms",
    # Two sources the taxi post links by name: Albania's statistics office and
    # a transfer company. Proper names, the same in every language.
    "INSTAT", "JamTransfer",
    # The anchor text on the footer's LinkedIn link, on every page in all 3
    # languages. A platform name, so it is spelled the same everywhere, which
    # is exactly why it needs declaring here rather than translating: check 35
    # asked whether it had ever been translated, and the honest answer is that
    # there is nothing to translate.
    "LinkedIn",
    # The TITLE of a cited study, and titles are not translated. Rule 7 says a
    # figure names its source in the sentence; a reader who wants to check it
    # searches the name we printed, so an Italian rendering of it would send
    # him looking for a report that does not exist under that name.
    "Changing Traveller Report 2026",
    # Same rule, the name of a journal. A reader who wants to check the dentist
    # figure searches the title we printed; an Italian rendering of it finds
    # nothing. Titles of cited works are proper nouns in every language.
    "International Journal of Environmental Research and Public Health",
    # The form control label. Italian and Albanian both write "Email" on a
    # form, and check 35 would otherwise fail 8 correct pages for it.
    "Email",
    "Iglisi Watch", "Victoria Boutique", "Intimo Bruna", "ProAffy",
}


def brief(lang):
    """The terminology section of a translator's brief, generated not written.

    A brief that is written by hand is a brief that disagrees with the gate the
    first time somebody edits one of them.
    """
    i = {"en": 0, "it": 1, "sq": 2}[lang]
    NL = chr(10)
    rows = NL.join(f"  {en:<24} -> {v[i]}" for en, v in TERMS.items())
    keep = ", ".join(KEEP_ENGLISH)
    bans = NL.join(f"  {p}   ({why})" for lg, p, why in BANNED if lg == lang)
    return (f"TERMS{NL}{rows}{NL}{NL}KEEP IN ENGLISH{NL}  {keep}{NL}{NL}"
            f"BANNED, the gate fails on these{NL}{bans}{NL}")


if __name__ == "__main__":
    import sys
    # Without this, Windows prints attivita' as attivit? and a translator
    # reading the brief through a console sees the accent stripped from the
    # word the brief exists to standardise.
    sys.stdout.reconfigure(encoding="utf-8")
    print(brief(sys.argv[1] if len(sys.argv) > 1 else "it"))
