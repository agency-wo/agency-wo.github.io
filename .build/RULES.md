# MINARANK rules

Rules given in conversation get applied from memory and drift. Two of them
already did, and the founder had to say them twice. So they live here, and
everything checkable is checked by `verify.py`, which fails the build.

## Brand

1. **Palette.** Ink `#13161C`, press white `#F0F1F3`, red `#D8232A`, slate
   `#5A6070` for captions and metadata only, rule `#D9DCE1` for hairlines.
   The red is the red in the Albanian flag. Every colour has a source we can
   name in one sentence.
2. **Red marks where ranking happens**, and it is never body text: 4.2:1 on
   paper, which is fine for large type, the wordmark's last letter and marks.
3. **Mostly light.** One ink band per page, at the bottom, carrying the CTA
   and the footer.
4. **Ascension equals ranking.** The climbing wordmark is the identity.
5. **No em-dashes anywhere.** U+2014 is gated. Use a colon, a full stop or a
   middot.

## Type

6. **Two faces.** Apfel Grotezk (Collletttivo) above 2rem only. Archivo
   (Omnibus-Type) everywhere else, 700 for anything at or below `--fs-h3`.
   Both must carry Albanian `ë ç` and the Italian accents; re-verify after
   any subsetting.
7. **Body copy is ink, 18px, measure 62ch.** Grey body text reads as a
   wireframe. Slate is for captions and metadata.
8. **No heading wraps past two lines** at 1360px. `.page-title` caps at
   3.75rem with `max-width: 24ch`.

## Writing

9. **Plain enough for a shop owner in Durres.** Technical words are fine when
   the same sentence explains them. `verify.py` holds a jargon list.
10. **One epigram per page**, and it belongs in the payoff line. Read each
    paragraph's last sentence alone: if it names no number, client, date,
    price or place, cut it. The gate prints every candidate on every build.
11. **Digits, not words.** "398 items became 20 cards".
12. **Contractions on** in body copy.
13. **Never explain an absence.** If it cannot be shown, one line, no
    paragraph. The gate bans the apology phrases.
14. **No sentence appears on two pages.** (One exception since 2026-11-19: a
    client's own Google review, quoted on its case page as on the homepage,
    inside `<!-- REVIEW -->` markers. It is their sentence, not ours.) The gate compares every sentence
    over eight words, ignoring the shared chrome.
15. **Pages may not share a skeleton.** Each service page fills its middle
    slot differently: SEO has cost and timeline, GEO has the refusal list,
    web design has a claim you can check on the page, Meta ads has pricing.
16. **"We", not "I".** The founder writes "we".

## Structure

17. **Three labels a page, maximum.** Respected studio sites measure at zero
    to three uppercase rules in an entire stylesheet. No `FIG.`, no `PLATE`,
    no `CASE`, no `EXH.`, no `Service 01`. No sequential numbering unless
    something genuinely refers back to it. The gate bans the old classes so
    the costume cannot reassemble.
18. **Homepage stays compact:** 1100 words and 8 sections, both gated. The
    order is one sentence saying what we do, the proof, the services, the
    work, who we are, the questions, one CTA. It was 900 and 7 until
    2026-08-22: the page was the only top-level one with no questions on it,
    which on a site selling GEO is the wrong page to leave silent. The budget
    moved rather than the argument being cut to fit.
19. **Client work gets its own page** at `/work/<slug>/`. Each client's
    "what changed" heading is a required field, so nothing sits empty for the
    three without published numbers.
