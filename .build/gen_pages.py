"""Emit the four service pages from content.py through shell.py, once per language.

Run from the project root:  python .build/gen_pages.py
Writes only when bytes change, so a second run reports nothing.

The copy is never imported from content.py directly. i18n.load() is the only
door, because it is the thing that shape-checks a translation and raises on a
missing key rather than quietly serving the English one.
"""
import io
import json
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i18n  # noqa: E402
import l10n  # noqa: E402
from proof_chart import growth_chart  # noqa: E402
import price_data  # noqa: E402
import shell  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NL = chr(10)
EM_DASH = chr(0x2014)

# Drawings, in one grammar: orthogonal stepped lines, no curves except the
# answer panel, no numerals inside any figure. They carry no captions: a
# drawing that needs a caption is not working.
#
# Every hex here is a token from css/tokens.css and gate check 31 now scans
# this file for it. It did not until these drawings had already sat on the
# retired palette through a rebrand, which is the whole reason the check
# exists. The hairline is --edge, the structure colour, because a 1.22:1 line
# inside a 160px drawing is a line nobody sees.
FIGS = {
    "ladder": '''<path fill="none" stroke="#A6ADB9" stroke-width="1" d="M8 24 H152 M8 40 H152 M8 56 H152 M8 72 H152 M8 88 H152 M8 104 H152 M8 120 H152 M8 136 H152 M8 152 H152"/>
              <rect x="8" y="92" width="44" height="12" fill="none" stroke="#5A6070" stroke-width="1.5"/>
              <path fill="none" stroke="#13161C" stroke-width="2" d="M8 152 H36 V136 H60 V120 H84 V104 H108 V88 H122 V72 H134 V56 H142 V40 H148 V24"/>
              <path fill="none" stroke="#D8232A" stroke-width="2" d="M142 20 H146 V16 H150 V12 H154"/>''',

    "citation": '''<rect x="8" y="8" width="144" height="64" rx="8" fill="none" stroke="#5A6070" stroke-width="1.5"/>
              <rect x="22" y="22" width="100" height="5" fill="#A6ADB9"/>
              <rect x="22" y="34" width="116" height="5" fill="#A6ADB9"/>
              <rect x="22" y="46" width="84" height="5" fill="#A6ADB9"/>
              <path fill="none" stroke="#13161C" stroke-width="2" d="M24 72 V92 H62 V112 H100 V126"/>
              <rect x="100" y="126" width="44" height="18" fill="none" stroke="#13161C" stroke-width="2"/>
              <path fill="none" stroke="#D8232A" stroke-width="2" d="M140 122 H144 V118 H148 V114 H152"/>''',

    "instrument": '''<path fill="none" stroke="#A6ADB9" stroke-width="1" d="M20 28 V148 M32 28 V148 M44 28 V148 M56 28 V148 M68 28 V148 M80 28 V148 M92 28 V148 M104 28 V148 M116 28 V148 M128 28 V148 M140 28 V148"/>
              <rect x="8" y="8" width="144" height="144" fill="none" stroke="#13161C" stroke-width="2"/>
              <path fill="none" stroke="#13161C" stroke-width="2" d="M8 24 H152"/>
              <rect x="13" y="13" width="3" height="3" fill="#13161C"/><rect x="19" y="13" width="3" height="3" fill="#13161C"/><rect x="25" y="13" width="3" height="3" fill="#13161C"/>
              <rect x="20" y="40" width="68" height="48" fill="#13161C"/>
              <path fill="none" stroke="#5A6070" stroke-width="1.5" stroke-dasharray="4 4" d="M10 104 H150"/>
              <rect x="132" y="32" width="8" height="8" fill="#D8232A"/>''',

    # /systems/ is the 5th service and the only one that never had a mark,
    # because it is emitted from docs.py through gen_docs and was never in this
    # table. A month sheet: ruled rows, the columns filled in, and the total
    # already sitting there on the 1st, which is the sentence the page opens on.
    "ledger": '''<rect x="8" y="8" width="144" height="144" fill="none" stroke="#13161C" stroke-width="2"/>
              <path fill="none" stroke="#13161C" stroke-width="2" d="M8 36 H152"/>
              <path fill="none" stroke="#A6ADB9" stroke-width="1" d="M8 58 H152 M8 80 H152 M8 102 H152 M8 124 H152"/>
              <path fill="none" stroke="#A6ADB9" stroke-width="1" d="M96 36 V152"/>
              <rect x="20" y="46" width="46" height="5" fill="#5A6070"/>
              <rect x="20" y="68" width="62" height="5" fill="#5A6070"/>
              <rect x="20" y="90" width="38" height="5" fill="#5A6070"/>
              <rect x="20" y="112" width="54" height="5" fill="#5A6070"/>
              <rect x="108" y="46" width="30" height="5" fill="#13161C"/>
              <rect x="108" y="68" width="30" height="5" fill="#13161C"/>
              <rect x="108" y="90" width="30" height="5" fill="#13161C"/>
              <rect x="108" y="112" width="30" height="5" fill="#13161C"/>
              <path fill="none" stroke="#13161C" stroke-width="2" d="M104 134 H144"/>
              <rect x="108" y="140" width="36" height="6" fill="#D8232A"/>''',

    # /audit/. A scorecard: 5 tracks, 4 of them filled to different lengths and
    # the 5th left as an empty dashed track, which is the page's own claim drawn
    # rather than written. The red is on the shortest bar, where ranking is
    # being lost and where the plan starts. Rule 17 forbids numerals in a
    # figure, so the scores are lengths and nothing is labelled.
    "scorecard": '''<path fill="none" stroke="#13161C" stroke-width="2" d="M22 12 V148 H152"/>
              <rect x="22" y="26" width="112" height="9" fill="#A6ADB9"/>
              <rect x="22" y="26" width="88" height="9" fill="#13161C"/>
              <rect x="22" y="52" width="112" height="9" fill="#A6ADB9"/>
              <rect x="22" y="52" width="104" height="9" fill="#13161C"/>
              <rect x="22" y="78" width="112" height="9" fill="#A6ADB9"/>
              <rect x="22" y="78" width="36" height="9" fill="#13161C"/>
              <rect x="22" y="104" width="112" height="9" fill="#A6ADB9"/>
              <rect x="22" y="104" width="66" height="9" fill="#13161C"/>
              <rect x="22.5" y="130.5" width="111" height="8" fill="none" stroke="#5A6070" stroke-width="1" stroke-dasharray="4 4"/>
              <path fill="none" stroke="#D8232A" stroke-width="2" d="M60 73 V92"/>''',

    "crossover": '''<path fill="none" stroke="#5A6070" stroke-width="1.5" stroke-dasharray="5 4" d="M8 84 H56 V80 H104 V76 H152"/>
              <path fill="none" stroke="#13161C" stroke-width="2" d="M8 140 H36 V124 H62 V104 H86 V72 H110 V50 H134 V28 H152"/>
              <rect x="84" y="78" width="4" height="4" fill="#D8232A"/>''',
}


