"""Copy for the homepage, in Italian. It mirrors home.py exactly.

Register is tu throughout: "il tuo sito", "quello che vendi", "te lo diciamo".
The homepage is where the register is set, because it is the page with the
traffic and the only page carrying a form in the hero.

THE SHAPE IS NOT NEGOTIABLE. i18n.same_shape() compares this file against
home.py at import: same names, same keys, same list lengths. A newline inside a
copy string is a soft wrap that gen_home.py re-indents, and it carries no
meaning, so the wraps here were placed for this text and not copied from the
English. Every {token} is written literally: {brand}, {turnaround}, {email},
{email_href}, {wa_href}. Expanding {turnaround} is how a site ends up promising
2 different answers to the same question.

Terminology comes from glossary.py and the names of the 5 services are the ones
chrome_it.py already put in the footer, to the letter. The nav's "Prove" is
reused as the proof eyebrow and inside "le prove del nostro lavoro", so the
label the reader clicked and the section he lands in say the same word.

Accented characters are literal ("attività", "è"), never HTML entities, and
apostrophes are ASCII ("l'audit", "nient'altro"), which is what elision costs
in Italian and what rule 12 asks for.

THE NUMBERS ARE MOVED, NEVER RECOMPUTED, AND ONLY THE ONES IN PROSE ARE MOVED
HERE. 82k -> 82k and 8.8 -> 8,8 is the whole change, and STATS does not get
it: gen_home.py runs that list through l10n.dec, so the figures in it stay in
their English form and this file owns only the labels. proof_p2 is prose and
does the move by hand, keeping position 8,8 and the 1,1% click rate as the bad
news they are: rule 22 says the weak numbers stay visible, and a translation
that softens them has edited a claim while appearing to translate one.
"""

# A list of tuples has no record to hold a "src" key, so the stamp for
# the whole attribute lives here. i18n.load() fails the build when the
# English list is edited and this is not.
SRC = {
    "AVAILABILITY": "868c31af",
    "SERVICES": "8740d3d2",
    "STATS": "1f77f955",
    "TRADES": "fb762161",
}

NL = chr(10)

# No month in it any more, like the English: there is nothing here to keep true
# and nothing that expires. "adesso" and not "ora" because the rest of this file
# already says "proprio adesso" in hero_say, and one page should reach for the
# same word twice rather than two words once.
AVAILABILITY = "Prendiamo nuovi lavori adesso."

# (href, name, what you end up with, what the page holds)
# STAMP: SERVICES is a list of tuples and has nowhere to put a "src" key, so
# it is stamped by name in SRC at the top of this file. This comment used to
# quote a value of its own, which had not been the live stamp for some time:
# i18n.load reads SRC and nothing reads a comment, so there is exactly one
# place to change and it is not here.
#
# The 5 names are byte-identical to chrome_it.FOOT_LABELS[0]: the footer and
# this list are the same 5 doors, and a service that is called two things is a
# service the reader counts twice.
#
# The third field is also the Service description in the JSON-LD, so it has to
# stand on its own away from the page. That is why row 3 says "un sito" and not
# "il sito": read alone, the definite article has no antecedent.
SERVICES = [
    ("/seo/", "SEO e ricerca locale",
     "Sii il negozio che compare quando qualcuno vicino a te cerca quello che "
     "vendi.",
     "Sulla pagina dei risultati e sulla mappa. On-page, off-page e il tuo "
     "Profilo dell'attività su Google"),
    ("/geo/", "Ricerca AI",
     "Chiedi a ChatGPT un negozio come il tuo e ne nomina due o tre. Sii uno "
     "di quelli.",
     "Come una macchina decide quali attività nominare"),
    ("/web-design/", "Siti web",
     "Un sito da cui il tuo cliente può comprare, nella lingua in cui ha "
     "cercato.",
     "Italiano, inglese e albanese, e veloce sul telefono"),
    ("/meta-ads/", "Meta ads",
     "Clienti questa settimana, mentre sotto cresce il lavoro lento.",
     "Una tariffa fissa, mai una percentuale su quanto spendi"),
    ("/systems/", "Software su misura",
     "Un unico programma per tutto il negozio, così i numeri del mese sono "
     "già lì.",
     "Magazzino, lavori, clienti, buste paga e quanto ha reso ogni parte "
     "dell'attività"),
]

