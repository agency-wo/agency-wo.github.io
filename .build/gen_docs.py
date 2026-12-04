"""Emit /systems/, /studio/, /prices/ and /start/ from docs.py through shell.py.

These three are deliberately unlike each other and unlike the service pages.
Systems is a story then three ways in. Studio is the studio talking, set off
the usual axis. Start is a short instruction sheet with no ledger at all.

Every sentence on them now lives in docs.py, so the site can be translated
without a translator opening this file. What is left here is the part a
translator must not be able to touch: the elements, the classes, the ids, the
form's field names, and the addresses.

Run from the project root:  python .build/gen_docs.py
"""
import html
import json
import os
import sys
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import i18n  # noqa: E402
import shell  # noqa: E402
from gen_pages import (FIGS, CONTACT_PATTERN, Contents, aiq_block, form_source, form_subject, out, slugify,  # noqa: E402
                       strip_tags, write)

# Which of these 3 pages carries a mark, keyed by URL rather than by a field in
# docs.py. The 4 service pages name their figure in content.py, but adding the
# same field here would change the shape of every PAGES record in all 3
# languages and re-stamp copy that nobody translated. The URL is already the
# key LD uses 30 lines down, and a figure is structure, not a sentence.
#
# /studio/ and /start/ get nothing: one is a person talking and the other is an
# instruction sheet, and neither has a mechanism worth drawing.
FIG_FOR = {"/systems/": "ledger", "/audit/": "scorecard"}
# A page with parts no other page has gets its own stylesheet, so the rest do not carry it.
CSS_FOR = {"/sap/": "/css/tools.css", "/systems/": "/css/tools.css"}
# The hero's right half, per page (2026-12-04): each page's own module beside its headline, the
# way /prices/ opens on its board. builder: the task builder and the line introducing it;
# fig: the page's first figure (the real audit page); form: the page's form, so the action is in
# the first screen; facts: the studio's checkable facts; code: an ABAP example for /sap/. A block
# taken into the hero leaves the body, so nothing shows twice.
SIDE_FOR = {"/systems/": "builder", "/audit/": "fig", "/start/": "form", "/studio/": "facts", "/sap/": "code"}

# The ABAP shown on /sap/: a CDS view entity over S/4HANA's released sales document items. Code is
# the same in every language; only the title and caption around it are translated.
SAP_CODE = (
    ("an", "@AccessControl.authorizationCheck: #CHECK"),
    ("an", "@EndUserText.label: 'Sales order items'"),
    ("kw", "define view entity", " ZI_SalesOrderItem"),
    ("kw", "  as select from", " I_SalesDocumentItem"),
    ("", "{"),
    ("kw", "  key", " SalesDocument,"),
    ("kw", "  key", " SalesDocumentItem,"),
    ("", "      Material,"),
    ("an", "      @Semantics.quantity.unitOfMeasure: 'OrderQuantityUnit'"),
    ("", "      OrderQuantity,"),
    ("", "      OrderQuantityUnit"),
    ("", "}"),
)


# The section photograph, keyed by URL for the same reason FIG_FOR is. Only
# /systems/ takes one: it is the fifth service, and the other four live in
# content.py and take theirs in gen_pages. It goes before the THIRD h2 so it
# does not land on top of the mark that FIG_FOR already puts before the second.
#
# /studio/ takes one although FIG_FOR deliberately skips it. That exclusion is
# about the drawn mark, and the reason given is that a person talking has no
# mechanism worth drawing. A photograph is not a diagram of a mechanism, and a
# page about how the work is done is the one place a quiet workspace belongs.
#
# /audit/ takes the stairway. It runs 29 KB of HTML behind a single drawn mark,
# and the climb is the one motif on this site that is already the identity:
# rule 4 says ascension equals ranking. /work/ gets none, because it already
# carries six client plates and a seventh picture there is a gallery.
# Empty since 2026-11-19: these were generated pictures (make_photos.py), and the
# conversion research found that stock and generated images cost trust, and that
# /studio/'s read as the studio itself. /studio/ and /audit/ now carry real ones
# as "fig" blocks in docs.py; /systems/ has none until a real one exists.
PHOTO_FOR = {}
SIZES_PHOTO = "(min-width: 1000px) 620px, 90vw"

S = shell.SITE
NL = chr(10)
CRLF = chr(13) + chr(10)

# /start/ has an aside and 5 h2, so counting alone would give it a contents
# list. It is excluded by construction instead, and here rather than in the
# threshold, because the page has exactly one job: rule 20 gives it a single
# ask and the audit form is it. A jump list beside that form is a second thing
# to decide about before answering the first, and it would sit above the block
# that carries the address and the number somebody came here for.
NO_CONTENTS = ("/start/",)

# Which page's form goes UNDER the prose instead of above it, and the hidden
# `source` each form reports itself by. Both are keyed by URL for the reason
# FIG_FOR gives 12 lines up: they are structure and protocol, not sentences, so
# they may not live in docs.py where a translator could reach them.
#
# /start/ is an instruction sheet and its form is the instruction, so it opens
# with it. /audit/ is an argument and its form is the conclusion, so it closes
# with it. Nothing is lost by that: AUDIT_URL carries the #audit fragment, so
# the header and the ink band land a decided reader on the form wherever it
# sits, and an undecided one meets it after the case has been made.
#
# `source` is the column the founder sorts the inbox by. Two forms sharing a
# value already fails gate check 26, and the failure it is really preventing is
# downstream of the gate: leads from 2 pages merged into one bucket with
# nothing in the mail saying which page was read.
FORM_LAST = ("/audit/",)
FORM_SOURCE = {"/start/": "start-audit", "/audit/": "audit-page"}