def strip_tags(s):
    out, depth = [], 0
    for ch in s:
        if ch == "<":
            depth += 1
        elif ch == ">":
            depth -= 1
        elif depth == 0:
            out.append(ch)
    return "".join(out)


# ------------------------------------------------------------- contents ----
# gen_docs.py and gen_blog.py import all 3 of these from here, the way they
# already import out() and write(). The three page families emit their headings
# in three unrelated shapes and there is nothing to share about that, but the
# id under a heading and the link that names it have to be spelled by the same
# code or they are two spellings of one thing.

# Section photograph per service, written by .build/make_photos.py and named by
# the slug it uses. Placed after the SECOND section rather than the first: the
# first already closes with the svg fig, and two figures in a row read as a
# gallery instead of a rhythm on a page that runs over 5,000px.
#
# Deliberately below the fold and lazy. A photograph in the hero would become
# the phone LCP, and /web-design/'s own h1 is "A site that loads before your
# customer gives up", which is a promise the page has to keep about itself.
#
# .plate is reused rather than a new class: it already sets width:100%,
# height:auto and the hairline border, and a second class saying the same thing
# is a second place to change it.
# Empty since 2026-11-19: all four were generated pictures, not our own (see
# PHOTO_FOR in gen_docs.py). The mechanism stays for the day a real photograph
# of the work or the place exists; give it a slug here and a caption in chrome.
PHOTOS = {}
SIZES_PHOTO = "(min-width: 1000px) 620px, 90vw"

SLUG_MAX = 40

# Counted in entries, not in <h2> elements on the page: every page that gets
# one of these also closes with the ink band's heading, which is chrome and
# belongs in nobody's contents, so a document with 5 h2 has 4 entries here.
# Below 4 the list costs a reader more attention than the scrolling it saves
# him, which is what keeps it off the 4 /work/ pages at 3 headings each.
MIN_ENTRIES = 4


def slugify(text, prefix="s-"):
    """An English heading as an id: ASCII, lower case, hyphens, prefixed s-.

    The prefix is doing real work rather than decorating. These documents
    already carry main, audit, sent, contact, services, audit-h and 6 af- ids,
    and an id that collides with one of those does not fail loudly: it sends
    everybody who clicks that contents link to the form instead of the section.

    It is a parameter because h3 now needs ids too and h3 text can repeat an
    h2 on the same page. "s-" stays the default so every existing call site is
    untouched; sub-sections take "h-" and FAQ questions "q-", which makes a
    collision between the two levels impossible rather than unlikely.

    The NFKD pass looks redundant while the heading handed in is always the
    English one, and it is the thing that makes the English rule safe to break
    later. Without it "Cfare bejme" comes out of the Albanian as "far bjm",
    because encoding to ASCII drops a letter it cannot fold rather than
    complaining about it.
    """
    flat = unicodedata.normalize("NFKD", strip_tags(text))
    flat = "".join(ch for ch in flat if not unicodedata.combining(ch))
    flat = flat.encode("ascii", "ignore").decode("ascii").lower()
    flat = re.sub(r"[^a-z0-9]+", "-", flat).strip("-")
    # Stripped again after the cut, because 40 characters can land on a hyphen
    # and an id ending in one reads as a typo in every href that names it.
    # Cut back to the last separator rather than mid-word: an id is invisible
    # until somebody copies the URL, and "...which-parts-are-you" is visible
    # the moment they paste it.
    cut = flat[:SLUG_MAX]
    if len(flat) > SLUG_MAX and "-" in cut:
        cut = cut[:cut.rindex("-")]
    return prefix + cut.strip("-")