# STAMP: STATS is a list of tuples too, so it is stamped by name in SRC for
# the same reason. Not in this comment, which used to quote a stale value.
#
# Four figures from one Search Console export. THE FIGURES ARE THE ENGLISH
# ONES AND THEY STAY THAT WAY: gen_home.py puts every one of them through
# l10n.dec, which turns 82k into 82k and 8.8 into 8,8 on its own. Writing
# 82k here as well gave the number 2 owners, and l10n.dec read that comma as
# a thousands separator and printed 82k on the Italian page: the exact
# watch.al bug l10n.py exists to end, arrived at from the other direction.
#
# Only the labels are this file's. They are the glossary's words, and "volte
# mostrato" is mandated because "impressioni" is a banned variant.
STATS = [
    ("900", "clic da Google"),
    ("82k", "volte mostrato"),
]

# TRADES is a list of tuples, so it is stamped by name in SRC above and not
# inline. Only the labels are this file's. The slug is the same in all 3 languages, and
# these are the words a tradesman in Lombardy uses for his own trade rather than
# a translation of the English one: "Termoidraulica" is the trade, not "heating".
TRADES = [
    ("watch-shops-and-jewellers", "Orologerie"),
    ("fashion-boutiques", "Boutique"),
    ("lingerie-shops", "Intimo"),
    ("hairdressers-and-salons", "Parrucchieri"),
    ("restaurants-and-cafes", "Ristoranti"),
    ("hotels-and-guesthouses", "Hotel"),
    ("holiday-apartments", "Case vacanza"),
    ("dentists-and-clinics", "Dentisti"),
    ("lawyers-and-notaries", "Avvocati e notai"),
    ("estate-agents", "Agenzie immobiliari"),
    ("car-repair-and-garages", "Officine"),
    ("heating-and-cooling-trades", "Termoidraulica"),
    ("builders-and-contractors", "Edilizia"),
    ("gyms-and-fitness-studios", "Palestre"),
    ("taxis-and-transfers", "Taxi e transfer"),
]