from price_data import MONEY, PRICES, money  # noqa: E402,F401  (rule 25's figures)
SITE_PICKED = 2                 # the step that is picked when the page opens
PAGES_RANGE = (4, 80, 12)       # catalogue pages: least, most, shown first
def board(rec, lang):
    """The price board: three steps, four extras and a running total.

    Not a <form>: rule 20 keeps one ask per page and nothing here takes anything
    from the visitor. Every figure and sentence is in the markup; without
    js/prices.js the inputs and the total stay out of sight and what is left is a
    priced list (rule 32)."""
    b = rec["board"]
    t = lambda s: fill(s, lang)                                      # noqa: E731
    q = lambda s: fill(s, lang).replace('"', "&quot;")               # noqa: E731
    attrs = {"money": MONEY[lang][0], "sep": MONEY[lang][1], "from": b["from"],
             "pages": b["pages"], "total": b["total"], "month": b["month"],
             "month-only": b["month_only"], "empty": b["empty"], "hi": b["hi"],
             "subject": b["subject"], "see": b["sum_h"]}
    data = "".join(f' data-{k}="{q(v)}"' for k, v in attrs.items())
    R = [f'      <div class="pb" id="build" data-pb{data}>',
         f'        <h2>{t(b["h"])}</h2>',
         '        <div class="pb-grid">',
         '          <div class="pb-pick">',
         '            <fieldset>',
         f'              <legend id="pb-site-h">{t(b["site_h"])}</legend>',
         '              <div class="pb-stairs">']
    for i, ((name, text, items), cost) in enumerate(zip(b["tiers"], PRICES["site"])):
        on = " checked" if i == SITE_PICKED else ""
        R += [f'                <label class="pb-step" for="pb-s{i + 1}" data-cost="{cost}" data-from="1">',
              f'                  <input id="pb-s{i + 1}" type="radio" name="pb-site" aria-describedby="pb-s{i + 1}-d"{on}>',
              f'                  <span class="pb-from">{t(b["from"])}</span>',
              f'                  <span class="pb-price">{money(cost, lang)}</span>',
              f'                  <span class="pb-name">{t(name)}</span>',
              f'                  <span class="pb-text" id="pb-s{i + 1}-d">{t(text)}</span>']
        R += [f'                  <span class="pb-li">{t(x)}</span>' for x in items]
        R.append('                </label>')
    R += ['              </div>',
          f'              <label class="pb-none" for="pb-s0"><input id="pb-s0" type="radio" name="pb-site" aria-describedby="pb-site-h">{t(b["none"])}</label>',
          '            </fieldset>',
          '            <fieldset>',
          f'              <legend>{t(b["add_h"])}</legend>']
    for i, ((name, unit, text), (cost, per, frm)) in enumerate(zip(b["adds"], PRICES["adds"])):
        lead = f'<span class="pb-from">{t(b["from"])}</span> ' if frm else ""
        tail = f'<span class="pb-unit">{t(unit)}</span>' if unit else ""
        flag = ' data-from="1"' if frm else ""
        R += ['              <div class="pb-row">',
              f'                <label class="pb-add" for="pb-a{i + 1}" data-cost="{cost}" data-per="{per}"{flag}>',
              f'                  <input id="pb-a{i + 1}" type="checkbox" aria-describedby="pb-a{i + 1}-d">',
              f'                  <span><span class="pb-name">{t(name)}</span><span class="pb-text" id="pb-a{i + 1}-d">{t(text)}</span></span>',
              f'                  <span class="pb-cost">{lead}<span class="pb-price">{money(cost, lang)}</span>{tail}</span>',
              '                </label>']
        if per == "page":
            lo, hi, at = PAGES_RANGE
            R += ['                <div class="pb-range">',
                  f'                  <label for="pb-pages">{t(b["pages_l"])}</label>',
                  f'                  <input id="pb-pages" type="range" aria-describedby="pb-pages-n" min="{lo}" max="{hi}" step="2" value="{at}">',
                  f'                  <output id="pb-pages-n" for="pb-pages">{t(b["pages"]).replace("{n}", str(at))}</output>',
                  '                </div>']
        R.append('              </div>')
    R += ['            </fieldset>',
          '          </div>',
          '          <div class="pb-sum" id="your-project">',
          f'            <p class="pb-sum-h">{t(b["sum_h"])}</p>',
          '            <ul class="pb-lines"></ul>',
          '            <p class="pb-total" aria-live="polite"><span class="pb-total-n"></span>'
          '<span class="pb-total-m"></span></p>',
          f'            <p class="pb-note">{t(b["note"])}</p>',
          f'            <p class="pb-go"><a class="cta" href="{shell.wa_audit_href(lang)}" target="_blank" '
          f'rel="noopener noreferrer">{t(b["wa"])} {shell.ARROW}</a></p>',
          f'            <p class="pb-mail"><a href="mailto:{shell.EMAIL}">{t(b["mail"])}</a></p>',
          '          </div>',
          '        </div>',
          '        <a class="pb-bar" href="#your-project"><b></b><span></span></a>',
          '      </div>',
          f'      <script src="{shell.stamped("/js/prices.js")}" defer></script>']
    return NL.join(R)


# ----------------------------------------------------------- copy, filled ---

def enc(text, safe=""):
    """Percent-encode one field of a mailto:.

    The three subject lines were typed pre-encoded, as `Delete%20my%20details`.
    Hand-encoding survives exactly as long as the copy is ASCII: the day the
    Italian subject line carries an accent, a hand-encoder is silently wrong
    and a stranger's mail client opens mangled text. The plain sentence lives
    in docs.py now and this does the encoding.

    `safe` is what stays literal. The subjects pass nothing, so a space becomes
    %20 as before. The brief passes space, comma and colon, because that is
    what its href already carried and this refactor changes no emitted byte.
    """
    return quote(text, safe=safe)


EMAIL_LINK = f'<a href="mailto:{shell.EMAIL}">{shell.EMAIL}</a>'


def delete_link(lang):
    """The address plus the subject line that says why you are writing.

    The subject is a sentence, so it belongs to the language of the page the
    link sits on: a reader of the Albanian privacy page should not have to send
    an English subject line to have his details deleted.
    """
    subject = i18n.load("docs", "MAIL_SUBJECTS", lang)["delete"]
    return (f'<a href="mailto:{shell.EMAIL}'
            f'?subject={enc(subject)}">{shell.EMAIL}</a>')