class Contents:
    """The "On this page" list, collected while the prose is being written.

    A contents list is either the same list the headings came from or it is a
    second list that drifts, and the drift is silent: the page still renders,
    every link still resolves, and one of them lands on the wrong section. So
    this is a collector rather than a pass over the finished HTML. A generator
    hands a heading over at the moment it writes it, gets back the id to put on
    it, and asks for the markup once the prose is done.

    The id is slugged from the ENGLISH heading and only the label is localised,
    so /it/systems/#s-what-we-build names the section /systems/#s-what-we-build
    names and a fragment survives being copied out of one language into
    another. i18n.same_shape() has already proved the English and the
    translation are the same length and in the same order, which is the whole
    reason pairing them by index is safe.
    """

    def __init__(self, lang):
        self.lang = lang
        self.items = []
        self.taken = set()

    def add(self, en_heading, label):
        """The id for the heading being written, and its entry in the list."""
        base = slugify(en_heading)
        hid, n = base, 1
        while hid in self.taken:
            n += 1
            hid = f"{base}-{n}"
        self.taken.add(hid)
        self.items.append((hid, label))
        return hid

    def markup(self, indent):
        """The block, or "" when the page is too short to have earned one.

        <nav> rather than <div>, because it is a set of navigation links and a
        screen reader should be able to jump to it. aria-labelledby rather than
        aria-label, because the name it would carry is already visible text
        above the list, and two names for one landmark is one of them going
        stale in a language nobody rereads.
        """
        if len(self.items) < MIN_ENTRIES:
            return ""
        pad = " " * indent
        rows = [
            f'{pad}<nav class="side-block side-toc" aria-labelledby="toc-h">',
            f'{pad}  <p class="side-h" id="toc-h">'
            f'{shell.ch(self.lang).SIDE_ON_THIS_PAGE}</p>',
            f'{pad}  <ul class="side-list">']
        rows += [f'{pad}    <li><a href="#{hid}">{label}</a></li>'
                 for hid, label in self.items]
        rows += [f"{pad}  </ul>", f"{pad}</nav>"]
        return NL.join(rows)


def jsonld(svc, lang):
    # Every @id is built from this page's own localised URL. Three languages
    # sharing one @id would be three documents claiming to be the same node,
    # and the last one crawled would win.
    url = shell.SITE + shell.localise("/" + svc["slug"] + "/", lang)
    home = shell.SITE + shell.localise("/", lang)
    graph = [
        {"@type": "Service", "@id": url + "#service",
         "name": svc.get("schema_name", svc["nav"]),
         "serviceType": svc.get("schema_name", svc["nav"]),
         "description": svc["description"], "url": url,
         "provider": {"@id": home + "#org"},
         # The 2 cities before the countries, because a local pack is decided
         # at city level and nothing on this site named one in schema until
         # 2026-08-23. Spelled the way the org node spells addressLocality,
         # WITHOUT the diaeresis, which is the opposite of how this studio
         # writes Durres in prose: .build/citations.md exists to keep every
         # directory listing matching the schema rather than the copy, and a
         # second spelling here would split the entity it is protecting.
         # Pavia joins the 2 Albanian cities on 2026-08-23. It is a claim about
         # where the service is offered rather than about where the studio
         # sits, which is the only reading areaServed has, and the org node has
         # claimed IT since launch. The page for it says plainly that there are
         # no Italian clients yet; this field would be the wrong place to say
         # something the prose contradicts.
         # sameAs is what turns a string into a place. Looked up against the
         # Wikidata API rather than recalled, because the same searches also
         # return a 1926 Albanian Navy patrol boat called Durres, a plant genus
         # called Pavia and a given name Milan: an assistant reading a bare
         # name has to guess, and a wrong ID here would claim this studio
         # serves somewhere it does not.
         "areaServed": [
             {"@type": "City", "name": "Durres",
              "sameAs": "https://www.wikidata.org/wiki/Q83285"},
             {"@type": "City", "name": "Tirana",
              "sameAs": "https://www.wikidata.org/wiki/Q19689"},
             {"@type": "City", "name": "Pavia",
              "sameAs": "https://www.wikidata.org/wiki/Q6259"},
             {"@type": "City", "name": "Milano",
              "sameAs": "https://www.wikidata.org/wiki/Q490"},
             # The other 4 Lombard provinces the blog already serves. Each has
             # had a Place node on its own post since it was written, and none
             # appeared here, so the graph offered the service in half the
             # region the prose covers. Same Q-numbers as gen_blog.CITY_OF,
             # which is the point of both lists using the same ids.
             {"@type": "City", "name": "Bergamo",
              "sameAs": "https://www.wikidata.org/wiki/Q628"},
             {"@type": "City", "name": "Brescia",
              "sameAs": "https://www.wikidata.org/wiki/Q6221"},
             {"@type": "City", "name": "Como",
              "sameAs": "https://www.wikidata.org/wiki/Q1308"},
             {"@type": "City", "name": "Varese",
              "sameAs": "https://www.wikidata.org/wiki/Q6285"},
             "AL", "IT", "Worldwide"],
         "availableLanguage": ["en", "it", "sq"]},
        # inLanguage goes HERE and not on the Service above it, and that is a
        # schema decision rather than a placement. inLanguage is a property of
        # CreativeWork; a Service is an Intangible and has availableLanguage,
        # which is already on it and means something else entirely: what
        # languages we can deliver the work in, not what language this document
        # is written in. The FAQPage is the CreativeWork on this page, so it is
        # the node that can answer the question. Check 37 validates the value
        # and never required the property, which is how 24 pages passed for
        # weeks while saying nothing at all about their own language.
        {"@type": "FAQPage", "@id": url + "#faq", "inLanguage": lang,
         "mainEntity": [{"@type": "Question", "name": q,
                         "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
                        for q, a in svc["faq"]]},
        {"@type": "BreadcrumbList", "@id": url + "#crumbs",
         "itemListElement": [
             {"@type": "ListItem", "position": 1,
              "name": shell.ch(lang).CRUMB_HOME, "item": home},
             {"@type": "ListItem", "position": 2, "name": svc["nav"], "item": url}]},
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph},
                      indent=2, ensure_ascii=False)