20. **One ask per page.** The header link and the ink band appear on all 18
    pages: they are chrome, and chrome is not a page's ask. Below the chrome a
    page gets exactly one thing that takes something from a visitor, and it is
    a form. The homepage's is the audit form in the hero, `/start/`'s is the
    6-field version, and `/audit/`'s is a 4-field one placed under the argument
    rather than above it. Three forms is not three asks: the test is per page,
    which is what check 32 counts. Each asks for no more than the page above it
    has earned, which is why `/audit/` takes an address, a name and an email
    and stops, on a page whose own aside says the address is the whole ask.
    Anything else styled as a button has to be a link to one
    of our own pages, which is why the homepage's other button says "See the
    work" and not "Send". The old wording said one CTA in the ink band, was
    false the day it was written, and nothing checked it. Check 32 does now.
    Since 2026-11-19 (the owner, on the conversion research) the band's one
    button fits the page on `/systems/` and `/meta-ads/`, whose reader did not
    come for a website audit: their own wording, pointing at `/start/`
    (`chrome.BAND_CTA_FOR`). Still one button in the same place, so still one
    ask. The band's email link names the page it was sent from. Check 27 allows
    exactly those two differences and nothing else.

## Claims

21. **Only what is evidenced.** Every number must be demonstrable. The
    Search Console figures are published with the client's permission.
    A post may therefore have **no client at all**: `work: None` is legal and
    means there is no case study behind it. The industry posts cover trades we
    have not built for yet, and the alternative was borrowing a client from a
    different trade, which is a job we did not do dressed as one we did. Such a
    post loses its `about` node and its sidebar client link, which is the
    machine-readable version of the same honesty. A `work` that is set and
    unknown is still a typo and still fails the build.
22. **Keep the weak numbers visible and explain them.** Position 8.8 and a
    1.1% click rate stay in the picture, and so does the fact that the position
    fell to 9.7 in the last 4 weeks while the click rate rose to 1.4%. The
    second reading is the more useful one: explaining why a number went the
    wrong way persuades better than conceding it did.
23. **Any performance claim carries a date and a self-check:** "Taken August
    2026. Rankings move, so it will look different when you check."
24. **The stated page weight must be the measured page weight.** The gate
    compares any "under N KB" claim against the real total.
25. **Published prices are the owner's, in euros, and live on `/prices/`** (owner,
    2026-12-03; VAT is never mentioned, he is not registered for it). The board there
    adds up `gen_docs.PRICES`; the words come from docs. For 2027: websites from 400 (basic), 800 (more
    pages or languages) and 1,600 (custom features), SEO 700 one time, Meta ads from
    400 a month, a logo 120, a catalogue 40 a page. Always "from", highest first,
    never an upper limit, the same in every language. The home FAQ, the service
    pages, `/start/` and the cost posts may repeat them and must agree with it. No
    figure for AI search or custom software (`/systems/`), and never what a named client paid.
    Added the same day, the owner approving the plan: automations from 400 each, an AI assistant
    from 900, a simple CRM from 1,200, translation with the layout kept 8 a page (prose on
    `/prices/`, not on the board).
    Also 2026-12-03: the Google Business Profile on its own from 80, one time (a board extra;
    SEO at 700 already includes it); a deposit set per project, written beside the price (no
    figure). 2026-12-04, the owner: monthly SEO 300 a month (stop any month), or 3,000 for a
    year's contract (two months off); faults fixed, the profile kept current, pages improved, a
    note each month; new pages quoted apart. A board extra beside SEO 700 and independent of it: monthly SEO needs no first job, and the
    yearly contract runs its full year (owner, same day).
    Each /work/ case says what a site like it starts at today (gen_cases.CASE_TIER), never what
    the client paid. Changes after delivery 25 an hour, only when the client asks, never a
    subscription (the owner: "25 per hour whenever requested ... not constant like a subscripiton");
    SAP ABAP development 20 an hour, 160 for an 8-hour day (/sap/, under custom software, not a
    sixth service in rule 28; the developer is never named, his Italian clients may be mentioned, the owner later that day).
26. **Say what we do:** on-page and off-page SEO, and Google Business
    Profile. All three are gated as present on `/seo/`.

## Facts

27. **No person is named and the team size is never stated** (owner, 2026-10-07):
    no name in a byline, no Person node, no "one person", "a team" or "on my own"
    about us, in any language or file. Gate check 55 fails on the name anywhere in
    the repo. WhatsApp: **393522072054**, gated (the owner's Italian mobile since 2026-12-03;
    it was 355675716090, which he cannot answer by call from Italy).
    The number is now DISPLAYED as well as dialled, as `+39 352 207 2054` in the
    footer and the band on every page. `shell.phone_display()` derives that
    spacing from the same constant, so there is still exactly one number in this
    repo and a directory checking NAP consistency finds one answer.