def tokens(lang):
    """The facts a sentence is allowed to name without retyping them. A whole
    <a> where the label is the address itself, since that is the same word in
    every language; a bare href where the label is copy and the translator
    writes it.

    It is a function rather than the constant it used to be because two of the
    six now differ per language, and a dict built once at import would have
    served the first language's turnaround to all three.
    """
    return {
        "{brand}": shell.BRAND,
        "{turnaround}": shell.turnaround(lang),
        "{email}": EMAIL_LINK,
        "{email_delete}": delete_link(lang),
        "{wa_href}": shell.wa_audit_href(lang),
        # The directory anchors, label and all. A directory name is a proper
        # noun and is the same word in all 3 languages, which is the case the
        # docstring above describes; the sentence around it is copy and each
        # translation writes its own. The address stays in shell.DIRECTORIES.
        # The last pair is joined by the language's "and" (LIST_AND below).
        "{listings}": shell.directory_links(LIST_AND[lang]),
    }


# The word that joins the last two directories inside the /studio/ sentence.
# Grammar, not copy: the sentences around {listings} stay in docs*.py.
LIST_AND = {"en": "and", "it": "e", "sq": "dhe"}


def fill(s, lang):
    for k, v in tokens(lang).items():
        s = s.replace(k, v)
    # After the tokens, never before: {email} expands to a whole <a>, and a
    # copy string is allowed to carry its own link into a page of this site.
    return shell.localise_html(s, lang)


def txt(indent, s, lang):
    """One copy string, ready to drop into markup at `indent`.

    A newline in a copy string is a soft wrap and nothing else: it says where
    the emitted line breaks, and every leading space comes from here. That is
    the whole reason the prose could leave the f-strings at all, because the
    wraps in this site were made by hand and no rule reproduces them.
    """
    return (NL + " " * indent).join(fill(s, lang).split(NL))


def flat(s, lang):
    """A copy string as JSON-LD wants it: one line, no tags."""
    return strip_tags(" ".join(fill(s, lang).split(NL)))


# ---------------------------------------------------------------- blocks ----

# A blank line announces a new movement. Everything else in a prose column
# runs on without one, which is why this is a list and not a rule about tags.
BREAK_BEFORE = ("h2", "who")



def block(indent, b, lang, en=None, toc=None):
    kind = b[0]
    pad = " " * indent
    if kind == "h2":
        text = fill(b[1], lang)
        # A heading gets an id only where something links to it. On a page with
        # no contents list this emits the byte it emitted before, so /studio/
        # and /start/ are untouched by any of this.
        if toc is None:
            return f'{pad}<h2>{text}</h2>'
        return f'{pad}<h2 id="{toc.add(en[1], text)}">{text}</h2>'
    if kind == "lead":
        return f'{pad}<p class="lead">{txt(indent + 2, b[1], lang)}</p>'
    if kind == "p":
        return f'{pad}<p>{txt(indent + 2, b[1], lang)}</p>'
    if kind == "who":
        return f'{pad}<p class="hero-who">{txt(indent + 2, b[1], lang)}</p>'
    if kind == "ul":
        rows = [pad + "<ul>"]
        for item in b[1]:
            rows.append(f'{pad}  <li>{txt(indent + 4, item, lang)}</li>')
        rows.append(pad + "</ul>")
        return NL.join(rows)
    if kind == "ledger":
        rows = [pad + '<ol class="ledger" data-reveal-group>']
        # The id is cut from the ENGLISH heading, so a fragment copied out of
        # the Albanian page still names the same section on the English one.
        # No English in hand means no id rather than one slugged from the
        # translation, which would spell the same section 3 different ways.
        # aside() calls block() without en, which is the case this guards.
        en_led = en[1] if en else None
        for i, (heading, bodytext) in enumerate(b[1]):
            hid = f' id="{slugify(en_led[i][0], "h-")}"' if en_led else ""
            rows.append(pad + "  <li>")
            rows.append(f'{pad}    <h3{hid}>{txt(indent + 6, heading, lang)}</h3>')
            rows.append(f'{pad}    <p>{txt(indent + 6, bodytext, lang)}</p>')
            rows.append(pad + "  </li>")
        rows.append(pad + "</ol>")
        return NL.join(rows)
    if kind == "cards":
        # Projects as cards (/sap/, 2026-12-03): a title, what it was about, and
        # three lines of what was built. Proof shown, not proof described.
        rows = [pad + '<ul class="cards">']
        for title, focus, lines in b[1]:
            rows += [pad + "  <li>",
                     f'{pad}    <h3>{fill(title, lang)}</h3>',
                     f'{pad}    <p class="card-focus">{fill(focus, lang)}</p>',
                     pad + "    <ul>"]
            rows += [f'{pad}      <li>{fill(x, lang)}</li>' for x in lines]
            rows += [pad + "    </ul>", pad + "  </li>"]
        rows.append(pad + "</ul>")
        return NL.join(rows)
    if kind == "builder":
        # The task builder (/sap/, 2026-12-03), the price board's sibling: groups
        # of choices that js/sap.js turns into the WhatsApp message and the email.
        # Not a <form> (rule 20, check 32): nothing is sent from the page itself.
        t = b[1]
        q = lambda s: fill(s, lang).replace('"', "&quot;")             # noqa: E731
        hi = fill(t["hi"], lang)
        wa = shell.wa_text_href(lang, t["prefill"])
        mail = "mailto:%s?subject=%s&body=%s" % (shell.EMAIL, quote(fill(t["subject"], lang)),
                                                 quote(hi))
        rows = [f'{pad}<div class="tb" data-tb data-hi="{q(t["hi"])}" data-empty="{q(t["empty"])}" '
                f'data-subject="{q(t["subject"])}">']
        for g, (legend, many, options) in enumerate(t["groups"]):
            kind_ = "checkbox" if many else "radio"
            rows += [f'{pad}  <fieldset class="tb-group">',
                     f'{pad}    <legend id="tb-{g}-h">{fill(legend, lang)}</legend>',
                     f'{pad}    <div class="tb-opts">']
            for o, opt in enumerate(options):
                rows.append(f'{pad}      <label class="tb-opt" for="tb-{g}-{o}"><input id="tb-{g}-{o}" '
                            f'type="{kind_}" name="tb-{g}" aria-describedby="tb-{g}-h"><span>{fill(opt, lang)}</span></label>')
            rows += [f'{pad}    </div>', f'{pad}  </fieldset>']
        rows += [f'{pad}  <div class="tb-out">',
                 f'{pad}    <p class="tb-out-h">{fill(t["out_h"], lang)}</p>',
                 f'{pad}    <p class="tb-msg" aria-live="polite"></p>',
                 f'{pad}    <p class="tb-note">{fill(t["note"], lang)}</p>',
                 f'{pad}    <p class="tb-go"><a class="go-wa tb-wa" href="{wa}" target="_blank" '
                 f'rel="noopener noreferrer">{fill(t["wa"], lang)} {shell.ARROW}</a></p>',
                 f'{pad}    <p class="tb-mail"><a href="{mail}">{fill(t["mail"], lang)}</a></p>',
                 f'{pad}  </div>',
                 f'{pad}</div>',
                 f'{pad}<script src="{shell.stamped("/js/builder.js")}" defer></script>']
        return NL.join(rows)
    if kind == "links":
        rows = [pad + '<ul class="side-list">']
        for href, label in b[1]:
            rows.append(f'{pad}  <li><a href="{shell.localise(href, lang)}">'
                        f'{fill(label, lang)}</a></li>')
        rows.append(pad + "</ul>")
        return NL.join(rows)
    if kind == "cta":
        lines = []
        if b[2] in CTA_NOTE:
            lines.append(pad + CTA_NOTE[b[2]].replace(NL, NL + pad))
        lines.append(f'{pad}<p><a class="cta" href="{cta_href(lang)[b[2]]}">'
                     f'{fill(b[1], lang)} {shell.ARROW}</a></p>')
        return NL.join(lines)
    if kind == "ask":
        # "Ask them yourself" on /audit/ (2026-10-07), class aiq because .ask is
        # the homepage's closing section. The hrefs are written here
        # with the default question, so the links work with JS off; js/main.js
        # rewrites them as the visitor types. Not a <form>: rule 20 keeps one ask
        # per page, and nothing here takes anything from the visitor.
        a = b[1]
        one = lambda k: " ".join(fill(a[k], lang).split(NL))  # noqa: E731
        return aiq_block(indent, {k: one(k) for k in a if not k.endswith("_default")},
                         one("trade_default"), one("city_default"))
    if kind == "fig":
        # A real picture inside the column (2026-11-19): a page of a delivered
        # audit on /audit/, client work on /studio/. Same .plate frame as the
        # case screenshots; alt and caption are copy and are translated, the
        # file, its size and its anchor are not. Lazy, because it is never the
        # first thing on the page.
        f = b[1]
        idattr = f' id="{f["id"]}"' if f.get("id") else ""
        return (f'{pad}<figure class="plate"{idattr}>' + NL
                + f'{pad}  <img src="{shell.stamped(f["src"])}" '
                  f'srcset="{shell.with_720(f["src"], f["w"])}" sizes="{SIZES_PHOTO}" '
                  f'width="{f["w"]}" height="{f["h"]}" alt="{fill(f["alt"], lang)}" '
                  f'loading="lazy" decoding="async">' + NL
                + f'{pad}  <figcaption>{fill(f["caption"], lang)}</figcaption>' + NL
                + f'{pad}</figure>')
    raise AssertionError("no such block kind: " + kind)