# -- signatures (2026-12-03) ---------------------------------------------------
# The owner: the pages "look all quite the same ... the main ones especially [should] look
# special like that pricing page". Each service page with a "sig" opens on something that
# belongs to its subject and can be used or checked, in a full-bleed band under the head
# (shell.main_block's band). Built from proof that already exists: the watch.al chart
# (proof_chart.py, the homepage's), the ask-the-assistants block (aiq_block, as on
# /audit/). The words live in content*.py; the look in css/services.css.

def signature_side(svc, lang):
    """The page's own module, in the hero's right half (2026-12-04). Was a full-bleed band under
    the head; the fresh review found four pages sharing that one shape (hero, band, big title,
    module left, right empty), where /prices/ looks like itself because its board starts at the
    top. Returns (side, under): the right-hand module, and anything for under the standfirst."""
    sig = svc.get("sig")
    if not sig:
        return None, ""
    L = shell.localise_html
    if sig["kind"] == "proof":
        # /seo/: the watch.al figures and chart on an ink card. The figures carry the colour
        # keys, so the chart needs no legend (proof_chart with no keys).
        stats = i18n.load("home", "STATS", lang)
        lis = NL.join(f'            <li><b class="stat-n">{l10n.dec(n, lang)}</b> <span class="stat-l">{label}</span></li>'
                      for n, label in stats)
        return NL.join([
            '        <div class="ph-side side-proof on-ink">',
            f'          <p class="side-h">{sig["h"]}</p>',
            '          <ul class="side-stats">',
            lis,
            '          </ul>',
            '          <figure class="chart-fig" data-reveal>',
            growth_chart(lang),
            f'            <figcaption class="side-cap">{sig["caption"]}</figcaption>',
            '          </figure>',
            f'          <p class="side-more"><a href="{shell.localise("/work/iglisi-watch/", lang)}">'
            f'{sig["more"]} {shell.ARROW}</a></p>',
            '        </div>']), ""
    if sig["kind"] == "ask":
        # /geo/: the question as one search bar with the trade and the town inside it.
        # Same hooks as aiq_block (data-aiq, #aiq-t, #aiq-c, a[data-base]), so js/main.js
        # rewrites the links as the visitor types; ChatGPT is the one filled button.
        from urllib.parse import quote
        before, rest = sig["q"].split("#T", 1)
        middle, after = rest.split("#C", 1)
        t0, c0 = sig["trade_default"], sig["city_default"]
        pats = {"q": sig["q"], "map": "#T #C"}
        enc = lambda pt: quote(pt.replace("#T", t0).replace("#C", c0), safe="")    # noqa: E731
        links = []
        for base, key, pk in AIQ_ENGINES:
            cls = ' class="sa-main"' if key == "chatgpt" else ""
            links.append(f'            <a{cls} href="{base}{enc(pats[pk])}" data-base="{base}" '
                         f'data-pat="{attr(pats[pk])}" target="_blank" rel="noopener noreferrer">{sig[key]}</a>')
        return NL.join([
            '        <div class="ph-side side-ask" data-aiq>',
            f'          <p class="side-h">{sig["h"]}</p>',
            '          <p class="sa-bar">',
            f'            <span>{before.strip()}</span>',
            f'            <label class="sr" for="aiq-t">{sig["trade_label"]}</label>'
            f'<input id="aiq-t" type="text" value="{attr(t0)}" size="{len(t0) + 1}" autocomplete="off" aria-describedby="aiq-note">',
            f'            <span>{middle.strip()}</span>',
            f'            <label class="sr" for="aiq-c">{sig["city_label"]}</label>'
            f'<input id="aiq-c" type="text" value="{attr(c0)}" size="{len(c0) + 1}" autocomplete="off" aria-describedby="aiq-note">',
            f'            <span>{after.strip()}</span>',
            '          </p>',
            '          <p class="aiq-go">',
            NL.join(links),
            '          </p>',
            f'          <p class="sa-proof" id="aiq-note">{L(sig["proof"], lang)}</p>',
            '        </div>']), ""
    if sig["kind"] == "budget":
        # /meta-ads/: the budget and our fee as two bars that grow with the slider, the total
        # under them. js/budget.js moves them; without it the default is shown.
        fee = price_data.PRICES["adds"][-1][0]          # Meta ads, from 400 a month
        lo, hi, at, step = sig["range"]
        m = lambda n: price_data.money(n, lang)                      # noqa: E731
        q = lambda x: x.replace('"', "&quot;")                       # noqa: E731
        return NL.join([
            f'        <div class="ph-side side-budget on-ink" data-budget data-fee="{fee}" '
            f'data-money="{price_data.MONEY[lang][0]}" data-sep="{price_data.MONEY[lang][1]}" '
            f'data-from="{q(sig["from"])}" data-hi="{q(sig["hi"])}">',
            f'          <p class="side-h">{sig["h"]}</p>',
            f'          <label class="bd-l" for="bd-r">{sig["slider"]} <output class="bd-val" for="bd-r">{m(at)}</output></label>',
            f'          <input id="bd-r" type="range" min="{lo}" max="{hi}" step="{step}" value="{at}" aria-describedby="bd-note">',
            f'          <p class="bd-scale"><span>{m(lo)}</span><span>{m(hi)}</span></p>',
            '          <div class="bd-bars">',
            f'            <div class="bar bar-b"><i></i><span>{sig["to_meta"]}</span><b class="bd-budget">{m(at)}</b></div>',
            f'            <div class="bar bar-f"><i></i><span>{sig["our_fee"]}</span><b>{sig["from"]} {m(fee)}</b></div>',
            '          </div>',
            f'          <p class="bd-total"><span>{sig["together"]}</span><b class="bd-sum" aria-live="polite">{sig["from"]} {m(at + fee)}</b></p>',
            f'          <p class="bd-note" id="bd-note">{sig["note"]}</p>',
            f'          <p class="bd-go"><a class="go-wa bd-wa" href="{shell.wa_text_href(lang, "WA_ADS")}" '
            f'target="_blank" rel="noopener noreferrer">{sig["wa"]} {shell.ARROW}</a></p>',
            f'          <script src="{shell.stamped("/js/budget.js")}" defer></script>',
            '        </div>']), ""
    if sig["kind"] == "sites":
        # /web-design/: three client sites as they look on a phone (captured 2026-12-04 from
        # the live sites), staggered, each opening its case; the three price steps go under
        # the standfirst. /work/ keeps the desktop crops, so the two pages no longer repeat.
        clients = {c["slug"]: c for c in i18n.load("clients", "CLIENTS", lang)}
        phones = (("vila-flamuri", "vila-flamuri"), ("iglisi", "iglisi-watch"), ("victoria", "victoria-boutique"))
        tiles = []
        for n, (img, slug) in enumerate(phones):
            c = clients[slug]
            fp = ' fetchpriority="high"' if n == 1 else ""      # the middle one is the largest
            tiles.append(
                f'            <li><a href="{shell.localise("/work/" + slug + "/", lang)}">'
                f'<img src="{shell.stamped("/assets/phones/" + img + "-phone.webp")}" width="480" height="1039" '
                f'alt="{attr(c["name"])}, {c["site"]}" decoding="async"{fp}>'
                f'<span>{c["name"]}</span></a></li>')
        prices = next(r for r in i18n.load("docs", "PAGES", lang) if r["url"] == "/prices/")
        board = prices["board"]
        steps = [f'          <li><a href="{shell.localise("/prices/", lang)}#build">'
                 f'<span class="st-from">{board["from"]}</span> <b class="st-price">{price_data.money(cost, lang)}</b> '
                 f'<span class="st-name">{name}</span></a></li>'
                 for (name, _t, _i), cost in zip(board["tiers"], price_data.PRICES["site"])]
        side = NL.join([
            '        <div class="ph-side side-phones">',
            '          <ul class="phones">',
            NL.join(tiles),
            '          </ul>',
            f'          <p class="side-more"><a href="{shell.localise("/work/", lang)}">{sig["h"]} {shell.ARROW}</a></p>',
            '        </div>'])
        under = NL.join([f'        <p class="st-h">{sig["steps_h"]}</p>', '        <ol class="steps">',
                         NL.join(steps), '        </ol>'])
        return side, under
    raise AssertionError("no such signature: " + sig["kind"])