28. Five services: SEO and local search, AI search, websites, Meta ads,
    custom software.
    Logos and product catalogues are made alongside a website (owner, 2026-10-31):
    named on the homepage under the five, in the case pages and in their two posts,
    never as a sixth door. They get a service page only once a published catalogue
    exists to link (rule 37). The logos we may claim are Vila Flamuri's, Iglisi
    Watch's and Census Properties' (owner, 2026-10-31); a mark we only redrew in
    vector is not ours to claim.
29. English at the root, Italian at `/it/` and Albanian at `/sq/`, all three live.

## Engineering

30. Static HTML, CSS and vanilla JS. No build step at serve time, no
    framework, **zero external requests on page load**. Loading the page
    reaches nobody but us. A form POST is a different thing: it happens
    only because a visitor pressed a button, and the host it goes to is
    named in the CSP and checked by gate 24. Nothing may be fetched, and
    no script, font, style or image may be loaded, from anybody else.
31. Lighthouse 100s, CLS 0, WCAG AA.
32. Every animation's final state is the CSS default, so no-JS, crawlers and
    reduced-motion get the finished page.
33. Every `<img>` carries `width`, `height` and real `alt`. Gated.
34. Build order: `gen_css`, `gen_pages`, `gen_docs`, `gen_cases`, `gen_home`, `gen_blog`,
    `gen_glossary`, `gen_term_pages`, `gen_404`, `gen_feed`, `gen_launch`,
    `gen_sitemap` last, then `verify`.
    `gen_css` leads because `shell.stamped()` appends a hash of the served
    stylesheet's own bytes. Build a page before the css it names and every
    page ships the previous hash, so the cache keeps serving the old sheet to
    everybody who already had it. The css source lives in `.build/css/` with
    its comments; the root gets the stripped copy, which is 46 KB smaller and
    is the whole reason anything can be added to this site again.
    `gen_term_pages` follows `gen_glossary` because the hub links at the 7 term
    pages and both read `term_pages.py`: build them apart and the hub can offer
    a link to a page that is not there yet.
    `gen_headers` was removed rather than left in: it existed only to pin a
    sha256 per JSON-LD block, and those blocks are data, not script, so the
    120 hashes were guarding nothing. `_headers` is now hand-held text and
    check 4 asserts the thing the hashes guarded by accident.
    `gen_blog` and `gen_launch` were missing from this line for a while, which
    would have stranded the 4 blog pages the first time SHARED:HEADER changed.
    `gen_404` then went missing the same way and was stranded for real: the day
    shell.EMAIL changed, 63 pages took the new address and 404.html kept the
    old one. Checks 7, 27 and 50 all fired on it, which is the only reason this
    line is now right. A generator absent from this list is a page that stops
    being built without anybody deciding to stop building it.
    Run it with `python .build/build.py`, which is this list as code and takes
    `--no-ping` to skip IndexNow's 3 minutes on a build that is not being
    deployed. That exists because the list being right stopped being enough: on
    27 August a rebuild typed by hand ran 10 of the 11 and left out
    `gen_launch`, so llms.txt and llms-full.txt described the previous build for
    5 days while every page carried a new Search Console reading. Nothing
    failed, because every check in the gate reads pages. That was the third
    generator to go missing from a build, and all three were caught by something
    noticing the damage rather than by anything noticing the omission. Check 52
    now holds this line, build.py's ORDER and the `gen_*.py` on disk to each
    other, and check 51 fails when an llms file states a figure no page states.

## Writing, again

35. **Lead with what the reader ends up with.** Then one sentence of
    mechanism, never three. The sibling of rule 13: never explain an absence,
    and never explain a mechanism at length. Outcomes are stated as
    deliverables and states of the world, never as ranking promises, so this
    never overrides rules 21 to 23. The gate measures the symptom: a
    paragraph over 55 words warns, over 85 fails. The median here is 19.