PAGE = {
    "src": "8e1dc6a1",

    # 43 characters against the 52 the title budget leaves once gen_home.py has
    # put "minarank studio ·" in front of it. Follows the English (2026-11-22:
    # the services people search, after the brand) but keeps this page's market:
    # an Italian buyer searches for Italy, not for Durazzo.
    "title": "web designer, SEO e ricerca AI per l'Italia",
    "description": "Proprio adesso qualcuno qui vicino cerca quello che "
                   "vendi o il servizio che offri. Facciamo in modo che ti trovino su "
                   "Google, sulla mappa e su ChatGPT. Durazzo, Albania.",
    "og_desc": "Proprio adesso qualcuno qui vicino sta cercando quello che vendi o il servizio che offri.",
    # The language list leads with Italian, which is the decision chrome_it.py
    # already made for FOOT_META: the reader of this page gets his answer in
    # the first word instead of the third.
    "org_desc": "Presenza digitale per piccole attività: ricerca, ricerca AI, "
                "siti, pubblicità, software su misura, loghi e cataloghi. Italiano, "
                "inglese e albanese.",
    "catalogue": "Servizi",

    # -- hero ---------------------------------------------------------------
    # The line the whole site is set by. "proprio adesso" keeps the urgency at
    # the end of the sentence, where the English puts it. The second half is
    # plural ("ti trovino") and not singular ("ti trovi"): the singular is
    # identical to the reflexive 2nd person, so "che ti trovi su Google" can be
    # read as "that YOU find yourself on Google", which is the opposite of the
    # promise. The plural cannot be misread and is what Italian uses for an
    # unnamed somebody anyway.
    # "quello che solo tu offri" until 2026-10-24. The English dropped "only
    # you offer" because it was flattery the reader could disprove, and the
    # Italian carried the same claim, so it goes for the same reason. "quello
    # che vendi" is the phrase SERVICES row 1 already uses.
    # "o il servizio che offri" and "e nella ricerca AI" follow the English, 2026-12-05.
    "hero_claim": "Proprio adesso qualcuno qui vicino sta cercando quello che vendi o il servizio che offri.",
    "hero_say": "Facciamo in modo che ti trovino su Google e nella ricerca AI.",
    "hero_sub": "Siti web, ricerca Google e mappa, ricerca AI, Meta ads e" + NL +
                "software su misura, per attività in Albania e in Italia. Lavoriamo" + NL +
                "in italiano, inglese e albanese.",
    # The caption of the hero's call card since 2026-12-04, mirroring the English:
    # the figures are drawn above it, so the sentence keeps the source, the months
    # and the link.
    "hero_proof": "La scheda Google di <a href=\"{proof_href}\">un negozio che seguiamo</a>," + NL +
                  "da maggio a ottobre 2026.",
    # "hero_who" was here until 2026-10-24, mirroring the English that is now
    # gone: the WhatsApp control sat on top of it at 390 and 360, and it came
    # closest of anything on the page to stating team size, which rule 27 does
    # not allow in any language.

    # -- proof --------------------------------------------------------------
    # Identical to chrome_it.NAV[0], as in English: the label the reader
    # clicked and the section he lands in.
    "proof_eyebrow": "Prove",
    "proof_h": "A maggio 2026 Google non aveva mai sentito parlare di" + NL +
               "questo negozio.",
    # The street name is a proper noun and is not translated or declined, so
    # the soft wrap is placed after it rather than inside it.
    # Trimmed with the English on 2026-10-24. The street stays, for the same
    # reason: it is what makes the claim checkable.
    "proof_lead": "Iglisi Watch ripara e vende orologi in Rruga Aleksander "
                  "Goga a" + NL +
                  "Durazzo. A maggio non c'era nessun sito, quindi lo zero è "
                  "reale." + NL +
                  "Tutto in questo grafico viene dalla ricerca, non da un "
                  "budget" + NL +
                  "pubblicitario.",
    "stat_note": "Tre mesi, dal 2 giugno al 30 agosto 2026. Search Console" + NL +
                 "riporta i clic, che non sono la stessa cosa delle persone.",
    # Read aloud in place of the chart. "le volte in cui il sito è stato
    # mostrato" is the sentence form of the glossary's "volte mostrato": the
    # label works as a label and needs a verb to work in prose. "impressioni"
    # is banned and would have been shorter, which is the point of banning it.
    "fig_alt": "Google Search Console per watch.al. I clic e le volte in cui "
               "il sito è" + NL +
               "stato mostrato partono entrambi quasi da zero a inizio giugno "
               "2026 e salgono" + NL +
               "per tutto agosto.",
    "fig_caption": "La linea viola mostra quante volte il negozio è comparso "
                   "su" + NL +
                   "Google. La linea blu mostra quante persone hanno cliccato.",
    "proof_p1": "La pubblicità si ferma il giorno in cui smetti di pagarla. Da" + NL +
                "giugno ad agosto 2026 la ricerca ha mandato persone al negozio ogni" + NL +
                "settimana, senza spendere niente in pubblicità.",
    # Rule 22. Both bad numbers stay, and so does the sentence that says a 1,1%
    # click rate is what the bottom of the first page pays. Nothing here is
    # hedged, softened or moved into a subordinate clause.
    # "proof_p2" answered the English paragraph that came off the page on
    # 2026-10-24. Both figures it needed are now only on /work/iglisi-watch/.
    # The dare, and it has to be an instruction an Italian speaker would
    # actually follow, so the two searches are typed the way they get typed:
    # "riparazione orologi Durazzo" and "negozio di orologi Durazzo".
    "check": "Cerca riparazione orologi a Durazzo. Poi cerca un negozio di" + NL +
             "orologi a Durazzo. Poi fai tutte e due le domande a ChatGPT, e "
             "guarda" + NL +
             "quale nome continua a tornare.",
    "taken": "Rilevato ad agosto 2026. Il posizionamento cambia, quindi il" + NL +
             "grafico sarà diverso quando leggi questa pagina.",

    # -- the five doors -----------------------------------------------------
    "services_eyebrow": "Cosa facciamo",
    "services_h": "Cinque modi per farti trovare più facilmente.",
    "trades_lead": "Trova il tuo settore.",
    "services_also": "Disegniamo anche <a href=\"/blog/what-a-small-business-logo-has-to-do/\">loghi</a> e <a href=\"/blog/a-product-catalogue-before-print/\">impaginiamo" + NL +
                     "cataloghi prodotti</a>. <a href=\"/work/vila-flamuri/\">Il marchio di Vila Flamuri</a> è opera nostra.",

    # -- the businesses -----------------------------------------------------
    "ask_eyebrow": "Il lavoro",
    # The question went with the English, which answered itself two lines
    # down. The sentence that was already doing the work moved up from
    # ask_note, so the heading states and the note explains, and the page
    # stops saying the same thing three times. It costs the reuse of the nav's
    # "Prove" inside this heading; the eyebrow above it still carries that
    # word, which is where the label the reader clicked actually belongs.
    "ask_h": "Queste sono le attività per cui lavoriamo.",
    "ask_note": "Ognuno di questi siti è online, quindi i loghi" + NL +
                "portano a loro e il pulsante porta a quello che abbiamo "
                "costruito.",
    # 3 words, like the English, and "lavori" is what chrome_it.py calls the
    # section it points at.
    "ask_go": "Vedi i lavori",

    # Nessuna recensione è in italiano, quindi qui sono tutte tradotte e tutte
    # marcate come tali.
    "says_h": "Cosa hanno scritto quattro clienti su Google.",
    "says_all": "Leggi tutte le recensioni su Google.",
    "says": [
        {"name": "Deni Tabaku", "client": "ProAffy", "slug": "pro-affy",
         "tr": True,
         "text": "Lavorare con Mina Rank è stata un'esperienza fluida fin dal "
                 "primo giorno. Hanno gestito sia l'architettura del nostro "
                 "sito sia l'ottimizzazione per i motori di ricerca con una "
                 "precisione incredibile"},
        {"name": "Brunilda Boraj", "client": "Intimo Bruna", "slug": "intimo-bruna",
         "tr": True,
         "text": "Ha realizzato per noi un sito trilingue ottimizzato "
                 "seo/geo, e sta davvero dando i risultati attesi, lo "
                 "consiglierei per qualsiasi attività locale"},
        {"name": "Redina Koca", "client": "Victoria Boutique", "slug": "victoria-boutique",
         "tr": True,
         "text": "Ha creato un sito per la mia attività e lo ha ottimizzato "
                 "per la SEO, lo consiglio a tutti!"},
        {"name": "Klajdi Gjuzi", "client": "Vila Flamuri", "slug": "vila-flamuri",
         "tr": True,
         "text": "Molto capace sia nel design sia nei motori di "
                 "ottimizzazione della ricerca!"},
    ],
    "says_tr": "Tradotta",
    "says_dot": "Recensione #N di #T",

    # -- being new ----------------------------------------------------------
    # "studio" is native Italian and is what the brand already calls itself, so
    # the heading keeps the word rather than reaching for "agenzia" -- which is
    # also the thing the next sentence contrasts against.
    "open_eyebrow": "Lo studio",
    # Mirrors the English, which dropped "Siamo nuovi" on 2026-10-23.
    "open_h": "Pubblichiamo quello che gli studi" + NL +
              "più vecchi nascondono.",
    "open_p1": "{brand} ha portato online {clients} attività, ognuna con la" + NL +
               "sua pagina. La prima non aveva alcun sito a maggio; dal 2 giugno" + NL +
               "al 30 agosto 2026 Google le ha mandato 900 clic.",
    # "si fermano a" rather than "mostrano": the marks now sit four sections
    # above this line, so the English stopped dismissing what the page shows.
    "open_p2": "Quasi tutte le agenzie si fermano a un muro di loghi. Noi mostriamo" + NL +
               "l'export di Search Console, colonne deboli comprese, che nessuno" + NL +
               "sceglierebbe di pubblicare. Un dato che non puoi verificare non vale" + NL +
               "niente.",
    # "a tuo nome" is the phrase an Italian reader recognises from a utility
    # contract or a domain registration, which is exactly the register this
    # promise needs: administrative and checkable, not reassuring.
    "open_p3": "<strong>E qualunque cosa costruiamo, è tua:</strong> il dominio, "
               "il codice" + NL +
               "e ogni account, a tuo nome dal primo giorno.",

    # -- the price ----------------------------------------------------------
    "place_eyebrow": "Prezzo",
    "place_h": "Lo standard non cambia con il" + NL +
               "prezzo.",
    # "crederci sulla parola" is the Italian idiom for taking somebody's word,
    # which is exactly what the English sentence dares you not to do.
    "place_more": "Costruiamo secondo gli standard europei e facciamo" + NL +
                  "prezzi competitivi. Verificalo su questa pagina prima di "
                  "crederci sulla" + NL +
                  "parola.",

    # -- the refusal --------------------------------------------------------
    "who_h": "Te lo diciamo quando la risposta è no.",
    # Trimmed with the English. The last clause stays: it is the costly signal
    # the whole block is built on.
    "who_more": "Se il tuo budget pubblicitario è troppo piccolo perché valga "
                "la pena" + NL +
                "gestirlo, te lo diciamo invece di prenderlo. Se ti serve "
                "un'offerta" + NL +
                "migliore e non un marketing migliore, è quella la risposta "
                "che ricevi," + NL +
                "ed è quella che più spesso ci costa il lavoro.",
    "who_go": "Come lavoriamo",

    # -- the one call to action ---------------------------------------------
    # Both lines are the brief's own, word for word: they render in the ink
    # band on every Italian page, and check 27 wants one CTA, not eighteen.
    "faq_eyebrow": "Domande",
    "faq_h": "Prima di mandare qualcosa",
    # A link to #audit, the form on THIS page, and not to /audit/: the band
    # below already offers that page and the longer form on it. The heading
    # promises something to send and until 2026-10-24 nothing in <main> led
    # back to it.
    "faq_go": "Chiedi il tuo audit gratuito",
    "faq": [
        ("Quanto costa?",
         "I siti partono da 400 €, e da 1.600 € con funzioni su misura. La SEO "
         "costa 700 €, una volta sola. <a href=\"/prices/\">I prezzi 2027</a> "
         "dicono cosa compri con ognuno."),
        ("Quanto ci mette a funzionare?",
         "Due orologi, che vanno a velocità diverse. Una scheda sulla mappa" + NL +
         "può muoversi entro un mese. La ricerca normale è molto più lenta, ed" + NL +
         "è per questo che le abbiamo dedicato una pagina intera."),
        ("Cosa succede dopo che mando il modulo?",
         "Ricevi un documento scritto, non un invito a una riunione. Dice cosa" + NL +
         "cambieremmo e in che ordine. Se la risposta onesta è che i tuoi soldi" + NL +
         "stanno meglio altrove, dice quello."),
        ("Dobbiamo rifare il sito?",
         "Di solito no. Quasi tutti i siti hanno bisogno di riparazioni e non" + NL +
         "di un sito nuovo, e un sito nuovo che non serviva butta via il" + NL +
         "posizionamento che il vecchio si era guadagnato."),
        ("Cosa non fate?",
         "La stampa, la produzione video e la pubblicazione sui social a calendario." + NL +
         "Un catalogo che impaginiamo arriva al tuo tipografo come file finito. Non" + NL +
         "gestiamo nemmeno campagne con budget che non le reggono. Saperlo" + NL +
         "adesso costa meno a tutti e due che saperlo al terzo mese."),
    ],
    "cta": "Fatti trovare per quello che offri.",
    "cta_note": "Ti rispondiamo con un piano e un prezzo chiaro. Se non siamo "
                "le persone giuste, te lo diciamo.",
}