def phone_figure(p, lang):
    """/seo/'s two jobs, drawn: a phone's results page with the map on top and the
    websites under it, numbered to the two labels beside it. A diagram, not a
    screenshot: no business is named in it and no ranking is claimed."""
    return NL.join([
        '          <figure class="sig-phone">',
        '            <div class="phone" aria-hidden="true">',
        f'              <p class="ph-q">{p["query"]}</p>',
        '              <div class="ph-map"><i></i><i></i><i></i></div>',
        '              <ul class="ph-list"><li></li><li></li><li></li></ul>',
        '              <ul class="ph-res"><li></li><li></li><li></li><li></li></ul>',
        '              <span class="ph-n ph-n1">1</span><span class="ph-n ph-n2">2</span>',
        '            </div>',
        '            <ol class="ph-keys">',
        f'              <li><b>1</b><span>{p["one"]}</span></li>',
        f'              <li><b>2</b><span>{p["two"]}</span></li>',
        '            </ol>',
        f'            <figcaption>{shell.localise_html(p["caption"], lang)}</figcaption>',
        '          </figure>'])


def render(svc, en_svc, posts, lang):
    c = shell.ch(lang)
    # The English chrome beside this language's, for the same reason en_svc
    # sits beside svc: 3 of the headings on this page are chrome strings, and
    # their ids have to be slugged from the English or /it/seo/#s-cosa-facciamo
    # and /seo/#s-what-we-do are the same section under two names.
    en_c = shell.ch("en")
    toc = Contents(lang)
    url = "/" + svc["slug"] + "/"
    page = {"url": url,
            "title": svc["title"] + " " + shell.DOT + " " + shell.BRAND,
            "description": svc["description"],
            "og_desc": svc.get("og_desc", svc["description"]),
            "jsonld": jsonld(svc, lang)}
    # A page with a signature (2026-12-03) carries the stylesheet that draws it.
    if svc.get("sig"):
        page["css"] = "/css/services.css"

    parts = [shell.head(page, lang), shell.header(lang, url)]
    mid = []
    a = mid.append
    side, under = signature_side(svc, lang)
    a('      <header class="page-head%s">\n' % (" has-side" if side else ""))
    if side:
        a('        <div class="ph-main">\n')
    a(shell.crumbs(lang, svc["nav"]) + "\n")
    a(f'        <h1 class="page-title">{svc["h1"]}</h1>\n')
    a(f'        <p class="standfirst">{shell.localise_html(svc["standfirst"], lang)}</p>\n')
    if side:
        if under:
            a(under + "\n")
        a('        </div>\n' + side + "\n")
    a('      </header>\n\n')
    a('      <div class="grid svc-body">\n        <div class="prose">\n')
    a(f'          <p class="lead">{shell.localise_html(svc["lead"], lang)}</p>\n\n')

    # This page emits h2 from 4 places, not 1: the sections below, then the
    # ledger, the exclusions and the FAQ, each of which is a chrome string. A
    # contents list built from svc["sections"] alone would be short by 3 on
    # every service page and nothing would say so, which is why every one of
    # the 4 goes through toc.add() at the line that writes it.
    # The figure used to sit at the top of the sidebar at 240px, where it was
    # decoration. These pages run 5,300px and 5,625px with nothing in the prose
    # column to look at, so it moves into the text after the first section and
    # gets the room to be read. Emitted once and not twice: the same mark
    # printed in two places reads as a mistake rather than as a rhythm.
    for i, ((heading, blocks), (en_heading, _en_blocks)) in enumerate(
            zip(svc["sections"], en_svc["sections"])):
        a(f'          <h2 id="{toc.add(en_heading, heading)}">{heading}</h2>\n')
        for b in blocks:
            a(f'          {shell.localise_html(b, lang)}\n')
        a("\n")
        if i == 0 and svc.get("sig", {}).get("phone"):
            a(phone_figure(svc["sig"]["phone"], lang) + "\n\n")
        elif i == 0:
            a('          <figure class="fig fig-body">\n')
            a('            <svg viewBox="0 0 160 160" aria-hidden="true">\n              ')
            a(FIGS[svc["fig"]] + "\n            </svg>\n          </figure>\n\n")
        if i == 1 and svc["slug"] in PHOTOS:
            a(shell.photo_figure(PHOTOS[svc["slug"]], lang) + "\n\n")

    do_id = toc.add(en_c.WHAT_WE_DO, c.WHAT_WE_DO)
    a(f'          <h2 id="{do_id}">{c.WHAT_WE_DO}</h2>\n')
    a('          <ol class="ledger" data-reveal-group>\n')
    # Zipped with the English the way the sections loop above is, and for the
    # same reason: the id is slugged from the ENGLISH title so that
    # /it/seo/#h-the-listing names the section /seo/#h-the-listing names.
    # same_shape has already proved the two lists are the same length and in
    # the same order, which is what makes pairing by index safe.
    for item, en_item in zip(svc["ledger"], en_svc["ledger"]):
        title, bodytext = item[0], item[1]
        a('            <li>\n')
        a(f'              <h3 id="{slugify(en_item[0], "h-")}">{title}</h3>\n')
        a(f'              <p>{shell.localise_html(bodytext, lang)}</p>\n')
        if len(item) > 2 and item[2]:
            a(f'              <p class="payoff">{shell.TICK}{svc["payoff"]}</p>\n')
        a('            </li>\n')
    a('          </ol>\n\n')

    if svc.get("exclusions"):
        dont_id = toc.add(en_c.WHAT_WE_DONT, c.WHAT_WE_DONT)
        a('          <section class="exclusions">\n')
        a(f'            <h2 id="{dont_id}">{c.WHAT_WE_DONT}</h2>\n')
        a('            <ul>\n')
        for x in svc["exclusions"]:
            a(f'              <li>{shell.localise_html(x, lang)}</li>\n')
        a('            </ul>\n          </section>\n\n')

    q_id = toc.add(en_c.QUESTIONS, c.QUESTIONS)
    a('          <section class="faq" data-reveal-group>\n')
    a(f'            <h2 id="{q_id}">{c.QUESTIONS}</h2>\n')
    for (q, ans), (en_q, _en_ans) in zip(svc["faq"], en_svc["faq"]):
        a('            <details class="faq-item">\n')
        a(f'              <summary><h3 class="faq-q" id="{slugify(en_q, "q-")}">{q}</h3></summary>\n')
        a(f'              <p>{shell.localise_html(ans, lang)}</p>\n')
        a('            </details>\n')
    a('          </section>\n')
    # Last thing in the prose column, under the questions and above nothing.
    # The copy on this page is content.py's, so that is the file whose commit
    # date this is. An empty return means git has never seen the file, and then
    # this emits no line at all rather than a blank one.
    upd = shell.updated("content", lang)
    if upd:
        a(upd + NL)
    a('        </div>\n\n')

    a(f'        <aside class="side" data-reveal-group aria-label="{c.ARIA_GLANCE}">\n')
    # Above every block under it, because those 3 send a reader somewhere else
    # and this one is the only thing in the column that moves him around the
    # page he chose to be on.
    contents = toc.markup(10)
    if contents:
        a(contents + NL + NL)
    note_h, note_b = svc["side_note"]
    a(f'          <div class="side-block">\n            <p class="side-h">{note_h}</p>\n')
    a(f'            <p>{shell.localise_html(note_b, lang)}</p>\n          </div>\n\n')
    # A post names its service in its own record, and the slug is not
    # translated, so this wiring survives the language it is read in.
    mine = [p for p in posts if p["service"][0] == "/" + svc["slug"] + "/"]
    if mine:
        # Derived from posts.py, never typed: a post names its service and
        # wires itself back here. A blog nothing links into is dead weight.
        a('          <div class="side-block">\n')
        a(f'            <p class="side-h">{c.SIDE_WRITTEN}</p>\n')
        a('            <ul class="side-list">\n')
        for post in sorted(mine, key=lambda x: (x["date"], x["slug"])):
            a(f'              <li><a href="'
              f'{shell.localise("/blog/" + post["slug"] + "/", lang)}">'
              f'{post["title"]}</a></li>\n')
        a('            </ul>\n          </div>\n\n')

    a(f'          <div class="side-block">\n            <p class="side-h">{c.SIDE_ALSO}</p>\n')
    a('            <ul class="side-list">\n')
    for href, label in svc["related"]:
        a(f'              <li><a href="{shell.localise(href, lang)}">{label}</a></li>\n')
    a('            </ul>\n          </div>\n        </aside>\n      </div>\n')
    parts.append(shell.main_block(''.join(mid)))
    parts.append(shell.footer(lang, url, svc["tail"], shell.ch(lang).SERVICE_BAND_NOTE))
    return shell.mark_answer("".join(parts))