def blocks(indent, items, en_items, lang, toc):
    """Returns chunks, not one string, so the caller can drop a leading blank.

    A page whose prose opens with an h2 still wants no blank line above it,
    and /start/ opens with the audit form and then an h2 that does.

    en_items is the same list in English, paired by index because that is the
    pairing i18n.same_shape() has already proved. It is what the ids are cut
    from, so a fragment means the same thing in all 3 languages.
    """
    rows = []
    for b, en_b in zip(items, en_items):
        if b[0] in BREAK_BEFORE:
            rows.append("")
        rows.append(block(indent, b, lang, en_b, toc))
    return rows


# ------------------------------------------------------------- addresses ----

def cta_href(lang):
    """Where each /start/ call to action points. The label is copy; the address
    is protocol and is assembled here, so translating a page cannot break a
    mailto.

    Both the subject and the brief inside the body ARE copy, which is why this
    is derived per language: a prefilled mail nobody can read is a prefilled
    mail nobody sends.
    """
    subjects = i18n.load("docs", "MAIL_SUBJECTS", lang)
    brief = i18n.load("docs", "BRIEF", lang)
    return {
        "brief": ("mailto:" + shell.EMAIL +
                  "?subject=" + enc(subjects["brief"]) +
                  "&amp;body=" + enc(fill(brief, lang).replace(NL, CRLF),
                                     safe=" ,:")),
        "whatsapp": shell.wa_audit_href(lang),
        "call": "mailto:" + shell.EMAIL + "?subject=" + enc(subjects["call"]),
    }

# Addressed to whoever opens the booking account, not to a reader, so it is a
# note in the markup rather than a line of copy in docs.py.
CTA_NOTE = {
    "call": ("<!-- TODO(founder): paste the booking link here once the account "
             "exists." + NL +
             "     Until then this goes to email so nobody hits a dead end. -->"),
}


# ------------------------------------------------------------- the parts ----