# The hero's ask, and the site's only ask. Every sentence stays short: the
# panel is narrow, the 4 error messages are read aloud when a field is invalid,
# and each one says what to do rather than what went wrong.
FORM = {
    "src": "888de882",

    # Not chrome_it.BAND_CTA ("Chiedi un audit gratuito"), which is a different
    # string on the same page, exactly as in English.
    "h": "Ricevi un audit gratuito del tuo sito.",
    "lead": "Un PDF {turnaround}. Cosa funziona, cosa" + NL +
            "no, cosa sistemare per primo.",
    "done_h": "Inviato. Controlla la posta.",
    "done": "L'audit arriva {turnaround}. Non c'è niente? Una riga a" + NL +
            "{email} e te lo" + NL +
            "rimandiamo.",
    "url_label": "Il tuo sito",
    # The example domain is localised, like the copy. An Italian reader parses
    # "iltuonegozio.it" as an example at a glance; "yourshop.al" would be read
    # as a real address he is being asked to copy.
    "url_placeholder": "iltuonegozio.it",
    "url_title": "Il tuo indirizzo web, per esempio iltuonegozio.it",
    "url_err": "Un indirizzo web, come" + NL +
               "iltuonegozio.it.",
    "no_site_label": "Non ho un sito",
    "no_site_hint": "Allora ne pianifichiamo uno.",
    "owner_label": "Il tuo nome",
    "owner_err": "A chi lo mandiamo?",
    "email_label": "Email o WhatsApp",
    "email_err": "Un'email o un numero WhatsApp.",
    "category_label": "Di cosa ti occupi",
    "category_err": "Orologi, parrucchiere," + NL +
                    "riscaldamento. Basta una parola.",
    # 5 characters, the same width as chrome_it.JS_SENDING ("Invio"), which
    # replaces it mid-submit. The button cannot jump under the cursor.
    "send": "Invia",
    "alt": "Oppure <a href=\"{email_href}\">scrivici una email</a>, o" + NL +
           "<a href=\"{wa_href}\">WhatsApp</a>.",
    "fine": "Lo usiamo per l'audit, nient'altro. <a href=\"/privacy/\">Come lo trattiamo</a>.",
    "sample": "Guarda una pagina di un audit vero.",
}