def out(path, lang):
    """Where the file lands: English at the root, every other language under
    its own directory.

    The path handed in is the English one, the way page["url"] is, so no caller
    ever composes a localised path and no caller can compose a wrong one.
    """
    return path if lang == "en" else os.path.join(lang, path)


def form_source(name, lang):
    """The hidden `source` field on a form, which is per form AND per language.

    Two forms sharing one value already fails gate check 26. The reason it is
    worth failing over is downstream of the gate: `source` is the column the
    founder sorts the inbox by, so a shared value merges the homepage's leads
    into /start/'s and nothing in the mail says which page was read.
    """
    return name if lang == "en" else name + "-" + lang


# The assistants the "ask them yourself" block links to, each opened with the
# question already asked, and the map searched for the trade in the town. The
# third field picks the pattern: "q" is the page's question, "map" is "#T #C".
# Google's udm=50 is AI Mode; where it is not offered it is an ordinary search.
AIQ_ENGINES = (("https://chatgpt.com/?q=", "chatgpt", "q"),
               ("https://www.perplexity.ai/search?q=", "perplexity", "q"),
               ("https://www.google.com/search?udm=50&amp;q=", "google", "q"),
               ("https://www.google.com/maps/search/", "maps", "map"))


def attr(s):
    """A string made safe for a double-quoted attribute."""
    return (s.replace("&", "&amp;").replace('"', "&quot;")
             .replace("<", "&lt;").replace(">", "&gt;"))