def faq_section(indent, rec, en_rec, lang, toc, heading=None,
                en_heading=None, wrap=None, eyebrow=None, tail=None):
    """The FAQ heading is an h2 like any other and goes into the contents like
    any other. It is emitted from here rather than from the block list, which
    is exactly how a contents list built off rec["blocks"] would have missed
    it and been quietly short by one on the only page that has one."""
    pad = " " * indent
    # A post has no faq_h of its own. Rather than 10 new headings in 3
    # languages saying the same thing, the caller passes the chrome string
    # the service pages already use, so the whole site asks it the same way.
    h = fill(heading if heading is not None else rec["faq_h"], lang)
    en_h = en_heading if en_heading is not None else en_rec["faq_h"]
    hid = "" if toc is None else f' id="{toc.add(en_h, h)}"'
    # The 3 doc pages sit inside a column that already carries the page gutter,
    # so their FAQ needs no container and has never had one. The homepage lays
    # its own sections out and gives each one a .wrap; without it this section
    # had no max-width and no padding-inline, and ran off the left edge of the
    # phone. It cannot be fixed by nesting a second <section> because check 15
    # counts them, so the caller names a container class instead.
    inner = indent + (2 if wrap else 0)
    ipad = " " * inner
    rows = [pad + '<section class="faq" data-reveal-group>']
    if wrap:
        rows.append(f'{pad}  <div class="{wrap}">')
    # Optional, and passed only by the homepage. The 3 doc pages carry a page
    # title and a contents list above their FAQ, so they already say where you
    # are; the homepage runs seven bands and this was the fourth with no label
    # on it. Same optional-parameter shape as wrap above, for the same reason:
    # one caller needs something the others do not.
    if eyebrow:
        rows.append(f'{ipad}  <p class="eyebrow">{fill(eyebrow, lang)}</p>')
    rows.append(f'{ipad}  <h2{hid}>{h}</h2>')
    for (q, a), (en_q, _en_a) in zip(rec["faq"], en_rec["faq"]):
        rows.append(ipad + '  <details class="faq-item">')
        rows.append(f'{ipad}    <summary><h3 class="faq-q" id="{slugify(en_q, "q-")}">'
                    f'{txt(inner + 6, q, lang)}</h3></summary>')
        rows.append(f'{ipad}    <p>{txt(inner + 6, a, lang)}</p>')
        rows.append(ipad + "  </details>")
    # Optional, like wrap and eyebrow above and for the third time for the same
    # reason: one caller needs something the others do not. The homepage's FAQ
    # is the last thing in its <main> and heads itself "Before you send
    # anything", and <main> held no link to the form it meant. The 3 doc pages
    # each sit above the shared band with its own CTA and need no second one.
    #
    # Markup and not copy: the caller passes the whole anchor, because the
    # target is this page's own fragment and only the caller knows it.
    if tail:
        rows.append(f'{ipad}  <p class="faq-end">{tail}</p>')
    if wrap:
        rows.append(pad + "  </div>")
    rows.append(pad + "</section>")
    return NL.join(rows)


def aside(indent, spec, lang, toc=None):
    """An aria-label is read aloud, so it is copy. aria-describedby is wiring,
    so it is not, and it never leaves this file."""
    label, side_blocks = spec
    pad = " " * indent
    rows = [f'{pad}<aside class="side" data-reveal-group aria-label="{fill(label, lang)}">']
    if toc is not None:
        # Above the blocks that send a reader off the page, because it is the
        # only one in the column that moves him around the page he is on.
        contents = toc.markup(indent + 2)
        if contents:
            rows.append(contents)
    for heading, items in side_blocks:
        rows.append(pad + '  <div class="side-block">')
        rows.append(f'{pad}    <p class="side-h">{fill(heading, lang)}</p>')
        for b in items:
            rows.append(block(indent + 4, b, lang))
        rows.append(pad + "  </div>")
    rows.append(pad + "</aside>")
    return NL.join(rows)