36. **No verbless heading.** "One shop, three months, from zero." is the
    shape a machine writes, and the founder spotted it in a screenshot. An
    `h1` or `h2` with 2 commas and no verb fails; 1 comma and no verb warns.
37. **Every service page names a client and links to their page.** A service
    page that cannot point at a business it did this for is a brochure.
38. **Client marks are one ink colour, from the client's own material.** Two
    of the four have no logo file at all, so their wordmark is outlined from
    the webfont their own site serves, at their own weight and tracking.
    Reproduction, not invention. `assets/logo/build_client_marks.py`.
39. **One promise, in one place.** The turnaround the audit form promises is a
    single constant in `shell.py`. It was stated in 3 places once and 2 of them
    said something else. Gated.
40. **The form must work with JavaScript off.** The native POST is the real
    submit path; the script is an enhancement over it. So `novalidate` is set
    from `js/main.js` and never from the markup, the redirect carries the
    `#sent` fragment that reveals the confirmation with no script at all, and
    the confirmation sits BEFORE the form in the source so a plain sibling
    combinator can hide it. Every form in this workspace that hands off to
    WhatsApp is dead without JS. This one is not.
41. **The client owns the work, from day one.** The domain, the code, the
    hosting and every account are registered in the client's name, not the
    studio's. Stated twice per language -- the homepage's `.open` block and the
    `/start/` FAQ -- and check 52 fails the build if either drops it.

    This is the only claim on the site that asserts something about the world
    rather than about the site, so it is the only one a rebuild cannot verify.
    **Before it ships for a new client, the registrations have to actually be
    in their name.** If a setup does not match, moving the registration is the
    repair. Softening the sentence is not.
42. **Never a superlative the studio cannot measure.** "Fastest growing",
    "best in Albania", "#1", and the Italian and Albanian versions of each.
    The reason is commercial and not delicate: this site publishes an 8.8
    average position and a 1.1% click rate on purpose, and one unverifiable
    boast standing next to them tells a reader that the checkable numbers were
    a pose too. Being new is answered with counted, dated facts instead -- how
    many businesses, from when, with the export attached -- which is the same
    claim a superlative gestures at, except a reader can finish checking it.

43. **A date on a page is the date the page changed, not the date git last
    recorded it.** The build runs BEFORE the commit that will record it, so
    reading `git log` alone makes every page rewritten this morning claim the
    previous commit's date, and go on claiming it until the next build after
    the next commit. `shell.dirty_paths()` is the single answer to "has this
    changed", used by `shell.git_date` for the visible "Updated" line and by
    `gen_sitemap.git_date` for `lastmod`. Do not simplify either back to a
    plain `git log`: it reads as tidier and it reintroduces a page that told
    its reader 14 August on the 20th, and a sitemap that asked Google not to
    recrawl ten posts that had just been rewritten.

44. **Never tell the reader they have just been given an insight.** The studio
    writes flat declaratives; the tell of generated copy is the little tag that
    performs the discovery instead of leaving it on the page. Banned, in
    English, because these are English constructions and their Italian and
    Albanian equivalents read as ordinary language:

    - "worth noting", "worth spotting", "worth knowing", "worth saying",
      "worth having"
    - "and that is the moment worth spotting", and every "that is the X worth
      Ying" of that shape
    - "X is not the problem. Y is." and "it is not X, it is Y", the corrective
      reversal used for rhythm rather than because anybody was confused
    - "the tell is", "that is the point", "that is the difference", "which is
      the whole reason"

    The objection to all of them is the same. Each one stops the argument to
    announce that an argument was made, which is what a writer does when the
    sentence underneath is not carrying its own weight. Cut the tag and the
    sentence either stands on its own or was never true. "The second copy is the
    problem" says everything "and that is the moment worth spotting" was added
    to claim.

    This is not a style preference, it is the same rule as 42 wearing different
    clothes: a reader who catches one performed insight rereads the counted
    facts wondering whether those were performed too. Gate check 54 fails the
    build on every phrase above.

**Never loosen a check to make it pass.** A gate that can be talked into
passing is decoration.