def aiq_block(indent, s, trade, city):
    """The "ask them yourself" block: what you sell, your town, and 4 links that
    put the question to ChatGPT, Perplexity, Google and the map (2026-10-07).

    `s` holds the strings, already filled for the page's language: lead,
    trade_label, city_label, q (#T and #C are the 2 inputs), chatgpt,
    perplexity, google, maps, after, and optionally head and proof. The hrefs
    are written here with the defaults, so every link works with JS off;
    js/main.js rewrites them as the visitor types. Nothing is fetched (rule 30)
    and it is not a <form> (rule 20). The AIQ markers let gate check 11 treat
    it as the shared component it is, like the band, on the 16 pages it sits on.
    """
    from urllib.parse import quote
    pad = " " * indent
    pats = {"q": s["q"], "map": "#T #C"}

    def enc(p):
        return quote(p.replace("#T", trade).replace("#C", city), safe="")

    rows = [pad + "<!-- AIQ -->", f'{pad}<div class="aiq" data-aiq>']
    if s.get("head"):
        rows.append(f'{pad}  <p class="aiq-h">{s["head"]}</p>')
    rows += [f'{pad}  <p>{s["lead"]}</p>', f'{pad}  <div class="af-pair">']
    for fid, lab, val in (("aiq-t", s["trade_label"], trade), ("aiq-c", s["city_label"], city)):
        rows += [f'{pad}    <div class="field">',
                 f'{pad}      <label for="{fid}">{lab}</label>',
                 f'{pad}      <input id="{fid}" type="text" value="{attr(val)}" '
                 f'autocomplete="off" aria-describedby="aiq-note">',
                 f'{pad}    </div>']
    rows += [f'{pad}  </div>', f'{pad}  <p class="aiq-go">']
    for base, key, pk in AIQ_ENGINES:
        rows.append(f'{pad}    <a href="{base}{enc(pats[pk])}" data-base="{base}" '
                    f'data-pat="{attr(pats[pk])}" target="_blank" '
                    f'rel="noopener noreferrer">{s[key]}</a>')
    rows.append(f'{pad}  </p>')
    if s.get("proof"):
        rows.append(f'{pad}  <p class="aiq-proof">{s["proof"]}</p>')
    rows += [f'{pad}  <p class="aiq-note" id="aiq-note">{s["after"]}</p>',
             f'{pad}</div>', pad + "<!-- /AIQ -->"]
    return NL.join(rows)