def audit_section(rec, lang):
    """The audit form. Six fields at /start/, four at /audit/.

    The field names, the pattern and the hidden inputs are protocol and stay
    here. The pattern in particular is copied and never retyped: browsers
    compile it with the regex v flag, where an unescaped / or - in a character
    class is a syntax error, and a pattern that fails to compile is IGNORED
    rather than reported.

    TWO OPTIONAL FIELDS, and the record decides by carrying the copy or not
    carrying it. /start/ is reached by somebody who has already decided, so it
    asks six. /audit/ is read by somebody deciding, and that page promises in
    its own aside that the address is the whole ask; six fields one screen
    under that sentence would contradict the page.

    The condition is the presence of the LABEL rather than a flag, because a
    field with no label is a field nobody can name, and a record that carries
    the copy for a field it does not want is a record that has not decided.
    Gate check 26 reads the emitted order back out of the HTML and compares it
    to FORM_SHAPES_EN, so neither half can drift alone.
    """
    f = rec["form"]

    name_block = "" if "name_label" not in f else f'''

              <p class="field">
                <label for="af-name">{fill(f["name_label"], lang)}</label>
                <input id="af-name" name="name" type="text"
                  autocomplete="organization" required
                  aria-describedby="af-name-err">
                <span class="field-err" id="af-name-err">{txt(18, f["name_err"], lang)}</span>
              </p>'''

    pair_block = "" if "category_label" not in f else f'''

              <div class="af-pair">
                <p class="field">
                  <label for="af-category">{fill(f["category_label"], lang)}
                    <span class="field-opt">{fill(f["optional"], lang)}</span></label>
                  <input id="af-category" name="category" type="text"
                    aria-describedby="af-category-hint">
                  <span class="field-hint" id="af-category-hint">{txt(20, f["category_hint"], lang)}</span>
                </p>
                <p class="field">
                  <label for="af-city">{fill(f["city_label"], lang)}
                    <span class="field-opt">{fill(f["optional"], lang)}</span></label>
                  <input id="af-city" name="city" type="text"
                    autocomplete="address-level2" aria-describedby="af-city-hint">
                  <span class="field-hint" id="af-city-hint">{txt(20, f["city_hint"], lang)}</span>
                </p>
              </div>'''

    return f'''          <section class="audit" id="audit" aria-labelledby="audit-h">
            <h2 id="audit-h">{fill(f["h"], lang)}</h2>
            <p>{txt(14, f["lead"], lang)}</p>

            <div class="af-done" id="sent" tabindex="-1">
              <h3>{fill(f["done_h"], lang)}</h3>
              <p>{txt(16, f["done"], lang)}</p>
            </div>

            <form class="af" id="audit-form" method="POST"
              action="{shell.FORM_ENDPOINT}"
              {shell.form_js(lang)}>
              <input type="hidden" name="access_key" value="{shell.WEB3FORMS_KEY}">
              <input type="hidden" name="subject" value="{form_subject(FORM_SOURCE[rec["url"]], lang)}">
              <input type="hidden" name="redirect" value="{shell.form_redirect(shell.localise(rec["url"], lang))}">
              <input type="hidden" name="source" value="{form_source(FORM_SOURCE[rec["url"]], lang)}">
              <!-- Filled by js/main.js. Empty without JS, which is correct: an
                   empty value is an honest "we do not know" and the lead still
                   arrives. Named in the privacy line above the button. -->
              <input type="hidden" name="landed_on" value="">
              <input class="af-hp" type="checkbox" name="botcheck" tabindex="-1"
                autocomplete="off">

              <p class="field">
                <label for="af-url">{fill(f["url_label"], lang)}</label>
                <input id="af-url" name="url" type="text" inputmode="url"
                  autocomplete="url" autocapitalize="none" spellcheck="false"
                  required placeholder="{fill(f["url_placeholder"], lang)}"
                  pattern="(https?:\\/\\/)?[a-zA-Z0-9][a-zA-Z0-9.\\-]*\\.[a-zA-Z]{{2,}}(\\/\\S*)?"
                  title="{fill(f["url_title"], lang)}"
                  aria-describedby="af-url-err">
                <span class="field-err" id="af-url-err">{txt(18, f["url_err"], lang)}</span>
              </p>

              <p class="field field-check">
                <input id="af-nosite" name="no_site" type="checkbox" value="yes"
                    aria-describedby="af-nosite-hint">
                <label for="af-nosite">{fill(f["no_site_label"], lang)}</label>
                <span class="field-hint" id="af-nosite-hint">{txt(20, f["no_site_hint"], lang)}</span>
              </p>{name_block}{pair_block}

              <div class="af-pair">
                <p class="field">
                  <label for="af-owner">{fill(f["owner_label"], lang)}</label>
                  <input id="af-owner" name="owner" type="text"
                    autocomplete="name" required aria-describedby="af-owner-err">
                  <span class="field-err" id="af-owner-err">{txt(20, f["owner_err"], lang)}</span>
                </p>
                <p class="field">
                  <label for="af-email">{fill(f["email_label"], lang)}</label>
                  <input id="af-email" name="email" type="text" pattern="{CONTACT_PATTERN}"
                    autocomplete="email" autocapitalize="none" spellcheck="false"
                    required aria-describedby="af-email-err">
                  <span class="field-err" id="af-email-err">{txt(20, f["email_err"], lang)}</span>
                </p>
              </div>

              <p class="af-go">
                <button class="btn" type="submit" id="af-send"><span
                  id="af-send-text">{fill(f["send"], lang)}</span>{shell.ARROW}</button>
              </p>
              <p class="af-say" id="af-say" role="status" aria-live="polite"></p>
              <p class="af-alt">{txt(16, f["alt"], lang)}</p>
              <p class="af-qr"><img src="{shell.stamped("/assets/qr/wa-audit-" + lang + ".png")}" alt="{shell.ch(lang).QR_ALT}" width="336" height="336" loading="lazy" decoding="async"><span>{shell.ch(lang).QR_NOTE}</span></p>
              <p class="af-fine">{txt(16, f["fine"], lang)}</p>
            </form>
          </section>'''


# ---------------------------------------------------------------- schema ----

def graph(*nodes):
    # None is dropped rather than serialised. faq_node() returns it for a page
    # with no FAQ, so a caller lists the node unconditionally and a page that
    # has no questions emits no node at all -- instead of a null in the @graph,
    # which is not a schema.org anything and which every validator flags.
    return json.dumps({"@context": "https://schema.org",
                       "@graph": [n for n in nodes if n is not None]},
                      indent=2, ensure_ascii=False)


def crumb_node(url, name, lang):
    # The root crumb comes from chrome.py, which is where the visible one comes
    # from too, so a language cannot say Ballina in the trail and Home in the
    # markup a machine reads.
    home = S + shell.localise("/", lang)
    return {"@type": "BreadcrumbList", "@id": url + "#crumbs",
            "itemListElement": [
                {"@type": "ListItem", "position": 1,
                 "name": shell.ch(lang).CRUMB_HOME, "item": home},
                {"@type": "ListItem", "position": 2, "name": name, "item": url}]}


def faq_node(url, rec, lang):
    """The FAQPage, DERIVED from the visible answers rather than retyped.

    /systems/ had this inline and /start/ then grew an FAQ of its own, which is
    the moment a second copy of the same six lines usually appears. It was one
    copy for a reason worth keeping: the node used to be typed underneath the
    prose and the two had drifted in three places -- "two people" against
    "2 people", a missing "above", and "Most are not" against "Most aren't".
    Two of those broke rules 11 and 12 in the copy a machine reads while the
    copy a person reads obeyed them.

    Returns None when the page has no FAQ, so a caller can pass it to graph()
    unconditionally and pages without one emit no empty node.

    inLanguage sits here rather than on whatever node sits above it, for the
    reason gen_pages.py gives at the same spot: a Service is an Intangible and
    inLanguage belongs to CreativeWork.
    """
    if not rec.get("faq"):
        return None
    return {"@type": "FAQPage", "@id": url + "#faq", "inLanguage": lang,
            "mainEntity": [
                {"@type": "Question", "name": flat(q, lang),
                 "acceptedAnswer": {"@type": "Answer", "text": flat(a, lang)}}
                for q, a in rec["faq"]]}


def systems_ld(rec, lang):
    url = S + shell.localise(rec["url"], lang)
    sc = rec["schema"]
    return graph(
        {"@type": "Service", "@id": url + "#service",
         "name": sc["name"],
         "serviceType": sc["type"],
         "description": sc["description"],
         "url": url, "provider": {"@id": S + shell.localise("/", lang) + "#org"},
         "areaServed": ["AL", "IT", "Worldwide"]},
        faq_node(url, rec, lang),
        crumb_node(url, rec["nav"], lang))


