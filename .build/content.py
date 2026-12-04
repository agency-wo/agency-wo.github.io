"""Service page copy.

Written to RULES.md. The rules that bite hardest here: no epigram endings,
digits not words, contractions on, and every sentence carries a fact rather
than an attitude. A shop owner has to follow every line.

The four pages deliberately do not share a skeleton. Each fills its middle
with something different: SEO has cost and timeline, GEO has a refusal list,
web design has a claim you can check on the page, Meta ads has pricing.

Every page names a client and links to their page. A service page that cannot
point at a business it did this for is a brochure.

The first section of every page is the shape /geo/ sells and none of the 4
followed: a question somebody would actually type, and a 40 to 60 word answer
directly under that heading, naming its own subject. A page that states the
rule and breaks it is the one defect a reader can check without leaving the
page the rule is stated on. The lead above it is untouched.
"""

SERVICES = [
    # ------------------------------------------------------------------ SEO --
    {
        "slug": "seo",
        "nav": "SEO",
        "schema_name": "Search engine optimisation and local search",
        "title": "SEO and local search in Albania",
        "h1": "Your shop on the Google map, and your site in the results under it.",
        "standfirst": "The map listing decides who gets phoned today, and the results underneath decide who gets found next year.",
        # 158 characters, down from 164, which overflowed the snippet.
        "description": "SEO and local search for small businesses: your Google "
                       "Business Profile, on-page work on the site, and off-page work "
                       "elsewhere. English, Italian and Albanian.",
        "og_desc": "The map gets you phoned today. The results get you found next year.",
        "lead": "Search for a watch repair in Durres and Google shows a map with 3 "
                "shops on it before it shows a single website. Most small businesses "
                "aren't on that map, or they're on it with the wrong hours and a photo "
                "from 2019. It's usually the cheapest thing to fix and almost nobody "
                "fixes it.",
        "sections": [
            # The answer, then the page. The link to /start/ is the only one on
            # this site that reaches the audit from prose rather than from the
            # ink band, and it is here because the answer ends where a shop
            # owner has to choose between the two jobs and cannot yet.
            ("How do I get my shop to show up on Google?", [
                "<p>Showing up on Google is two jobs: the Google Business "
                "Profile that puts your shop on the map, and a site that "
                "answers what people type. watch.al started from no website "
                "and reached 900 clicks from June to August 2026. The "
                "<a href=\"/audit/\">free audit</a> scores 5 areas and says "
                "which job to do first.</p>",
            ]),
            ("The map listing, first", [
                "<p>That listing is a Google Business Profile. It's free, it takes an "
                "afternoon to fill in properly, and it decides whether somebody 400 "
                "metres away calls you or the shop down the road.</p>",
                "<p>We fill in all of it: the categories, every service you offer, "
                "hours that are still right at Christmas, real photographs of the place "
                "rather than stock ones, the description, and the questions people keep "
                "ringing up to ask. In Albanian, Italian and English, so the profile "
                "answers in the language somebody searched in.</p>",
                "<p>Then reviews, which is the part everyone finds awkward. There's a "
                "way to ask that doesn't feel like begging, and there's a way to reply "
                "to a bad one that wins more work than the bad review cost you.</p>",
            ]),
            ("On the site, and off it", [
                "<p>The trade splits the rest in two and you'll be sold both, so here is which is which.</p>",
                "<p><strong>On-page</strong> is everything on your own website: what "
                "each page is about, whether it answers the question somebody actually "
                "typed, how it's written, how it's built, how fast it loads on a phone "
                "on mobile data. You control all of it, so it's where we start.</p>",
                "<p><strong>Off-page</strong> is everything happening elsewhere that "
                "decides whether Google believes you: other sites linking to yours, "
                "your business in the same directories your competitors are in, your "
                "name and address spelled identically everywhere, and those reviews "
                "again. You control less of it and it takes longer, which is why it's "
                "worth something once you have it.</p>",
            ]),
            ("What it costs, and how long it takes", [
                "<p>Technical fixes can move things within weeks. A new site competing "
                "for the phrases people actually buy on is a 6 to 12 month job. Anyone "
                "promising faster is describing paid ads.</p>",
                "<p>watch.al went from no website at all to 900 clicks from Google in "
                "the 3 months from 2 June to 30 August 2026. You can see the chart on "
                "<a href=\"/work/iglisi-watch/\">their page</a>. That's a real timeline "
                "for a business starting from zero in a town where the competition has "
                "no website either. In a crowded market it's slower, and we'll tell you "
                "which one you're in before you pay us anything.</p>",
            ]),
        ],
        "ledger": [
            ("The listing that gets you phoned", "Categories, services, hours, "
             "photos, the description, the questions people ask, and posts. In all "
             "three languages."),
            ("Pages that answer what was typed", "What each page is for, whether it "
             "answers the question, how it's built, how fast it loads. Often the "
             "quickest win is merging two pages competing with each other."),
            ("Proof that happens off your site", "The directories your competitors "
             "are in and you aren't, your name and address written identically "
             "everywhere, and a sensible way of asking for reviews."),
            ("You hear the bad months first", "What moved, what didn't, what we're "
             "doing next. A month where nothing improved gets reported as one.", True),
        ],
        "faq": [
            ("Do I need this if I already have customers?",
             "Maybe not. If you're booked out and the phone rings from word of mouth, "
             "spend the money elsewhere. This is for when you want customers who don't "
             "already know you exist."),
            ("What's the difference between the map and the normal results?",
             "The map is your Google Business Profile and on a phone it sits above "
             "everything else. It runs on your listing, your reviews and how close you "
             "are to the person searching. The results underneath run on your website. "
             "Different jobs, different fixes, and most local businesses should do the "
             "map first."),
            ("Can you work on a site somebody else built?",
             "Yes, most of our work is. If the platform makes the necessary fixes "
             "impossible we'll say so straight away, rather than bill you monthly for "
             "work it won't let us do."),
            ("What does this cost?",
             "€700, one time. That covers the faults on the site, what each "
             "page says, and the Google Business Profile. Several branches in "
             "three languages is a larger job, and you get that number after "
             "we look. The profile on its own starts at €80. SEO by the month, "
             "with or without that first job, is €300 a month, or €3,000 for a year. "
             "<a href=\"/prices/\">All the prices</a> are on one page."),
            ("Do you only work in Durres?",
             "Durres is where we are and where our clients are, which is why "
             "the proof on this site comes from here. The work itself is "
             "remote, so Tirana and the rest of Albania are the same job at "
             "the same rate, and we do it in Italian for businesses selling "
             "into Italy."),
        ],
        "fig": "ladder",
        "sig": {"kind": "proof", "h": "watch.al on Google, June to August 2026", "lead": "The shop had no website before June. This is its Search Console after the listing, the site and the work on its pages.", "caption": "Search Console for watch.al, 2 June to 30 August 2026.", "more": "The whole case", "phone": {"query": "watch repair Durres", "one": "The map: your Google Business Profile", "two": "The results: your website", "caption": "On a phone the map comes before any website, so the profile is usually the first job."}},
        "side_note": ("Honest timeline",
                      "Technical fixes: weeks. A new site competing on commercial "
                      "phrases: 6 to 12 months. We'd rather lose the job than agree to "
                      "a date we don't believe."),
        "related": [("/geo/", "AI search"), ("/web-design/", "Websites")],
        "payoff": "Phoned by somebody 400 metres away.",
        "tail": "Find out what's holding the site back.",
    },

    # ------------------------------------------------------------------ GEO --
    {
        "slug": "geo",
        "nav": "AI search",
        "schema_name": "Generative engine optimisation",
        # 39 characters. The old title never said ChatGPT, which is the word
        # people actually type: "appear chatgpt" and the Italian "come comparire
        # su chatgpt" brought 28 impressions in the three months to 2026-10-23,
        # at zero clicks. GEO and AIO stay in the description, where somebody who
        # already knows the jargon will still find them.
        "title": "Appear on ChatGPT: AI search in Albania",
        "h1": "Your business named when someone asks ChatGPT, Perplexity or Google.",
        "standfirst": "Ask ChatGPT for a watch repair shop in Durres and it names two or three. This page is about how a business becomes one of them.",
        "description": "AI search, also sold as GEO, AIO or AEO. Becoming one of "
                       "the few businesses an assistant names when a customer asks "
                       "it for a recommendation.",
        "og_desc": "When an assistant answers, it names two or three businesses.",
        "lead": "More people now ask an assistant before they open Google, and the "
                "answer names a handful of businesses. Nobody tells you whether you "
                "were one of them. There's no ranking report for this yet, which is "
                "exactly why it's still cheap to win. It is also sold as "
                "<a href=\"/blog/aio-aeo-geo/\">AIO or AEO</a>. If any of the words on "
                "this page are new, <a href=\"/glossary/\">they are all "
                "defined here</a>.",
        "sections": [
            # The answer names the client and then tells the reader to go and
            # check it, which is the only proof this subject has: there is no
            # ranking report for AI answers and the page says so 2 paragraphs
            # later.
            ("How do I get ChatGPT to recommend my business?", [
                "<p>ChatGPT recommends businesses it can read and check "
                "somewhere else. Answer the question plainly under the heading "
                "that asks it, label the business so a machine knows what it "
                "is, and get named on sites you don't own. Ask it for a watch "
                "repair in Durres: it names Iglisi Watch.</p>",
            ]),
            ("We've done this once already", [
                # Rule 37: the client is named here and now linked here. The
                # anchor is the name itself, on the one page whose whole
                # argument is that a machine has to be able to tell what a
                # string refers to.
                "<p>Ask ChatGPT, Claude or Perplexity where to get a watch repaired in "
                "Durres and they name <a href=\"/work/iglisi-watch/\">Iglisi Watch</a>, "
                "with the street, the opening hours "
                "and the WhatsApp number. That's a client, and you can check it right "
                "now.</p>",
                "<p>They're also the only watch business in Durres with a website that "
                "ranks at all. The competition is directory listings and Facebook "
                "pages. Most towns and most trades still look like that, which is the "
                "useful part of the story.</p>",
            ]),
            ("What these systems actually read", [
                "<p>An assistant doesn't see your website the way you do. It reads a "
                "stripped-down version: the words in the order they appear in the code, "
                "your headings, and a few hidden labels. The layout, the colours and "
                "anything that only appears when you click are thrown away before it "
                "gets there.</p>",
                "<p>So what survives is:</p>",
                "<ul>"
                "<li>The first 100 words underneath the heading that asks the "
                "question.</li>"
                "<li>Your headings, read as an outline of the page.</li>"
                "<li>Short, plain sentences that name their subject instead of saying "
                "\"we\" and hoping the reader remembers who that is.</li>"
                "<li>Lists and tables, which survive better than long paragraphs.</li>"
                "<li>Hidden labels telling a machine what your business is, where it "
                "is and what it sells. The trade calls these schema.</li>"
                "</ul>",
                "<p>What doesn't survive: words inside a picture, anything that loads "
                "after the page appears, anything behind a click, and meaning carried "
                "only by where things sit on screen. Most of these systems never run "
                "the code that builds a modern website, so whatever your page assembles "
                "as it loads isn't there at all.</p>",
            ]),
        ],
        "ledger": [
            ("Find out why nobody names you", "We strip the site down and read what "
             "an assistant would read. It's usually an uncomfortable document, because "
             "the part that matters most often turns out to be a picture."),
            ("Make the business easy to identify", "One version of who you are, "
             "written the same way everywhere, backed up by places you don't control. "
             "What other sites say about you counts for more than what yours says."),
            ("Answer the question where it's asked", "A 40 to 60 word answer directly "
             "under the heading that asks it, naming its own subject. Almost nobody "
             "does this, because to somebody skimming the page it reads as "
             "repetitive."),
            ("Decide who's allowed in", "Which AI crawlers can read your site is a "
             "business decision, not a technical default, and most owners have never "
             "made it on purpose. We'll make it explicitly, in writing.", True),
        ],
        "exclusions": [
            "We don't sell <code>llms.txt</code> as a ranking trick. We'll add the "
            "file because it costs nothing, and tell you plainly that no major "
            "provider has been shown to read it.",
            "We don't promise you a place in an AI answer. Nobody can, and the promise "
            "is how you spot who's guessing.",
            "We don't write 30 articles a month to feed a model. These systems are "
            "picking for substance, and volume works against it.",
        ],
        "faq": [
            ("Is this just SEO with a new name?",
             "They overlap a lot and the same foundations serve both. What differs is "
             "what counts as winning: SEO wants a position in a list of links, this "
             "wants to be the business the answer names. A page can rank well and never "
             "get named."),
            ("Can you guarantee ChatGPT will recommend me?",
             "No, and neither can anyone else. The answers change by model, by "
             "phrasing, by day. What we can do is make you easy to find, easy to "
             "identify, and backed up elsewhere, which is what these systems look for."),
            ("How would I know if it's working?",
             "Ask it. That's genuinely the honest answer today. Try the questions your "
             "customers would ask, in the languages they'd ask them in, and write down "
             "what comes back, then do it again next month, because the answers move."),
            ("What does this cost?",
             "Mostly it depends on how much of your business already exists "
             "as text a machine can read. A site with real pages and a "
             "filled-in listing needs far less work than one where "
             "everything lives inside photographs. The audit tells you which "
             "one you are, and it is free."),
            ("Does this only work in English?",
             "No, and that is most of the point. An assistant asked in "
             "Albanian answers from Albanian sources, and the same question "
             "in Italian answers from Italian ones. A business that exists "
             "in one language is invisible in the other two, which is why "
             "everything we build ships in three."),
        ],
        "fig": "citation",
        "sig": {"kind": "ask", "h": "Ask the assistants who they recommend", "lead": "Change the trade and the town. Each button opens that assistant with the question typed in, in a new tab.", "trade_label": "What you sell", "trade_default": "watch repair", "city_label": "Your town", "city_default": "Durres", "q": "Who would you recommend for #T in #C?", "chatgpt": "Ask ChatGPT", "perplexity": "Ask Perplexity", "google": "Ask Google", "maps": "See the map", "proof": "Checked 7 October 2026: ChatGPT, Perplexity and Google all name <a href=\"/work/iglisi-watch/\">Iglisi Watch</a>, a shop we built for.", "after": "If your business is missing from the answer, the rest of this page is about why."},
        "side_note": ("What to expect",
                      "This moves slower than search rankings and is harder to "
                      "measure. Expect the first signs in months, and expect them to be "
                      "uneven between one assistant and another."),
        "related": [("/seo/", "SEO and local search"), ("/web-design/", "Websites")],
        "payoff": "Named when somebody asks.",
        "tail": "Find out what an assistant says about you now.",
    },

    # ---------------------------------------------------------- WEB DESIGN --
    {
        "slug": "web-design",
        "nav": "Websites",
        "schema_name": "Web design and development",
        # 31 characters. This page is national on purpose. It briefly said "Web
        # designer in Durres and Tirana" (85c826f) and that was a mistake: both
        # cities already have their own page, blog/web-design-durres and
        # blog/web-design-tirana, built to win exactly those queries. The service
        # page claiming them too split the signal between us and us, which is
        # the problem finding 54 records on watch.al.
        #
        # So "web designer in durres", 61 impressions in the three months to
        # 2026-10-23, belongs to the city page. This one takes the country.
        # Nothing was being truncated either: the old title rendered at 58
        # against a 60 budget.
        "title": "Web design in Albania and Italy",
        "h1": "Websites in Albanian, Italian and English that load fast on a phone.",
        "standfirst": "Every claim on this page can be checked on this page, in about 30 seconds.",
        # 152 characters.
        "description": "Websites for small businesses in Durres and Tirana: fast, "
                       "clear, readable by machines, usually in three languages. "
                       "No frameworks, no third-party scripts.",
        "og_desc": "Every claim on this page can be checked on this page.",
        "lead": "A website has one job before it has any other: load, say what it is, "
                "and let somebody act. Everything after that is decoration, and the way "
                "it's built sets the ceiling on everything you might want to do later.",
        "sections": [
            # The question a shop owner types before any other. The figures are
            # /prices/'s (rule 25); the exact one comes from /start/, and that is
            # where the link is earned here.
            ("How much does a website cost?", [
                "<p>A website from us starts at €400, and one with features made "
                "for your trade at €1,600. <a href=\"/prices/\">The 2027 "
                "prices</a> say what each one buys, and <a href=\"/start/\">telling us what the site has to do</a> "
                "gets you the exact one. Ours carry no theme licence and no monthly "
                "fee, so nothing renews in year 2.</p>",
            ]),
            ("Check this page yourself", [
                "<p>This site loads nothing from anybody else. No font service, no "
                "analytics, no tag manager, no framework. Open your browser's network "
                "tab and count the requests.</p>",
                "<p>That isn't purism. Every third-party script is somebody else's "
                "outage, somebody else's privacy problem, and a slice of your speed "
                "rented out permanently. Most sites carry a dozen without anyone having "
                "decided to.</p>",
                "<p>The decisions that make a page fast are the same ones that make it "
                "readable by the systems on <a href=\"/geo/\">the AI search page</a>. "
                "You don't have to choose between them.</p>",
            ]),
            ("Two shops in Durres run their own websites", [
                "<p>Victoria Boutique brings Greek labels into Albania and changes "
                "stock with the season. She photographs a piece, adds it from her "
                "phone, and it's on the site in about a minute, in Albanian, Italian "
                "and English. Nothing to license and no monthly fee. "
                "<a href=\"/work/victoria-boutique/\">How that was built</a>.</p>",
                "<p>Intimo Bruna sells the way her customers already buy, which is by "
                "message. Each product page hands off to WhatsApp with the item "
                "already named, so the owner isn't asking which one you mean. "
                "<a href=\"/work/intimo-bruna/\">How that was built</a>.</p>",
                "<p>Both sites are live and in 3 languages. Go and use them: that's "
                "the whole argument.</p>",
            ]),
        ],
        "ledger": [
            ("Decide what the page has to make happen", "What it claims, in what "
             "order, and where somebody is meant to act. Then the layout serves "
             "that."),
            ("Make it fast on a bad phone", "Fonts served from your own domain, no "
             "framework, images sized properly, nothing blocking the first paint. Not "
             "for a score out of 100, but so somebody on mobile data on the bus "
             "actually sees it."),
            ("Your customer reads it in their own language", "Albanian, Italian and "
             "English, each a real page rather than a machine translation bolted on, "
             "with the tags that tell Google which is which."),
            ("You publish it, without ringing anybody", "Where it suits the project "
             "you get a panel and "
             "publish from your phone, with nothing to license and nobody to ring when a "
             "price changes. See <a href=\"/systems/\">custom software</a>.", True),
        ],
        "faq": [
            ("Will a redesign lose the rankings we have?",
             "Not if it's done carefully, and that's mostly discipline: keep the "
             "addresses, keep the content, map every redirect before launch, check the "
             "crawl after. Rankings usually get lost because somebody quietly cut half "
             "the words to make the design tidier."),
            ("Do we get to edit it ourselves?",
             "Where it suits the project, yes. Victoria Boutique and Intimo Bruna both "
             "run their own sites from a phone. If a project doesn't need a panel we "
             "don't build one, because an unused panel is just another thing to keep "
             "working."),
            ("Does a lower price mean it breaks sooner?",
             "What breaks in a cheap site is usually something rented: a theme licence "
             "that lapses, or a plugin nobody updates any more. We don't rent anything, "
             "so there is nothing to renew and nothing to expire in year 2."),
            ("Is a site without a framework limiting?",
             "For a shop, a catalogue, or a business that mainly needs to be found, "
             "it's faster, cheaper to host and has almost nothing to hack. When a "
             "project genuinely needs accounts, payments or live stock we build that "
             "too."),
            ("What does this cost?",
             "From €1,600 with features made for your trade, from €800 with "
             "more pages or languages, and from €400 for about five pages in "
             "one language. What moves it is the number of pages, the number of languages, and whether the site has to "
             "hold stock, bookings or payments. Nothing starts until the number is "
             "in writing."),
            ("Do you work outside Durres?",
             "Yes. Building is remote, so Tirana, the coast and anywhere "
             "else in Albania cost what they cost here. We also build in "
             "Italian for businesses whose customers are in Italy, which is "
             "a different job from translating an Albanian site."),
        ],
        "fig": "instrument",
        "sig": {"kind": "sites", "h": "Seven sites, live today", "lead": "Each one opens its case: what the business needed, what we built and what it does now.", "strip_label": "Seven client sites", "steps_h": "What a website costs, in three steps"},
        "side_note": ("Checkable right now",
                      "Nothing on this page is loaded from another company. Open the "
                      "network tab and count."),
        "related": [("/seo/", "SEO and local search"), ("/systems/", "Custom software")],
        "payoff": "A site that sells while it climbs.",
        "tail": "Bring us the site that isn't pulling its weight.",
    },

    # ------------------------------------------------------------ META ADS --
    {
        "slug": "meta-ads",
        "nav": "Meta ads",
        "schema_name": "Meta advertising",
        "title": "Facebook and Instagram ads in Albania",
        "h1": "Facebook and Instagram ads, with your budget paid straight to Meta.",
        "standfirst": "Paid social is the fastest way to learn whether your offer sells. We run the ads, and the budget goes from you to Meta.",
        "description": "Facebook and Instagram advertising for small businesses. A flat "
                       "monthly fee, never a percentage of what you spend.",
        "og_desc": "A flat fee, never a percentage of your budget.",
        "lead": "Which of those two you get is almost never down to the targeting. "
                "It's the offer, the picture, and what happens in the 90 seconds after "
                "somebody taps. Ads carry the weeks while the slower work underneath "
                "builds up, and the two need each other.",
        "sections": [
            # A yes-or-no question gets a yes and a no, in that order. No
            # /start/ link: the answer ends on what decides the result rather
            # than on an ask, and a link added here would be a link the prose
            # did not reach.
            ("Are Meta ads worth it for a small shop?", [
                "<p>Meta ads are worth it for a small shop when the offer "
                "already works and somebody replies fast. They buy customers "
                "this week while the slower search work builds. They are not a "
                "fix for a weak offer, and most of the result is decided in "
                "the 90 seconds after somebody taps.</p>",
            ]),
            ("How we charge, and why it matters to you", [
                "<p>Most agencies take a percentage of what you spend, so every "
                "conversation about your budget is also a conversation about their "
                "invoice.</p>",
                "<p>We charge a flat monthly fee for the work. That means advice to "
                "spend less this month, or to stop and fix the offer first, costs us "
                "nothing to give. Expect to hear it at some point.</p>",
            ]),
            ("WhatsApp and cash on delivery", [
                "<p>Most advice written in English assumes a checkout and a card. "
                "Around here the sale usually happens in a WhatsApp conversation and "
                "the money changes hands at the door.</p>",
                "<p>That changes the ad, not just the page it lands on. The picture "
                "has to make somebody comfortable starting a conversation, and the "
                "message has to arrive with the product already named so the owner "
                "isn't asking which one.</p>",
                "<p>Then the measurement has to cope with a sale that finishes "
                "offline, which most setups quietly don't. We build for that because "
                "it's what our clients actually do.</p>",
            ]),
            ("The trade where the fastest reply wins", [
                "<p>Heating and cooling is a trade where the job goes to whoever "
                "answers first. A homeowner with no heating rings 3 numbers and books "
                "the one that picks up, and nobody in that situation is comparing "
                "photographs of boilers.</p>",
                "<p>So the site we built for ProAffy argues about response time "
                "instead of craftsmanship, states its guarantee on the page rather "
                "than in the terms, and keeps the path from enquiry to booked visit "
                "short enough to survive somebody cold and annoyed. "
                "<a href=\"/work/pro-affy/\">How that was built</a>.</p>",
            ]),
        ],
        "ledger": [
            ("We look at the offer before you spend", "Most underperforming accounts "
             "get called a targeting problem and are actually an offer problem. We "
             "look at what you're selling and to whom before anything is spent."),
            ("Pictures that earn the stop", "Several angles, tested honestly, killed "
             "quickly. The creative is the targeting now: the platform finds the "
             "audience if the ad shows it who to look for."),
            ("What happens after somebody taps", "An ad is only as good as the 90 "
             "seconds after it. Most accounts we inherit are paying for taps to a page "
             "that was never built to receive them."),
            ("Numbers you can act on", "What's trackable, what isn't, and what the "
             "platform is quietly taking credit for. Then one number you can make a "
             "decision with.", True),
        ],
        "faq": [
            ("How much should I spend?",
             "Enough that a bad month doesn't hurt and a good one tells you something. "
             "We work it out against your margins and what a customer is worth to you, "
             "rather than quoting a figure before we know anything about the business."),
            ("Do ads help my Google rankings?",
             "Not directly. There's no ranking benefit from buying ads. Indirectly they "
             "help a lot: traffic, people searching your name afterwards, and the money "
             "that funds the slow organic work."),
            ("Can you run it and leave us alone?",
             "No. Accounts left alone decay, and you'd be paying us to watch it happen. "
             "If you want it hands-off we'll set it up, hand it over, and tell you what "
             "to check each month."),
            ("What does this cost?",
             "Two numbers, kept separate on purpose. What you pay us to run it is a flat fee, from €400 a month, "
             "decided by how many campaigns and how many languages. What you pay Meta is your budget, it never passes "
             "through us, and we never take a cut of it."),
            ("Can you run ads in Italian?",
             "Yes. The ad, the page it lands on and the reply all have to be "
             "in the same language, or the money leaks at whichever step "
             "changes. That is true of Albanian and Italian equally, and it "
             "is the most common way an ad budget is wasted here."),
        ],
        "fig": "crossover",
        "sig": {"kind": "budget", "range": [100, 3000, 400, 50], "h": "Your budget, our fee and the total", "lead": "The budget goes from your card to Meta. Our fee is separate, so you always see what the ads cost and what the work costs.", "slider": "Your monthly budget for the ads", "to_meta": "To Meta, paid by you", "our_fee": "Our fee, a month", "together": "Together, a month", "from": "from", "note": "No figure here promises clicks or sales: what a budget buys depends on the trade and the town.", "wa": "Ask about ads on WhatsApp", "hi": "Hello minarank studio, I would like to run Meta ads for my business. Budget: about"},
        "side_note": ("How we charge",
                      "A flat monthly fee for the work. Never a percentage of what you "
                      "spend, because that pays an agency to tell you to spend more."),
        "related": [("/web-design/", "Websites"), ("/seo/", "SEO and local search")],
        "payoff": "A budget set by your margins, not our invoice.",
        "tail": "Tell us what you offer and who should be buying it.",
    },
]