# The "email" field on every form takes an email address OR a WhatsApp number
# (2026-10-07): the people this site sells to live on WhatsApp, and a field
# that demands an email is where some of them stop. Native constraint
# validation, so it holds with JS off; the field keeps name="email", so check
# 26, the intake worker and the queue are unchanged. Either an address with an
# @ and a dot, or 7 to 19 digits and spaces with an optional leading +.
CONTACT_PATTERN = r"[^@\s]+@[^@\s]+\.[^@\s]+|\+?[0-9][0-9 ]{6,18}"


def form_subject(name, lang):
    """The hidden `subject` field: the subject line of the lead email.

    One English prefix in every language, because it is read by the inbox and by
    the Minafy intake worker, never by a visitor. The worker queues an audit only
    when the subject matches "free audit request via minarank studio", and until
    2026-10-07 each form translated its own subject, so 8 of the 9 forms reached
    the inbox and never the queue. The source after the dot still says which
    form, in which language, sent it.
    """
    return f"Free audit request via {shell.BRAND} {shell.DOT} {form_source(name, lang)}"


def write(path, content):
    assert EM_DASH not in content, "em-dash in " + path
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    old = None
    if os.path.exists(full):
        old = io.open(full, encoding="utf-8", newline="").read()
    if old == content:
        print("unchanged", path)
        return False
    io.open(full, "w", encoding="utf-8", newline=NL).write(content)
    print("wrote    ", path, len(content), "bytes")
    return True


if __name__ == "__main__":
    # The copy is loaded once per language rather than once per page, because
    # i18n.load() shape-checks and stamp-checks the whole module every call and
    # 4 pages would pay for that 4 times over for one answer.
    changed = total = 0
    for lg in i18n.LANGS:
        services = i18n.load("content", "SERVICES", lg)
        # The English record travels beside the localised one so the ids can be
        # slugged from headings a translator never touched. Pairing is by
        # index, which is the one pairing i18n.same_shape() has already proved,
        # rather than by a slug the translation carries its own copy of.
        en_services = i18n.load("content", "SERVICES", "en")
        posts = i18n.load("posts", "POSTS", lg)
        for s, en_s in zip(services, en_services):
            if write(out(os.path.join(s["slug"], "index.html"), lg),
                     render(s, en_s, posts, lg)):
                changed += 1
            total += 1
    print(f"{changed} page(s) changed of {total}")