def studio_ld(rec, lang):
    url = S + shell.localise(rec["url"], lang)
    org = S + shell.localise("/", lang) + "#org"
    # No Person node (rule 27, owner 2026-10-07): the page is about the studio,
    # and so is every BlogPosting's author.
    return graph(
        {"@type": "AboutPage", "@id": url + "#page", "url": url,
         "name": rec["nav"], "about": {"@id": org},
         "inLanguage": lang,
         "mainEntity": {"@id": org}},
        # This page renders its questions through the same faq_section() as the
        # other two, so leaving faq_node() out here meant the copy a person
        # reads had 5 answers and the copy a machine reads had none. Asked who
        # runs this studio, an assistant lands on exactly this page.
        # Returns None when a record has no faq, so this stays safe if the key
        # is ever removed again.
        faq_node(url, rec, lang),
        crumb_node(url, rec["nav"], lang))


def start_ld(rec, lang):
    url = S + shell.localise(rec["url"], lang)
    return graph(
        {"@type": "ContactPage", "@id": url + "#page", "url": url,
         "name": rec["nav"], "inLanguage": lang,
         "about": {"@id": S + shell.localise("/", lang) + "#org"}},
        # The 4 questions somebody hesitates over before writing. This is the
        # node an AI search engine lifts when asked what it is like to hire a
        # studio like this one, which is the service /geo/ sells and which this
        # site had never once pointed at itself.
        faq_node(url, rec, lang),
        crumb_node(url, rec["nav"], lang))


def prices_ld(rec, lang):
    # A plain WebPage and its crumbs. The prices are on the page in words, which
    # is where an answer reads them; an Offer for a service is not one of the
    # Search Gallery's features, and FAQ rich results are gone.
    url = S + shell.localise(rec["url"], lang)
    return graph(
        {"@type": "WebPage", "@id": url + "#page", "url": url,
         "name": rec["nav"], "inLanguage": lang,
         "about": {"@id": S + shell.localise("/", lang) + "#org"}},
        crumb_node(url, rec["nav"], lang))


# A service, a person and a way of getting in touch are three different things
# to a search engine, so each page gets its own graph. Which one is a decision
# about schema, not about words, so it is made here and not named in docs.py.
#
# /audit/ shares systems_ld rather than growing a 4th builder, because the free
# audit IS a Service this studio offers and the node systems_ld emits is exactly
# that: a name, a serviceType, a description, the provider and the area served,
# with the page's own FAQ hung off it. A 4th function would be the same 6 keys
# under a different name. What it must NOT be is a second Service node with the
# same @id, and it is not: the @id is derived from the page's own URL.
def sap_ld(rec, lang):
    # A Service and its crumbs. Unlike systems_ld, no FAQPage node: FAQ rich results are
    # gone (2026-05-07) and new pages emit none; the questions stay on the page as text.
    url = S + shell.localise(rec["url"], lang)
    sc = rec["schema"]
    return graph(
        {"@type": "Service", "@id": url + "#service", "name": sc["name"],
         "serviceType": sc["type"], "description": sc["description"], "url": url,
         "provider": {"@id": S + shell.localise("/", lang) + "#org"},
         "areaServed": ["AL", "IT", "Worldwide"]},
        {"@type": "WebPage", "@id": url + "#page", "url": url, "name": rec["title"],
         "inLanguage": lang, "about": {"@id": url + "#service"}},
        crumb_node(url, rec["nav"], lang))


def legal_ld(rec, lang):
    """/privacy/ and /terms/ (2026-12-04): a plain WebPage about the studio and its crumb.
    No FAQ and no offer: the pages state terms, they do not sell."""
    url = S + shell.localise(rec["url"], lang)
    org = S + shell.localise("/", lang) + "#org"
    return graph(
        {"@type": "WebPage", "@id": url + "#page", "url": url,
         "name": rec["title"], "about": {"@id": org}, "inLanguage": lang},
        crumb_node(url, rec["nav"], lang))


LD = {"/systems/": systems_ld, "/audit/": systems_ld, "/sap/": sap_ld,
      "/studio/": studio_ld, "/prices/": prices_ld, "/start/": start_ld,
      "/privacy/": legal_ld, "/terms/": legal_ld}


# ------------------------------------------------------------------ emit ----

