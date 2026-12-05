"""Copy for the homepage, in Albanian. It mirrors home.py exactly.

Register is ti throughout: "faqja jote", "atë që shet", "buxheti yt". Every
imperative below is the singular form: kërko, pyet, merr, shih, provoje,
dërgoje, kontrollo, ji. The homepage is where the register is set, because it
is the page with the traffic and the only page carrying a form in the hero.

THE SHAPE IS NOT NEGOTIABLE. i18n.same_shape() compares this file against
home.py at import: same names, same keys, same list lengths. A newline inside a
copy string is a soft wrap that gen_home.py re-indents, and it carries no
meaning, so the wraps here were placed for this text and not copied from the
English. Every {token} is written literally: {brand}, {turnaround}, {email},
{email_href}, {wa_href}. Expanding {turnaround} is how a site ends up promising
2 different answers to the same question.

Terminology comes from glossary.py and the names of the 5 services are the ones
chrome_sq.py already put in the footer, to the letter. The nav's "Prova" is
reused as the proof eyebrow and inside "prova të punës sonë", so the label the
reader clicked and the section he lands in say the same word.

Every ë and ç is a real character and this file is UTF-8. None of them is ever
written as an HTML entity: watch.al carries both forms across 151 files and
calls it its worst remaining legacy. Apostrophes are ASCII ("S'ka", "t'ia").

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
# and nothing that expires. "tani" is the plain word for now and is what
# hero_say's "pikërisht tani" is built on, so the page reaches for it twice.
AVAILABILITY = "Marrim punë të reja tani."

# (href, name, what you end up with, what the page holds)
# STAMP: SERVICES is a list of tuples and has nowhere to put a "src" key, so
# it is stamped by name in SRC at the top of this file. This comment used to
# quote a value of its own, which had not been the live stamp for some time:
# i18n.load reads SRC and nothing reads a comment, so there is exactly one
# place to change and it is not here.
#
# The 5 names are byte-identical to chrome_sq.FOOT_LABELS[0]: the footer and
# this list are the same 5 doors, and a service that is called two things is a
# service the reader counts twice.
#
# The third field is also the Service description in the JSON-LD, so it has to
# stand on its own away from the page. That is why row 3 says the full "faqe
# interneti" and not the bare "faqe", which half this market hears as a
# Facebook page when nothing around it says otherwise.
SERVICES = [
    ("/seo/", "SEO dhe kërkim lokal",
     "Ji dyqani që del kur dikush pranë teje kërkon atë që shet.",
     "Në faqen e rezultateve dhe në hartë. On-page, off-page dhe Profili i "
     "Biznesit në Google"),
    ("/geo/", "Kërkimi me AI",
     "Pyet ChatGPT për një dyqan si i yti dhe ai përmend dy ose tre. Ji një "
     "prej tyre.",
     "Si vendos një makinë cilat biznese të përmendë"),
    ("/web-design/", "Faqe interneti",
     "Një faqe interneti nga e cila klienti yt mund të blejë, në gjuhën në të "
     "cilën kërkoi.",
     "Shqip, anglisht dhe italisht, dhe e shpejtë në telefon"),
    ("/meta-ads/", "Meta ads",
     "Klientë këtë javë, ndërsa poshtë ndërtohet puna e ngadaltë.",
     "Një tarifë fikse, kurrë një përqindje e asaj që shpenzon"),
    ("/systems/", "Software me porosi",
     "Një program i vetëm për të gjithë dyqanin, kështu numrat e muajit janë "
     "tashmë aty.",
     "Stoku, punët, klientët, pagat dhe sa fitoi secila pjesë e biznesit"),
]

# STAMP: STATS is a list of tuples too, so it is stamped by name in SRC for
# the same reason. Not in this comment, which used to quote a stale value.
#
# Four figures from one Search Console export. THE FIGURES ARE THE ENGLISH
# ONES AND THEY STAY THAT WAY: gen_home.py puts every one of them through
# l10n.dec, which turns 82k into 82k and 8.8 into 8,8 on its own. Writing
# 82k here as well gave the number 2 owners, and l10n.dec read that comma as
# a thousands separator and printed 82k on the Albanian page: the exact
# watch.al bug l10n.py exists to end, arrived at from the other direction.
#
# Only the labels are this file's. They are the glossary's words, and "herë e
# shfaqur" is mandated because "pershtypje" is a banned variant.
STATS = [
    ("900", "klikime nga Google"),
    ("82k", "herë e shfaqur"),
]

# TRADES is a list of tuples, so it is stamped by name in SRC above and not
# inline. Only the labels are this file's. The slug is the same in all 3 languages, and
# these are the words a tradesman in Durres uses for his own trade rather than a
# translation of the English one.
TRADES = [
    ("watch-shops-and-jewellers", "Dyqane orësh"),
    ("fashion-boutiques", "Butike"),
    ("lingerie-shops", "Të brendshme"),
    ("hairdressers-and-salons", "Parukeri"),
    ("restaurants-and-cafes", "Restorante"),
    ("hotels-and-guesthouses", "Hotele"),
    ("holiday-apartments", "Apartamente pushimi"),
    ("dentists-and-clinics", "Dentistë"),
    ("lawyers-and-notaries", "Avokatë dhe noterë"),
    ("estate-agents", "Agjenci pasurish"),
    ("car-repair-and-garages", "Servise makinash"),
    ("heating-and-cooling-trades", "Ngrohje dhe ftohje"),
    ("builders-and-contractors", "Ndërtim"),
    ("gyms-and-fitness-studios", "Palestra"),
    ("taxis-and-transfers", "Taksi dhe transfer"),
]

PAGE = {
    "src": "8e1dc6a1",

    # 43 characters against the 52 the title budget leaves once gen_home.py has
    # put "minarank studio ·" in front of it. Follows the English (2026-11-22:
    # the words people search, after the brand) in this market's words: "faqe
    # interneti tirane" (58 times shown) and "dizajn faqe interneti" (25) are
    # the Albanian queries in Search Console's top 10, and Tirana stays.
    "title": "faqe interneti dhe SEO në Durrës dhe Tiranë",
    "description": "Pikërisht tani, dikush pranë teje kërkon atë që "
                   "shet ose shërbimin që ofron. Sigurohemi që të të gjejnë në Google, "
                   "në hartë dhe në ChatGPT. Durrës, Shqipëri.",
    "og_desc": "Pikërisht tani, dikush pranë teje po kërkon atë që shet ose shërbimin që ofron.",
    # The language list leads with Albanian, which is the decision chrome_sq.py
    # already made for FOOT_META: the reader of this page gets his answer in
    # the first word instead of the third.
    "org_desc": "Prezencë dixhitale për biznese të vogla: kërkim, kërkimi me "
                "AI, faqe interneti, reklama, software me porosi, logo dhe katalogë. "
                "Shqip, anglisht dhe italisht.",
    "catalogue": "Shërbime",

    # -- hero ---------------------------------------------------------------
    # The line the whole site is set by. "pikërisht tani" sits straight after
    # the verb rather than at the end: Albanian would read a final adverbial as
    # attached to "shet", and "what you sell right now" is not the claim. The
    # second half keeps "Ne", which Albanian can drop, because the site says
    # "we" and dropping it would leave the promise with no one making it.
    # "atë që vetëm ti e ofron" until 2026-10-24. The English dropped "only
    # you offer" because it was flattery the reader could disprove, and this
    # carried the same claim. "atë që shet" is the phrase SERVICES row 1
    # already uses.
    # "ose shërbimin që ofron" and "dhe në kërkimin me AI" follow the English, 2026-12-05.
    "hero_claim": "Pikërisht tani, dikush pranë teje po kërkon atë që shet ose shërbimin që ofron.",
    "hero_say": "Ne sigurohemi që të të gjejnë në Google dhe në kërkimin me AI.",
    "hero_sub": "Faqe interneti, kërkim në Google dhe harta, kërkim me AI, Meta" + NL +
                "ads dhe softuer me porosi, për biznese në Shqipëri dhe Itali." + NL +
                "Punojmë në shqip, anglisht dhe italisht.",
    # The caption of the hero's call card since 2026-12-04, mirroring the English:
    # the figures are drawn above it, so the sentence keeps the source, the months
    # and the link.
    "hero_proof": "Skeda në Google e <a href=\"{proof_href}\">një dyqani që e ndjekim</a>," + NL +
                  "nga maji në tetor 2026.",
    # "hero_who" was here until 2026-10-24, mirroring the English that is now
    # gone: the WhatsApp control sat on top of it at 390 and 360, and it came
    # closest of anything on the page to stating team size, which rule 27 does
    # not allow in any language.

    # -- proof --------------------------------------------------------------
    # Identical to chrome_sq.NAV[0], as in English: the label the reader
    # clicked and the section he lands in.
    "proof_eyebrow": "Prova",
    "proof_h": "Në maj 2026 Google nuk kishte dëgjuar kurrë" + NL +
               "për këtë dyqan.",
    # The street name is a proper noun and is not translated or declined, so it
    # stays "Rruga Aleksander Goga" after "në", the way an address line does,
    # and the soft wrap is placed after it rather than inside it.
    # Trimmed with the English on 2026-10-24. The street stays, for the same
    # reason: it is what makes the claim checkable.
    "proof_lead": "Iglisi Watch riparon dhe shet orë në Rruga Aleksander "
                  "Goga" + NL +
                  "në Durrës. Në maj nuk kishte fare faqe interneti, ndaj "
                  "zeroja" + NL +
                  "është reale. Gjithçka në këtë grafik erdhi nga kërkimi, jo "
                  "nga një" + NL +
                  "buxhet reklamash.",
    "stat_note": "Tre muaj, 2 qershor deri më 30 gusht 2026. Search Console" + NL +
                 "raporton klikime, që nuk janë e njëjta gjë me njerëzit.",
    # Read aloud in place of the chart, so it describes the shape of the lines.
    # "herët e shfaqura" is the plural of the glossary's "herë e shfaqur";
    # "pershtypje" is banned and would have been shorter, which is the point of
    # banning it.
    "fig_alt": "Google Search Console për watch.al. Klikimet dhe herët e "
               "shfaqura" + NL +
               "nisin të dyja afër zeros në fillim të qershorit 2026 dhe ngjiten "
               "gjatë gushtit.",
    "fig_caption": "Vija vjollcë tregon sa herë doli dyqani në Google. "
                   "Vija" + NL +
                   "blu tregon sa njerëz klikuan.",
    "proof_p1": "Reklamat ndalen ditën që ndalon së paguari. Nga qershori" + NL +
                "në gusht 2026 kërkimi i solli dyqanit njerëz çdo javë, pa" + NL +
                "shpenzuar asgjë për reklama.",
    # Rule 22. Both bad numbers stay, and so does the sentence that says a 1,1%
    # click rate is what the bottom of the first page pays. Nothing here is
    # hedged, softened or moved into a subordinate clause.
    # "proof_p2" answered the English paragraph that came off the page on
    # 2026-10-24. Both figures it needed are now only on /work/iglisi-watch/.
    # The dare, and it has to be an instruction an Albanian speaker would
    # actually follow, so the two searches are typed the way they get typed:
    # "riparim orësh Durrës" and "dyqan orësh Durrës".
    "check": "Kërko riparim orësh në Durrës. Pastaj kërko një dyqan" + NL +
             "orësh në Durrës. Pastaj pyet ChatGPT të dyja pyetjet dhe shih "
             "se cili" + NL +
             "emër vazhdon të dalë.",
    "taken": "Marrë në gusht 2026. Renditja lëviz, ndaj grafiku do të" + NL +
             "duket ndryshe kur ta lexosh këtë faqe.",

    # -- the five doors -----------------------------------------------------
    "services_eyebrow": "Çfarë bëjmë",
    "services_h": "Pesë mënyra për t'u gjetur më lehtë.",
    "trades_lead": "Gjej zanatin tënd.",
    "services_also": "Vizatojmë edhe <a href=\"/blog/what-a-small-business-logo-has-to-do/\">logo</a> dhe <a href=\"/blog/a-product-catalogue-before-print/\">faqosim" + NL +
                     "katalogë produktesh</a>. <a href=\"/work/vila-flamuri/\">Shenja e Vila Flamurit</a> është punë e jona.",

    # -- the businesses -----------------------------------------------------
    "ask_eyebrow": "Puna",
    # The question went with the English, which answered itself two lines
    # down. The sentence that was already doing the work moved up from
    # ask_note, so the heading states and the note explains. The eyebrow above
    # still carries "Prova", which is where the nav's label belongs.
    "ask_h": "Këto janë bizneset për të cilat punojmë.",
    "ask_note": "Secila prej këtyre faqeve është online, ndaj logot" + NL +
                "çojnë tek ato dhe butoni çon te ajo që ndërtuam.",
    # 2 words, under the English count, and "punët" is what chrome_sq.py calls
    # the section it points at.
    "ask_go": "Shih punët",

    # Tre prej tyre janë shkruar në anglisht dhe janë përkthyer këtu. Redina
    # shkroi shqip, por profili ruan vetëm përkthimin e Google, kështu që edhe
    # ajo shënohet si e përkthyer derisa të kemi origjinalin.
    "says_h": "Çfarë shkruan katër klientë në Google.",
    "says_all": "Lexo të gjitha vlerësimet në Google.",
    "says": [
        {"name": "Deni Tabaku", "client": "ProAffy", "slug": "pro-affy",
         "tr": True,
         "text": "Puna me Mina Rank ishte një përvojë e qetë që nga dita e "
                 "parë. Ata trajtuan si arkitekturën e faqes sonë ashtu edhe "
                 "optimizimin për motorët e kërkimit me një saktësi të "
                 "jashtëzakonshme"},
        {"name": "Brunilda Boraj", "client": "Intimo Bruna", "slug": "intimo-bruna",
         "tr": True,
         "text": "Ai na bëri një faqe interneti tregjuhëshe të optimizuar "
                 "seo/geo, dhe po jep vërtet rezultatet e pritura, do t'i "
                 "rekomandoja për çdo biznes lokal"},
        {"name": "Redina Koca", "client": "Victoria Boutique", "slug": "victoria-boutique",
         "tr": True,
         "text": "Ai krijoi një faqe interneti për biznesin tim dhe e "
                 "optimizoi për SEO, ua rekomandoj të gjithëve!"},
        {"name": "Klajdi Gjuzi", "client": "Vila Flamuri", "slug": "vila-flamuri",
         "tr": True,
         "text": "Shumë i aftë si në dizajn ashtu edhe në motorët e "
                 "optimizimit të kërkimit!"},
    ],
    "says_tr": "Përkthyer",
    "says_dot": "Vlerësimi #N nga #T",

    # -- being new ----------------------------------------------------------
    # "studio" is an accepted loan in Albanian and is already in
    # glossary.IDENTICAL_BY_DESIGN as the nav label, so the eyebrow keeps it
    # rather than reaching for "studioja" and disagreeing with the nav.
    "open_eyebrow": "Studio",
    # Mirrors the English, which dropped "Jemi të rinj" on 2026-10-23.
    "open_h": "Publikojmë atë që studiot më të" + NL +
              "vjetra e fshehin.",
    "open_p1": "{brand} ka nxjerrë online {clients} biznese, secili me faqen" + NL +
               "e vet. I pari nuk kishte fare faqe interneti në maj; nga 2 qershori" + NL +
               "deri më 30 gusht 2026 Google i dërgoi 900 klikime.",
    # "ndalen te" rather than "tregojnë": the marks now sit four sections above
    # this line, so the English stopped dismissing what the page shows.
    "open_p2": "Shumica e agjencive ndalen te një mur me logo. Ne tregojmë" + NL +
               "eksportin e Search Console, kolonat e dobëta përfshirë, që askush" + NL +
               "nuk do t'i zgjidhte për botim. Një shifër që nuk e verifikon dot" + NL +
               "nuk vlen asgjë.",
    # "në emrin tënd" is the phrase an Albanian reader knows from a utility
    # contract or a domain registration: administrative and checkable, which is
    # the register this promise needs.
    "open_p3": "<strong>Dhe çfarëdo që ndërtojmë, është jotja:</strong> domeni, "
               "kodi" + NL +
               "dhe çdo llogari, në emrin tënd që nga dita e parë.",

    # -- the price ----------------------------------------------------------
    "place_eyebrow": "Çmimi",
    "place_h": "Standardi nuk ndryshon me" + NL +
               "çmimin.",
    # "të na besosh në fjalë" is the Albanian idiom for taking somebody's word,
    # which is exactly what the English sentence dares you not to do.
    "place_more": "Ndërtojmë sipas standardeve evropiane dhe japim çmime" + NL +
                  "konkurruese. Provoje në këtë faqe para se të na besosh në "
                  "fjalë.",

    # -- the refusal --------------------------------------------------------
    "who_h": "Ta themi kur përgjigjja është jo.",
    # Trimmed with the English. The last clause stays: it is the costly signal
    # the whole block is built on.
    "who_more": "Nëse buxheti yt për reklama është shumë i vogël sa nuk ia "
                "vlen" + NL +
                "të menaxhohet, ta themi në vend që ta marrim. Nëse të duhet "
                "një ofertë" + NL +
                "më e mirë dhe jo marketing më i mirë, ajo është përgjigjja "
                "që merr," + NL +
                "dhe është ajo që na kushton punën më shpesh.",
    "who_go": "Si punojmë",

    # -- the one call to action ---------------------------------------------
    # Both lines are the brief's own, word for word: they render in the ink
    # band on every Albanian page, and check 27 wants one CTA, not eighteen.
    "faq_eyebrow": "Pyetje",
    "faq_h": "Para se të dërgosh diçka",
    # A link to #audit, the form on THIS page, and not to /audit/: the band
    # below already offers that page and the longer form on it. The heading
    # promises something to send and until 2026-10-24 nothing in <main> led
    # back to it.
    "faq_go": "Merr auditimin tënd falas",
    "faq": [
        ("Sa kushton?",
         "Faqet e internetit nisin nga 400 €, dhe nga 1.600 € me funksione me "
         "porosi. SEO kushton 700 €, vetëm një herë. <a href=\"/prices/\">Çmimet "
         "e 2027</a> thonë çfarë merr me secilin."),
        ("Sa shpejt fillon të funksionojë?",
         "Dy ritme të ndryshme. Një skedë në hartë mund të lëvizë brenda një" + NL +
         "muaji. Kërkimi i zakonshëm është shumë më i ngadaltë, prandaj i kemi" + NL +
         "kushtuar një faqe të tërë."),
        ("Çfarë ndodh pasi dërgoj formularin?",
         "Merr një dokument të shkruar, jo një ftesë për takim. Thotë çfarë do" + NL +
         "të ndryshonim dhe në çfarë radhe. Nëse përgjigjja e ndershme është që" + NL +
         "paratë e tua rrinë më mirë diku tjetër, thotë atë."),
        ("A duhet ta ndërrojmë faqen?",
         "Zakonisht jo. Shumica e faqeve kanë nevojë për riparime dhe jo për" + NL +
         "një faqe të re, dhe një faqe e re që nuk duhej hedh poshtë" + NL +
         "pozicionin që e vjetra kishte fituar."),
        ("Çfarë nuk bëni?",
         "Shtypin, prodhimin e videove dhe postimet në rrjete sociale me kalendar." + NL +
         "Një katalog që faqosim i shkon shtypshkronjës sate si skedar përfundimtar. Nuk" + NL +
         "menaxhojmë as fushata me buxhete që nuk i mbajnë. Ta dish tani" + NL +
         "kushton më pak për të dy se ta dish në muajin e tretë."),
    ],
    "cta": "Bëhu i gjetshëm për atë që ofron.",
    "cta_note": "Të përgjigjemi me një plan dhe një çmim të qartë. Nëse nuk "
                "jemi njerëzit e duhur, ta themi.",
}

# The hero's ask, and the site's only ask. Every sentence stays short: the
# panel is narrow, the 4 error messages are read aloud when a field is invalid,
# and each one says what to do rather than what went wrong.
FORM = {
    "src": "888de882",

    # "auditim i faqes" is banned, so the audit is named and its object follows
    # separately. This is also NOT chrome_sq.BAND_CTA ("Merr një auditim
    # falas"), which is a different string on the same page, as in English.
    "h": "Merr një auditim falas për faqen tënde.",
    "lead": "Një PDF {turnaround}. Çfarë funksionon, çfarë" + NL +
            "jo, çfarë të rregullosh së pari.",
    "done_h": "U dërgua. Kontrollo emailin.",
    "done": "Auditimi vjen {turnaround}. S'ka gjë aty? Një rresht te" + NL +
            "{email} dhe ta" + NL +
            "ridërgojmë.",
    "url_label": "Faqja jote",
    # The example domain is localised, like the copy. An Albanian reader parses
    # "dyqaniyt.al" as "dyqani yt" and reads it as an example at a glance.
    "url_placeholder": "dyqaniyt.al",
    "url_title": "Adresa jote e internetit, për shembull dyqaniyt.al",
    "url_err": "Një adresë interneti, si" + NL +
               "dyqaniyt.al.",
    "no_site_label": "Nuk kam faqe",
    "no_site_hint": "Atëherë planifikojmë një.",
    "owner_label": "Emri yt",
    "owner_err": "Kujt t'ia dërgojmë?",
    "email_label": "Email ose WhatsApp",
    "email_err": "Një email ose numër WhatsApp.",
    "category_label": "Me çfarë merresh",
    "category_err": "Orë, parukeri," + NL +
                    "ngrohje. Mjafton një fjalë.",
    # 7 characters, shorter than the 11 of chrome_sq.JS_SENDING ("Po
    # dërgohet") which replaces it mid-submit, so the button only ever grows
    # once and by the width chrome_sq.py already accepted.
    "send": "Dërgoje",
    "alt": "Ose <a href=\"{email_href}\">na shkruaj një email</a>, ose" + NL +
           "<a href=\"{wa_href}\">WhatsApp</a>.",
    "fine": "E përdorim për auditimin, asgjë tjetër. <a href=\"/privacy/\">Si e trajtojmë</a>.",
    "sample": "Shiko një faqe nga një auditim i vërtetë.",
}