def render(rec, en_rec, lang):
    # A contents list needs a column to sit in, so the aside is the structural
    # half of the condition and the heading count inside Contents is the other.
    # /studio/ has 6 h2 and no aside, and gets nothing.
    wants_toc = rec.get("aside") and rec["url"] not in NO_CONTENTS
    toc = Contents(lang) if wants_toc else None

    p = {"url": rec["url"],
         "title": rec["title"] + " " + shell.DOT + " " + shell.BRAND,
         "description": rec["description"],
         "og_desc": rec.get("og_desc", rec["description"]),
         "jsonld": LD[rec["url"]](rec, lang)}
    if rec.get("board"):
        p["css"] = "/css/prices.css"
    if rec["url"] in CSS_FOR:
        p["css"] = CSS_FOR[rec["url"]]

    # .studio-prose is the wider column, and the page that gets it is the page
    # with nothing beside it. Deriving the class from the absence of an aside
    # keeps every class name out of docs.py, which is the point of the split.
    prose_class = "prose" if rec.get("aside") else "studio-prose"

    # The hero's right half (SIDE_FOR). The block a page takes into the hero leaves its body.
    side = None
    body_blocks, en_body_blocks = list(rec["blocks"]), list(en_rec["blocks"])
    kind = SIDE_FOR.get(rec["url"])
    if kind == "builder":
        k = next(i for i, b in enumerate(rec["blocks"]) if b[0] == "builder")
        side = NL.join(['        <div class="ph-side side-build">',
                        f'          <p class="side-h">{fill(rec["blocks"][k - 1][1], lang)}</p>',
                        block(10, rec["blocks"][k], lang),
                        '        </div>'])
        del body_blocks[k - 1:k + 1]
        del en_body_blocks[k - 1:k + 1]
    elif kind == "fig":
        k = next(i for i, b in enumerate(rec["blocks"]) if b[0] == "fig")
        side = NL.join(['        <div class="ph-side side-fig">',
                        block(10, rec["blocks"][k], lang).replace(' loading="lazy"', ""),
                        '        </div>'])
        del body_blocks[k]
        del en_body_blocks[k]
    elif kind == "form":
        side = NL.join(['        <div class="ph-side side-form">', audit_section(rec, lang), '        </div>'])
    elif kind == "facts":
        rows = []
        for label, value in rec["facts"]:
            value = (fill(value, lang).replace("{clients}", str(len(i18n.load("clients", "CLIENTS", lang))))
                     .replace("{site_from}", money(PRICES["site"][0], lang)))
            rows.append(f'            <div><dt>{fill(label, lang)}</dt><dd>{value}</dd></div>')
        side = NL.join(['        <div class="ph-side side-facts on-ink">',
                        f'          <p class="side-h">{fill(rec["facts_h"], lang)}</p>',
                        '          <dl class="facts">', NL.join(rows), '          </dl>',
                        f'          <p class="side-more"><a href="{shell.localise("/work/", lang)}">'
                        f'{fill(rec["facts_more"], lang)} {shell.ARROW}</a></p>',
                        '        </div>'])
    elif kind == "code":
        def line(c):
            cls, text = c[0], c[1]
            rest = html.escape(c[2]) if len(c) > 2 else ""
            return (f'<span class="{cls}">{html.escape(text)}</span>{rest}' if cls else html.escape(text))
        code = NL.join(line(c) for c in SAP_CODE)
        side = NL.join(['        <figure class="ph-side side-code on-ink">',
                        f'          <p class="side-h">{fill(rec["code_h"], lang)}</p>',
                        f'          <pre tabindex="0"><code>{code}</code></pre>',
                        f'          <figcaption>{fill(rec["code_cap"], lang)}</figcaption>',
                        '        </figure>'])
    parts = ["",
             '      <header class="page-head%s">' % (" has-side" if side else "")]
    if side:
        parts.append('        <div class="ph-main">')
    parts += [shell.crumbs(lang, rec["nav"]),
             f'        <h1 class="page-title">{fill(rec["h1"], lang)}</h1>',
             f'        <p class="standfirst">{txt(10, rec["standfirst"], lang)}</p>']
    # /sap/ (2026-12-03): the one action in the head panel, then the words an SAP
    # manager scans for. The button opens WhatsApp with the meeting request written.
    if rec.get("hero_cta"):
        label = rec["hero_cta"]
        href = shell.wa_meeting_href(lang)
        parts.append(f'        <p class="hero-act"><a class="go-wa" href="{href}" target="_blank" '
                     f'rel="noopener noreferrer">{fill(label, lang)} {shell.ARROW}</a></p>')
    if rec.get("tags"):
        parts.append(f'        <ul class="tags" aria-label="{fill(rec["tags_label"], lang)}">')
        parts += [f'          <li>{fill(t, lang)}</li>' for t in rec["tags"]]
        parts.append('        </ul>')
    if side:
        parts += ['        </div>', side]
    parts += ["      </header>", ""]
    if rec.get("board"):
        parts += [board(rec, lang), ""]
    parts += ['      <div class="grid svc-body">',
             f'        <div class="{prose_class}">']

    chunks = []
    form_last = rec["url"] in FORM_LAST
    if rec.get("form") and not form_last and kind != "form":
        chunks.append(audit_section(rec, lang))
    chunks += blocks(10, body_blocks, en_body_blocks, lang, toc)
    if rec.get("faq"):
        chunks += ["", faq_section(10, rec, en_rec, lang, toc)]
    # After the questions, which on /audit/ are headed "Before you send it" and
    # read as the last thing between a reader and the field. Before the updated
    # line, which is metadata and stays the final row in the column.
    if rec.get("form") and form_last:
        chunks += ["", audit_section(rec, lang)]
    if chunks and chunks[0] == "":
        chunks.pop(0)

    # Under everything else in the column, including /start/'s form. The copy on
    # all 3 of these pages is docs.py's, so that is the file whose commit date
    # this is, and "" when git has never seen it.
    upd = shell.updated("docs", lang)
    if upd:
        chunks.append(upd)

    # After the first section, which is where these pages turn into an
    # unbroken column. Before the SECOND h2, so it lands inside the argument
    # rather than on top of it.
    fig = FIG_FOR.get(rec["url"])
    if fig:
        h2s = [n for n, c in enumerate(chunks) if c.lstrip().startswith("<h2")]
        assert h2s, "no h2 on " + rec["url"] + ", so there is nowhere to put the figure"
        at = h2s[1] if len(h2s) > 1 else len(chunks)
        chunks[at:at] = ["",
                         '          <figure class="fig fig-body">',
                         '            <svg viewBox="0 0 160 160" aria-hidden="true">',
                         "              " + FIGS[fig],
                         "            </svg>",
                         "          </figure>"]

    # Recomputed, because the block above has just shifted every index after
    # the second h2 by the six chunks it inserted.
    photo = PHOTO_FOR.get(rec["url"])
    if photo:
        h2s = [n for n, c in enumerate(chunks) if c.lstrip().startswith("<h2")]
        at = h2s[2] if len(h2s) > 2 else len(chunks)
        chunks[at:at] = ["", shell.photo_figure(photo, lang)]

    parts += chunks
    parts.append("        </div>")
    if rec.get("aside"):
        parts += ["", aside(8, rec["aside"], lang, toc)]
    parts += ["      </div>", ""]
    body = shell.mark_answer(NL.join(parts))

    return (shell.head(p, lang) + shell.header(lang, rec["url"]) +
            shell.main_block(body) +
            shell.footer(lang, rec["url"], fill(rec["cta"], lang),
                         fill(rec["cta_note"], lang)))


if __name__ == "__main__":
    changed = total = 0
    for lg in i18n.LANGS:
        # The English record travels beside the localised one so the ids come
        # off headings a translator never touched, paired by index because
        # that is the pairing i18n.same_shape() guarantees.
        en_pages = i18n.load("docs", "PAGES", "en")
        for rec, en_rec in zip(i18n.load("docs", "PAGES", lg), en_pages):
            if write(out(rec["url"].strip("/") + "/index.html", lg),
                     render(rec, en_rec, lg)):
                changed += 1
            total += 1
    print(f"{changed} page(s) changed of {total}")
