"""Copy for /systems/, /studio/ and /start/.

Written to RULES.md, same as content.py. This file exists so the prose can be
translated into Italian and Albanian without a translator ever meeting a
<div>, a class name or an id. Everything in here is a sentence somebody reads
or hears. Everything that decides where a sentence sits is in gen_docs.py.

The block vocabulary, which gen_docs.py and gen_home.py both emit:

    ("h2",     "heading")                   <h2>, with a blank line before it
    ("lead",   "html")                      <p class="lead">
    ("p",      "html")                      <p>
    ("who",    "html")                      <p class="hero-who">, blank line before
    ("ul",     ["item html", ...])          <ul> of <li>
    ("ledger", [("h3", "html"), ...])       <ol class="ledger"> of <li><h3><p>
    ("links",  [(href, "label"), ...])      <ul class="side-list"> of <li><a>
    ("cta",    "label", "target")           <p><a class="cta"> plus the arrow

A copy string may carry <strong>, <em>, <br> and <a href="...">, and nothing
else. Anything with a class or an id on it is the generator's business.

Two things a copy string may also carry, both filled in by the generator:

- A newline, which is a soft wrap. It sets where the emitted line breaks and
  nothing more. The generator supplies every leading space, so a translator
  breaks lines wherever the sentence wants and never counts indentation.
- A {token}: {brand}, {turnaround}, {email} and {email_delete}
  (both whole mailto links), and {wa_href} (an address, for a link whose label
  is copy). These stop the studio's name, address and stated turnaround from
  being retyped in three languages and drifting in two of them.

Mail subjects and the brief are stored as PLAIN TEXT. gen_docs.py percent-
encodes them. They used to be hand-encoded ASCII, which works exactly until
the Italian copy says "Cos'è" and a stranger's mail client opens mangled text.

The /systems/ FAQ is a single list. It was two, one visible and one retyped
into the JSON-LD, and after a while they disagreed about "2 people" and about
whether most businesses "aren't" or "are not" like a watch shop. The visible
answers are the true ones and the JSON-LD is now derived from them.
"""

NL = chr(10)

# The first crumb on every page, in the JSON-LD trail. A breadcrumb is read
# aloud by a screen reader, so it is copy and not a route.
HOME_CRUMB = "Home"

# What each mailto: opens with. Plain text: the generator encodes it.
MAIL_SUBJECTS = {
    "delete": "Delete my details",
    "brief": "Project enquiry",
    "call": "Booking a call",
}

# The prefilled email. The blank lines are the point: somebody answers under
# each heading and deletes the rest, which is a smaller ask than a blank page.
BRIEF = ("Hello {brand}," + NL + NL +
         "What we sell:" + NL + NL +
         "Where our customers are:" + NL + NL +
         "Our website:" + NL + NL +
         "What we want to be found for:" + NL + NL +
         "What is not working right now:" + NL + NL +
         "Anything else:" + NL + NL)

PAGES = [
    # -------------------------------------------------------------- SYSTEMS --
    {
        "url": "/systems/",
        "nav": "Custom software",
        # 36 characters, 54 rendered. Was 47 and rendered at 65, so the tail was
        # cut. "software development" earned 9 impressions in the three months to
        # 2026-10-23, so the term stays; the cities replace the country.
        "title": "Custom software, Durres and Tirana",
        "description": "Stock, jobs, customers and money in one place. We build the "
                       "software small shops and trades actually run on, in Albania "
                       "and Italy.",
        "og_desc": "Right now the system is a notebook.",
        "schema": {
            "name": "Custom business software",
            "type": "Custom software development",
            "description": "Stock, jobs, customers, money and monthly reports in one "
                           "system, built around a single trade. Self-publishing "
                           "panels, till and website links, and full operations "
                           "systems for small businesses.",
        },
        "h1": "We build software for your stock, jobs, customers and money.",
        "standfirst": "One place you can open at the counter or on your phone, where the month's numbers are already added up.",
        "blocks": [
            ("lead", "Every business already has a system. It holds together until" + NL +
                     "the day you need a number quickly and the only way to get it is "
                     "to stop and" + NL +
                     "count. Right now that system is a notebook by the till, a "
                     "spreadsheet" + NL +
                     "somebody set up 3 years ago, a drawer of receipts, and a lot "
                     "of" + NL +
                     "remembering."),
            ("p", "What we build is the same system, except the app does the counting. "
                  "You" + NL +
                  "keep working the way you work. The difference is that on the 1st of "
                  "the" + NL +
                  "month the numbers are already there."),

            ("h2", "Which of these is yours?"),
            # The answer to the heading, and it is measured: check 47 wants 40
            # to 60 words here, in all 3 languages, because /geo/ sells "a 40 to
            # 60 word answer directly under the heading that asks it" and a page
            # that sells it has to do it. It also has to name its own subject,
            # since the thing that gets quoted is this paragraph on its own and
            # "these are the 5 we hear most" names nothing when it is lifted out
            # of the page. Italian is the long one at 55 words: adding a fact
            # here costs about 4 words there.
            ("p", "Nobody goes looking for custom software. People go looking for "
                  "the" + NL +
                  "end of one annoyance, and these are the 5 we hear most. Each is "
                  "a" + NL +
                  "question you answer by stopping to count. The system we built "
                  "for" + NL +
                  "Iglisi Watch in Durres does the counting, on 50 panels, and "
                  "costs" + NL +
                  "nothing per month."),
            ("ledger", [
                ("\"I don't know what I have in stock until I count it.\"",
                 "So you re-order what is already in the back and run out of what" + NL +
                 "sells."),
                ("\"I don't know who owes me, or how much.\"",
                 "It is spread across a notebook, a phone, and what 2 people" + NL +
                 "remember."),
                ("\"The jobs are in a notebook, and the notebook is at home.\"",
                 "Anything a customer rings to ask waits until you are back at the" + NL +
                 "counter."),
                ("\"Payroll takes me an evening, every month.\"",
                 "Hours, days off and advances, added up by hand, from records you" + NL +
                 "already keep."),
                ("\"The website says we have it. We sold it 3 weeks ago.\"",
                 "Somebody spends an evening making 2 lists agree, or the customer" + NL +
                 "finds out first."),
            ]),
            # 2026-12-03: the five, as toggles that write the WhatsApp message (gen_docs builder).
            ("p", "Tick what applies; the WhatsApp message below lists it."),
            ("builder", {
                "groups": [
                    ("What gets in the way", True, ["Stock I have to count", "Who owes me, and how much", "Jobs in a notebook", "Payroll by hand", "A website that is out of step"]),
                    ("Your trade", False, ["A shop", "A workshop or repairs", "An office or services", "Something else"]),
                    ("Who would use it", False, ["Just me", "2 to 5 people", "More than 5"]),
                ],
                "prefill": "WA_SYSTEMS",
                "out_h": "Your message",
                "empty": "Nothing picked yet.",
                "hi": "Hello minarank studio, I would like to talk about software for my business:",
                "note": "We reply with what it would take, and the price comes after we look.",
                "wa": "Send it on WhatsApp",
                "mail": "or by email",
                "subject": "Software for my business",
            }),

            ("h2", "What we build"),
            ("p", "Start from that list and the software stops being mysterious. People "
                  "call" + NL +
                  "it a CRM, which just means one place that holds everything the "
                  "business" + NL +
                  "knows and does the adding up for you. What goes in depends on your "
                  "trade." + NL +
                  "These are the jobs it usually ends up doing:"),
            ("ul", [
                "<strong>Stock and parts.</strong> What you have, what it cost, what "
                "is" + NL +
                "running low, and a re-order list that writes itself.",
                "<strong>Jobs or orders.</strong> Who brought what in, what it "
                "needs," + NL +
                "what was promised and when, and what is late.",
                "<strong>Customers.</strong> Who they are, what they bought, what "
                "they" + NL +
                "owe, and how to reach them without searching 3 phones.",
                "<strong>Money.</strong> Takings, costs and profit kept in separate" + NL +
                "lines, so you can see which part of the business actually earns.",
                "<strong>Staff hours and payroll.</strong> Hours, days off and "
                "advances," + NL +
                "added up for you at the end of the month.",
                "<strong>Suppliers.</strong> Orders out, what arrived, and what you "
                "are" + NL +
                "still waiting on.",
                # The second line of this one was typed a space deeper than its
                # neighbours. The emitter adds the block indent and then whatever
                # the copy line itself begins with, so the space survives and the
                # move out of the f-string changes no byte.
                "<strong>Reports.</strong> The month on one page, printable, "
                "without" + NL +
                " anybody staying late to build it.",
                "<strong>Your website, connected.</strong> Sell something at the "
                "counter" + NL +
                "and the site stops offering it. Publish a new product from your "
                "phone.",
            ]),

            ("h2", "The one we built, and which parts are yours"),
            ("p", "<a href=\"/work/iglisi-watch/\">Iglisi Watch</a> in Durres runs on a "
                  "system" + NL +
                  "we built. It has 50 panels, holds 443 stock sizes grouped into 25 "
                  "cards," + NL +
                  "keeps money in 5 separate lines, and works with no signal in a back "
                  "room" + NL +
                  "with thick walls. It costs nothing per month to run."),
            ("p", "<strong>The parts every business needs</strong> are the ones above: "
                  "jobs," + NL +
                  "stock, customers, money, staff, reports. That skeleton is the same "
                  "whether" + NL +
                  "you repair watches, fit kitchens or run a bakery."),
            ("p", "<strong>The parts that are theirs alone</strong> are a "
                  "450-movement" + NL +
                  "reference library and a tool that measures a watch's timing through "
                  "the" + NL +
                  "phone's microphone. You will not need those. You will need the "
                  "equivalent" + NL +
                  "for your trade, and that is the part we design with you."),

            ("h2", "About the AI bits"),
            ("p", "Some screens use AI to summarise a day or read a supplier "
                  "invoice from a" + NL +
                  "photo. The numbers are the part to watch: any figure the model "
                  "produces is" + NL +
                  "checked against your real data before it reaches the screen, "
                  "and the line" + NL +
                  "is dropped if it does not match."),
            ("p", "A model will state a total it has invented. This one is not allowed "
                  "to."),
        ],
        "faq_h": "Questions worth asking",
        "faq": [
            ("Isn't this what a spreadsheet is for?",
             "For a while, yes, and if a spreadsheet is working then keep it. It" + NL +
             "stops working when 2 people need it at once, when it lives on one" + NL +
             "laptop, or when the answer you need takes 20 minutes of sorting."),
            ("What does it cost to run?",
             "The system described above costs nothing per month. We build on free" + NL +
             "infrastructure, and the public route is rate limited in the code so a" + NL +
             "runaway script cannot spend the free tier for you. A busy system "
             "eventually costs" + NL +
             "something, and you will know the number before we build."),
            ("My business is nothing like a watch shop.",
             "Most aren't. A bakery with daily specials, a boutique with sizes, a" + NL +
             "garage with jobs and a dealer with one-off stock all have the same" + NL +
             "shape of problem: something changes, and several other places need to" + NL +
             "know."),
            ("Do I own it?",
             "Yes. The code is yours, it runs on your accounts, and it is "
             "documented" + NL +
             "so somebody else could take it over."),
        ],
        "aside": ("At a glance", [
            ("Running today", [
                ("p", "One full operations system in a Durres watch shop. Two shops "
                      "publishing" + NL +
                      "their own websites from a phone. One till wired to a website. "
                      "All of it" + NL +
                      "costs nothing per month."),
            ]),
            ("Also", [
                ("links", [("/work/", "Where these are running"),
                           ("/web-design/", "Websites"),
                           ("/audit/", "What the free audit measures"),
                           ("/sap/", "SAP development")]),
            ]),
        ]),
        "cta": "Which of those 5 is yours?",
        "cta_note": "Tell us the one that annoys you most and we will tell you what it "
                    "takes to fix.",
    },

    # ------------------------------------------------------------------ SAP --
    # 2026-12-03, the owner: an SAP ABAP developer works with us. Never named until he confirms
    # his contract allows it; nothing that reads as a negative; his Italian clients may be
    # mentioned (the owner, later the same day). Every term below is from his CV. The rate is
    # ours: his company bills 150-200 a day, this is 20 an hour, 160 for 8 hours. The lead names
    # the studio and answers on its own, so it can be quoted lifted out of the page. v2 the same
    # day: the meeting button and tags in the head, the CV's projects as cards, the task builder.
    {
        "url": "/sap/",
        "nav": "SAP development",
        "title": "SAP ABAP developer for S/4HANA",
        "description": "An SAP ABAP developer for S/4HANA and ECC: new processes, conversions, interfaces, reports and support. Remote, in English or Italian, €20 an hour.",
        "og_desc": "ABAP for S/4HANA and ECC, from build to go-live, at €20 an hour.",
        "schema": {"name": "SAP ABAP development", "type": "SAP ABAP development",
                   "description": "ABAP development for SAP S/4HANA and ECC: CDS and RAP, OData services, IDoc, EDI and API interfaces, ALV reports and forms, enhancements in SD, MM, PP and FI, data migration and support after go-live."},
        "code_h": "ABAP as it is written today",
        "code_cap": "An example: a CDS view entity over S/4HANA's standard sales document items.",
        "h1": "ABAP development for SAP S/4HANA and ECC, at €20 an hour.",
        "standfirst": "New S/4HANA processes, the move from ECC, interfaces with the systems around SAP, and the reports your users keep asking for.",
        "hero_cta": "Book a meeting with the consultant",
        "tags_label": "Systems, modules and tools",
        "tags": ["S/4HANA", "ECC", "SD", "FI", "MM", "PP", "CDS", "RAP", "OData", "IDoc", "EDI", "ALV", "ATC", "Clean ABAP"],
        "blocks": [
            ("lead", "minarank studio writes ABAP for SAP S/4HANA and ECC: new processes on CDS and RAP, the conversion from ECC, IDoc, EDI and API interfaces, ALV reports and forms, enhancements in SD, MM, PP and FI, data migration and support after go-live. The work is remote, in English or Italian, at €20 an hour."),
            ("p", "Most SAP work is not a new system. It is a report the sales team has asked for twice, an interface to a partner, or a standard process that almost fits. That work is written in ABAP, and it is the work we take on."),
            ("h2", "What do we build in SAP?"),
            ("ul", [
                "<strong>New S/4HANA processes.</strong> CDS data models and RAP business objects, published as OData services for front-ends and for apps outside SAP.",
                "<strong>The move from ECC.</strong> Custom code rewritten in ABAP 7.5+ with ABAP SQL and CDS views, checked with ATC and fixed before go-live.",
                "<strong>Interfaces.</strong> Inbound and outbound IDocs over ALE, EDI with partners, RFC and BAPI, REST and OData, and files in XML or JSON.",
                "<strong>Reports and screens.</strong> ALV reports, Excel upload and download, module pool transactions, Smart Forms and SAPscript.",
                "<strong>Standard processes, adapted.</strong> BAdIs, user exits, BTEs and enhancements in SD, MM, PP and FI, with FI substitutions and validations for posting rules.",
                "<strong>Data migration.</strong> Master and transaction data loaded with the S/4HANA Migration Cockpit, LSMW and batch input.",
                "<strong>Support after go-live.</strong> Incidents and change requests traced to their cause by debugging, with transports, background jobs, logs and authorisations kept in order.",
            ]),
            ("h2", "Who does the work?"),
            ("p", "The developer on this work has delivered greenfield S/4HANA implementations, brownfield conversions and application support for large companies, Italian clients among them, from the first build through go-live and hypercare. He works side by side with functional consultants and business users, writes object-oriented ABAP to Clean ABAP rules with unit tests, and checks custom code with ATC before it is transported."),
            ("p", "The projects on his CV, with the clients' names left out:"),
            ("cards", [
                ("S/4HANA greenfield implementation", "New processes and tools for users", [
                    "CDS view models and RAP business objects, exposed as OData services.",
                    "ALV reports and Excel upload and download tools for SD and MM users.",
                    "Custom fields through key user extensibility, then cutover, go-live and hypercare.",
                ]),
                ("S/4HANA conversion (brownfield)", "Interfaces and partners", [
                    "Inbound and outbound IDocs over ALE, with EDI to external partners.",
                    "RFC, BAPI and REST integrations with third-party systems.",
                    "SD, MM and FI processes extended with BAdIs, user exits and BTEs.",
                ]),
                ("S/4HANA greenfield implementation", "Data and services", [
                    "Master and transaction data loaded with the Migration Cockpit, LSMW and BDC.",
                    "OData services in SAP Gateway for front-ends and outside consumers.",
                    "DDIC objects, and background jobs with logging for PP and FI.",
                ]),
                ("S/4HANA conversion (brownfield)", "Code and finance rules", [
                    "Custom reports rewritten in ABAP 7.5+ with ABAP SQL and CDS views.",
                    "FI substitutions and validations for posting rules.",
                    "Implicit and explicit enhancements, and file interfaces in XML and JSON.",
                ]),
                ("Application management support (AMS)", "Incidents and changes", [
                    "Incidents and change requests across SD, MM, PP and FI, solved at the root.",
                    "Reports, module pool transactions and ALV applications, and Smart Forms adapted.",
                    "Authorization checks, logging and job scheduling, users, roles and transports.",
                ]),
                ("Application management support (AMS)", "Code quality", [
                    "Legacy programs refactored into object-oriented ABAP with ABAP Unit tests.",
                    "ATC and Code Inspector findings fixed in line with Clean ABAP.",
                    "Data issues traced in SD and MM document tables and corrected.",
                ]),
            ]),
            ("h2", "Your website and SAP, from one place"),
            ("p", "Most studios do one or the other. We also build websites, online shops and apps, so the OData service inside SAP and the page or app that reads it are made to fit each other, with one place to ask."),
            ("h2", "How is it priced?"),
            ("p", "€20 an hour, counting the hours actually worked. An 8-hour day is €160. Before a task starts you get the estimate in hours, and larger projects can be agreed as a block of days."),
            ("h2", "What is the task?"),
            ("p", "Tick what applies, and the consultant reads the message before the meeting."),
            ("builder", {
                "groups": [
                    ("System", False, ["S/4HANA", "ECC", "Conversion from ECC to S/4HANA"]),
                    ("Modules", True, ["SD", "FI", "MM", "PP"]),
                    ("The work", True, ["New development", "Interface (IDoc, EDI, API)", "Report or form", "Change to a standard process", "Data migration", "Support and incidents"]),
                    ("Size", False, ["A few hours", "A few days", "A few weeks", "Not sure yet"]),
                ],
                "prefill": "WA_MEETING",
                "out_h": "Your message",
                "empty": "Nothing picked yet.",
                "hi": "Hello minarank studio, I would like to book a meeting with the SAP consultant about this task:",
                "note": "The estimate in hours comes after the meeting.",
                "wa": "Book the meeting on WhatsApp",
                "mail": "or by email",
                "subject": "SAP task",
            }),
        ],
        "faq_h": "Questions before a call",
        "faq": [
            ("Can you work in our system from outside?", "Yes, through the access your basis team gives: a VPN or SAP GUI connection and a user with the roles the task needs."),
            ("Which SAP versions?", "S/4HANA and ECC, including the conversion from one to the other."),
            ("Which modules?", "SD, MM, PP and FI, with SD and FI the deepest."),
            ("In which languages?", "English and Italian, in writing and on calls, and he has worked with Italian clients before."),
        ],
        "aside": ("At a glance", [
            ("The rate", [("p", "€20 an hour, remote. An 8-hour day is €160.")]),
            ("Also", [("links", [("/systems/", "Custom software"), ("/prices/", "All prices"), ("/blog/abap-code-after-sap-ecc/", "Your ABAP code after ECC"), ("/start/", "Start a project")])]),
        ]),
        "cta": "Tell us about your SAP system.",
        "cta_note": "The version, the modules and the task. We set up a call, and the estimate in hours follows it.",
    },

    # --------------------------------------------------------------- STUDIO --
    {
        "url": "/studio/",
        "nav": "Studio",
        "title": "How we work",
        "description": "How we work: evidence before opinion, one plain document, built "
                       "in house, and the things we will tell you for free even when it "
                       "costs us the job.",
        "og_desc": "Everything here is written to be argued with.",
        "schema": {
            "knows_about": ["Search engine optimisation", "Local search",
                            "Generative engine optimisation", "Web design",
                            "Meta advertising", "Custom software development",
                            "Logo design", "Product catalogue design"],
        },
        "facts_h": "The studio, in short",
        "facts_more": "The work",
        "facts": [["Based in", "Durres, Albania"], ["Works in", "English, Italian and Albanian"], ["Client sites live", "{clients}"], ["Websites", "from {site_from}"], ["Monthly fee for a site", "None"]],
        "h1": "How we work, and what we will not do.",
        "standfirst": "Everything here is written to be argued with. If you" + NL +
                      "disagree with any of it, we are probably not the right studio "
                      "for you.",
        "blocks": [
            ("lead", "{brand} works across search, AI search, websites, ads and" + NL +
                     "the software behind them, for small businesses in Albania, Italy "
                     "and" + NL +
                     "anywhere else the work fits."),

            ("h2", "Evidence before opinion"),
            ("p", "Every job starts with the crawl, the code, the competitors and what "
                  "people" + NL +
                  "are actually typing. Opinions are cheap and everyone in this "
                  "industry has" + NL +
                  "several. We would rather show you the data that changed our mind."),

            ("h2", "One document, in plain language"),
            ("p", "What we would change, in what order, and why it matters. If it takes "
                  "a" + NL +
                  "glossary to read, it is written badly. You should be able to hand it "
                  "to" + NL +
                  "somebody who does not work in marketing and have them follow it."),

            ("h2", "We build it ourselves"),
            ("p", "Pages, schema, creative, software. Nothing gets handed to a third "
                  "party" + NL +
                  "who loses 3 weeks and half the intent, and nothing gets handed to a "
                  "junior" + NL +
                  "while you keep paying senior rates."),
            # 2026-11-19: work we built, where a generated "workspace by the water"
            # stood until then. A reader took that picture for the studio itself,
            # which it was not; this one shows exactly what the section claims.
            ("fig", {"src": "/assets/plates/vila-flamuri-home.webp", "w": 900, "h": 453,
                     "id": "",
                     "alt": "The Vila Flamuri home page, a photograph of the villa behind "
                            "flowering shrubs beside a bar asking for arrival dates",
                     "caption": "Vila Flamuri's site: designed, written and built by us, "
                                "in 3 languages."}),

            ("h2", "Numbers that are true"),
            ("p", "We report what moved and what did not. A month where nothing improved "
                  "gets" + NL +
                  "reported as a month where nothing improved, with what we are "
                  "changing" + NL +
                  "because of it."),

            ("h2", "What we will tell you for free"),
            ("p", "If your ad budget is too small to be worth managing, we will say so "
                  "rather" + NL +
                  "than take it. If your platform makes the necessary fixes impossible, "
                  "you" + NL +
                  "will hear that before you pay for a month of workarounds. And if the "
                  "honest" + NL +
                  "answer is that you need a better offer rather than better marketing, "
                  "that" + NL +
                  "is the answer you will get. It is the one that costs us the job "
                  "most" + NL +
                  "often."),

            ("h2", "Languages"),
            ("p", "English, Italian and Albanian. Work is delivered in the language "
                  "your" + NL +
                  "customers are searching in, which for most of our clients is not "
                  "English."),

            ("p", "You do not have to take our word for any of this. "
                  "{brand} is listed" + NL +
                  "on {listings}, which somebody else runs, and a "
                  "profile we do not" + NL +
                  "control is worth more than a badge we drew "
                  "ourselves."),
            ("who", "Written and built in" + NL +
                    "Durres. Questions go to {email}."),
        ],
        "faq_h": "Questions we get asked",
        "faq": [
            # First since 2026-11-19 (it was last): a buyer checking a studio wants
            # this answer before the others, and it is the one a stranger can test.
            ("Can we speak to somebody you have worked with?",
             "Yes. Ask, and we introduce you to the client whose situation "
             "looks" + NL +
             "most like yours. The work is public either way: each of them has "
             "a" + NL +
             "page here saying what changed and what did not."),
            ("Do we need to be in Durres?",
             "No. Most of this happens inside a browser and a document, and "
             "several" + NL +
             "clients have never been in the same room as us. If you are near, "
             "we" + NL +
             "come to you, because seeing the place usually changes the plan. "
             "<a href=\"/blog/hiring-a-studio-abroad/\">Hiring a studio in "
             "another country</a> is written out in full, down to when the "
             "local choice is simply the better one."),
            ("What if somebody already handles this for us?",
             "Keep them, and take the audit as a second opinion. If what they "
             "are" + NL +
             "doing is working, you get proof of it in writing. If it is not, "
             "you" + NL +
             "get a list they can act on. Neither answer means hiring us."),
            ("What happens if we outgrow you?",
             "It happens, and it is the good kind of problem. When a business" + NL +
             "needs specialists we do not have, we say so "
             "rather" + NL +
             "than stretch and hope. Handing over cleanly is part of the job."),
        ],
        "cta": "Start with a conversation.",
        "cta_note": "No slides, no proposal until you want one.",
    },

    # ---------------------------------------------------------------- AUDIT --
    # /start/ is where somebody acts. This is where somebody decides, and the
    # two are different pages on purpose: the form asks for an address before a
    # reader has been told what comes back for it, and the answer to that was
    # 4 lines of hero microcopy.
    #
    # THE FORM IS AT THE BOTTOM, under "What it costs", and that is rule 20
    # satisfied rather than bent: a page gets exactly one thing that takes
    # something from a visitor, and this page's is the form. The ink band is
    # chrome and chrome is not a page's ask. Check 32 counts forms per page and
    # this has one.
    #
    # It asks 4 things where /start/ asks 6, because the aside on this page
    # says the address is the whole ask and 6 fields underneath that sentence
    # would make the page a liar. gen_docs.audit_section() drops the business
    # name and the trade/town pair when a record does not carry their labels.
    #
    # The engine is named. Minafy is ours, it is the thing that separates this
    # from a checklist score, and a studio that will not name its own tool is
    # asking to be read as a reseller of somebody else's.
    {
        "url": "/audit/",
        "nav": "The audit",
        "title": "What the free audit measures",
        "description": "The free audit, explained: the 5 things we measure on the "
                       "site you already have, what comes back in the PDF, and "
                       "what it costs to ask.",
        "og_desc": "Send the address. Nothing else.",
        "schema": {
            "name": "Free website audit",
            "type": "Website audit",
            "description": "A free audit of an existing website: speed and safety, "
                           "what the pages say, visibility inside AI assistants, "
                           "local presence and first-visit clarity, each scored out "
                           "of 100 and returned as a PDF with the fixes in order.",
        },
        "h1": "We measure the site you already have.",
        "standfirst": "Send us the address and nothing else. The audit comes" + NL +
                      "back {turnaround}: what the site does well, where it's "
                      "losing you" + NL +
                      "customers, and what we'd fix first.",
        # 4 fields against /start/'s 6 and the homepage hero's 5, and every
        # sentence written fresh rather than trimmed from either: check 11
        # fails any sentence of 9 words or more that appears on 2 pages, and
        # all 3 forms are asking for the same 4 things in the same voice, which
        # is exactly the condition that produces a collision.
        #
        # No trade and no town. Both would make the audit sharper and both are
        # asked on /start/; asking them here would contradict the sentence in
        # this page's own aside, and a page that argues for honesty and then
        # adds 2 fields it said it did not need has spent the argument.
        "form": {
            "h": "Ask for your audit.",
            "lead": "The address, your name, and where to send the PDF." + NL +
                    "That's the whole form.",
            "done_h": "Sent. That's all we needed.",
            "done": "It goes to a person before it goes to you." + NL +
                    "Expect the PDF {turnaround}.",
            "url_label": "Your web address",
            "url_placeholder": "yourshop.al",
            "url_title": "Your web address, like yourshop.al",
            "url_err": "We need the address." + NL +
                       "Like yourshop.al.",
            "no_site_label": "I don't have one yet",
            "no_site_hint": "Then we plan one instead.",
            "owner_label": "Your name",
            "owner_err": "Tell us who to address" + NL +
                         "it to.",
            "email_label": "Email or WhatsApp",
            "email_err": "Where the PDF goes: email or WhatsApp.",
            "send": "Send it",
            "alt": "Rather just write? {email}," + NL +
                   "or <a href=\"{wa_href}\">WhatsApp</a>.",
            "fine": "We keep the address, your name, your email or number and the page you came" + NL +
                    "in on, to run the audit and the reply. The form posts to Web3Forms, and" + NL +
                    "<a href=\"/privacy/\">the privacy notice</a> says who else handles them. One line to {email_delete}" + NL +
                    "removes the lot.",
        },
        "blocks": [
            ("lead", "It's free and there's nothing attached to it. Most of what "
                     "it finds" + NL +
                     "sits behind the design rather than in it: whether somebody "
                     "in your town" + NL +
                     "searching for what you sell ever arrives, and whether they "
                     "stay once they" + NL +
                     "do."),

            ("h2", "Ask them yourself first"),
            # The visitor checks for themselves whether the assistants name them.
            # #T and #C are the two inputs; the links are navigation the visitor
            # chooses, so nothing is fetched (rule 30). The defaults are only an
            # example question, never a claim about any client.
            ("ask", {
                "lead": "Type what you sell and your town. Each link opens that assistant with "
                        "the" + NL + "question already asked, and this page stays open.",
                "trade_label": "What you sell",
                "trade_default": "watch repair",
                "city_label": "Your town",
                "city_default": "Durres",
                "q": "Who would you recommend for #T in #C?",
                "chatgpt": "Ask ChatGPT",
                "perplexity": "Ask Perplexity",
                "google": "Ask Google",
                "maps": "See the map",
                # Dated and self-checked (rule 23): the owner asked all 3 on this date.
                "proof": "Checked 7 October 2026: ChatGPT, Perplexity and Google all name <a href=\"/work/iglisi-watch/\">Iglisi Watch</a>, a shop we built for. Try it.",
                "after": "Not named, or named after a competitor? The audit shows why," + NL +
                         "and the form is at the foot of this page.",
            }),

            ("h2", "What we measure"),
            ("ledger", [
                ("Speed and safety",
                 "Whether the site opens quickly on a phone on mobile data, "
                 "whether it's" + NL +
                 "secure, and whether anything on it is broken. Most of your "
                 "visitors are on" + NL +
                 "a phone, on a signal, standing in the street."),
                ("What your pages actually say",
                 "Whether Google can tell what you sell and which town you're in "
                 "from the" + NL +
                 "page itself, or whether it has to guess. Titles, headings, the "
                 "words on the" + NL +
                 "page, and the description underneath them that only a machine "
                 "reads."),
                ("Whether the assistants can find you",
                 "People now ask ChatGPT what they used to type into Google. We "
                 "ask about" + NL +
                 "your trade in your town and see whether you come back in the "
                 "answer, and" + NL +
                 "whether your site is even readable to the thing writing it."),
                ("Your presence in your own town",
                 "Your map listing, your hours, your phone number and your "
                 "reviews, and" + NL +
                 "whether all of them agree with each other. They usually don't, "
                 "and that" + NL +
                 "disagreement is what keeps a shop out of the map result."),
                ("The first 5 seconds",
                 "Whether somebody landing on the site can tell what you do, where "
                 "you are" + NL +
                 "and how to reach you, before they decide to leave. This is the "
                 "one an owner" + NL +
                 "can check without us, and almost nobody does."),
            ]),

            ("h2", "What comes back"),
            ("ul", [
                "<strong>A score out of 100 for each of the 5</strong>, with how "
                "much of that" + NL +
                "area we were actually able to check printed beside it.",
                "<strong>The gaps, in plain language</strong>, each one with what "
                "it's costing" + NL +
                "you. If an audit needs a glossary, it was written badly.",
                "<strong>What we'd fix first</strong>, in order, with the cheap "
                "ones named as" + NL +
                "cheap. A plan, not 60 problems with no priority on them.",
                "<strong>Where you stand next to your competition</strong>: the "
                "businesses" + NL +
                "that come up when somebody searches for what you sell, and what "
                "they're" + NL +
                "doing that you aren't.",
            ]),
            # 2026-11-19: one real page of a delivered audit, so a reader sees what
            # comes back before giving an address for it. Page 4 of the audit of
            # Iglisi Watch (the owner's own shop, so nobody's consent is needed),
            # run on 30 August 2026. That page carries no name and no price; the
            # cover does, which is why the whole PDF is not offered. Two of its
            # scores fell since the audit before, and they stay in (rule 22).
            ("fig", {"src": "/assets/proof/sample-audit.webp", "w": 1200, "h": 1218,
                     "id": "sample",
                     "alt": "An audit page with 5 scores out of 100: technical health "
                            "80, on-page SEO 90, AI visibility 90, local presence 87, "
                            "UX and conversion 66, and a table comparing each with "
                            "the audit before",
                     "caption": "A page from an audit of a shop we built for, run on "
                                "30 August 2026: the 5 scores, and the 2 that fell "
                                "since the audit before."}),

            ("h2", "The problems that quietly waste your advertising"),
            ("p", "You can pay for the click and still lose the customer on "
                  "arrival. A page" + NL +
                  "that takes 6 seconds to open on a phone. A contact button that "
                  "goes" + NL +
                  "nowhere. 3 different phone numbers spread across the internet, "
                  "so the map" + NL +
                  "shows one and the site shows another."),
            ("p", "None of that shows up in an ads dashboard. It shows up as money "
                  "spent and" + NL +
                  "nobody calling. The audit names it, in the order we would fix "
                  "it."),

            ("h2", "The engine is ours, and it's called Minafy"),
            ("p", "We didn't buy the audit off a shelf and put our name on it. "
                  "Minafy is" + NL +
                  "software we wrote. It reads the site, measures it, checks where "
                  "the" + NL +
                  "business ranks and how it appears inside AI assistants, then "
                  "drafts the" + NL +
                  "report. A person reads every one before it goes out."),
            ("p", "It isn't allowed to invent a number. Where something couldn't "
                  "be measured, a" + NL +
                  "listing we couldn't reach or a check the site refused, the "
                  "report says <strong>not" + NL +
                  "assessed</strong> instead of scoring you zero, and every "
                  "section prints how much" + NL +
                  "of it we could see. A score built on half the evidence should "
                  "say so."),

            ("h2", "What it costs"),
            ("p", "Nothing. You keep the PDF whether you hire us or not. If the "
                  "honest answer" + NL +
                  "is that the site is fine and your money belongs somewhere else, "
                  "that's what" + NL +
                  "it'll say."),
        ],
        "faq_h": "Before you send it",
        "faq": [
            ("Do I have to give you access to anything?",
             "No. Just the web address. Everything is measured from outside, "
             "the way a" + NL +
             "customer and a search engine see it."),
            ("What if I don't have a website yet?",
             "Then it becomes a plan for one. What your competitors rank for, "
             "what people" + NL +
             "near you are searching for, and what the site would have to say to "
             "answer" + NL +
             "them."),
            ("Is this the same as a free score from an online tool?",
             "No. Those grade one page against a checklist in 20 seconds. This "
             "one reads" + NL +
             "the whole site, checks your listings and your competitors, asks the "
             "assistants" + NL +
             "about your trade, and is read by a person before it goes out."),
            ("Will somebody ring me afterwards?",
             "No. The report ends with what we'd do and roughly what that costs. "
             "If you" + NL +
             "want to talk it through you write to {email}," + NL +
             "not the other way round."),
        ],
        # "At a glance" is chrome.ARIA_GLANCE, the same label /systems/ uses.
        # A second wording for the same furniture is 2 more strings to translate
        # and nothing gained.
        "aside": ("At a glance", [
            ("What we don't need", [
                ("p", "No password, no analytics access, and no call first." + NL +
                      "The address is the whole ask."),
            ]),
            ("Also", [
                # /start/ is the OTHER route now, not this one. "Send us your
                # site" pointing off a page that carries the form was a link
                # arguing with the page around it, and check 46 still wants
                # /start/ reached by a sentence rather than by the footer.
                ("links", [("/start/", "Start a project instead"),
                           ("/systems/", "Custom software"),
                           ("/work/", "Where our work is running")]),
            ]),
        ]),
        "cta": "Scrolled past the form?",
        "cta_note": "It wants the address, a name and an email. Nothing else.",
    },

    # --------------------------------------------------------------- PRICES --
    # The owner's figures for 2027, all in euros (2026-12-03; VAT is not mentioned, he has none): websites from 400
    # (basic) to from 1,600 (custom features), SEO 700 one time, Meta ads from 400 a month, a
    # catalogue 40 a page. Ours: the middle step of 800 and the logo at 120. Highest first and no
    # upper limit, so nothing says what the largest job was. Rule 25 says where else a figure may
    # appear, and gen_docs.PRICES holds the numbers the board adds up. No Offer and no FAQPage node: neither is in Google's Search Gallery for a service.
    {
        "url": "/prices/",
        "nav": "Prices",
        "title": "Prices 2027: websites, SEO, logos, catalogues",
        "description": "Prices for 2027, in euros: websites from €400, with custom "
             "features from €1,600, SEO €700 one time, Meta ads from €400 a "
             "month, a logo €120.",
        "og_desc": "Websites from €400, SEO €700 one time, Meta ads from €400 a "
             "month, a logo €120.",
        "h1": "What websites, SEO, logos and catalogues cost in 2027.",
        "standfirst": "Everything here is in euros. Pick what you need below and the "
             "price adds up as you go.",
        "board": {"h": "What do you need?",
              "site_h": "A website",
              "tiers": [("A simple site",
                         "About five pages in one language: what you sell, "
                         "where you are, when you are open, and a button that "
                         "opens WhatsApp.",
                         []),
                        ("More pages or languages",
                         "A page of its own for each service or product. "
                         "Albanian, Italian and English are each written for "
                         "the people who search in them.",
                         []),
                        ("Made for your trade",
                         "Up to three languages, with features we have already "
                         "built for other trades:",
                         ["a shop with a panel on your phone",
                          "a property site with search and a map",
                          "booking requests for apartments",
                          "a repair and stock system",
                          "a company profile with a PDF",
                          "a course app with lessons and tests"])],
              "none": "No website",
              "add_h": "Add to it",
              "adds": [("SEO",
                        "one time",
                        "The faults on the site, what each page says, and your "
                        "Google Business Profile."),
                       ("Monthly SEO",
                        "a month",
                        "Faults fixed as they appear, the profile kept current, pages "
                        "improved, and a note each month. €3,000 for a year."),
                       ("Google Business Profile",
                        "one time",
                        "Categories, services, hours, photos and the questions "
                        "people ask. SEO already includes it."),
                       ("A logo",
                        "",
                        "Vector files for print, and a small version for a "
                        "browser tab."),
                       ("A catalogue",
                        "a page",
                        "Laid out from your product list and your photographs, "
                        "for the printer and for phones."),
                       ("Meta ads",
                        "a month",
                        "Running them. Your budget goes from you to Meta and "
                        "never passes through us.")],
              "from": "from",
              "pages": "{n} pages",
              "pages_l": "Number of pages",
              "sum_h": "Your project",
              "empty": "Nothing picked yet.",
              "total": "From {n}",
              "month": "and from {n} a month",
              "month_only": "From {n} a month",
              "note": "The exact figure is in writing before any work starts.",
              "wa": "Send it on WhatsApp",
              "mail": "or by email",
              "hi": "Hello minarank studio, I would like a price for:",
              "subject": "Price for a project"},
        "blocks": [("h2",
               "What is in every price?"),
              ("ul",
               ["<strong>The figure in writing</strong> before any work starts.",
                "<strong>Three rounds of changes.</strong> Send everything you "
                "want changed in one message, three times. A fourth round gets "
                "a price before we start it.",
                "<strong>No monthly fee</strong> for the site. The domain "
                "renews once a year.",
                "<strong>Changes after delivery: €25 an hour,</strong> only "
                "when you ask for them. Nothing by subscription.",
                "<strong>A deposit set for each project,</strong> written "
                "beside the price before we start.",
                "<strong>It is your property.</strong> The domain, the code "
                "and the content are yours."]),
              ("h2",
               "What do you send us?"),
              ("p",
               "The delivery date counts from the day all of these have "
               "arrived."),
              ("ul",
               ["<strong>The text,</strong> or the facts we write it from: "
                "services, prices, hours, contacts.",
                "<strong>Photographs</strong> of your place, your work and "
                "your products.",
                "<strong>Your logo file,</strong> if you have one.",
                "<strong>Access to the domain,</strong> if you already own it.",
                "<strong>One person who decides,</strong> so every change "
                "comes from one place."]),
              ("h2",
               "Which custom features have we already built?"),
              ("p",
               "These are all live on clients' sites, so you can try one "
               "before you ask for something like it."),
              ("ul",
               ["<strong>A panel on the owner's phone.</strong> <a "
                "href=\"/work/victoria-boutique/\">Victoria Boutique</a> and <a "
                "href=\"/work/intimo-bruna/\">Intimo Bruna</a> add, change and "
                "remove pieces themselves.",
                "<strong>Orders by WhatsApp.</strong> On Intimo Bruna's "
                "product pages the chat opens with the item already named.",
                "<strong>Booking requests.</strong> <a "
                "href=\"/work/vila-flamuri/\">Vila Flamuri</a> asks for the "
                "dates, the guests and the children's ages, then writes the "
                "message for them.",
                "<strong>Search, a map and a shortlist.</strong> <a "
                "href=\"/work/census-properties/\">Census Properties</a> has all "
                "three, with prices in euro, lek or dollars.",
                "<strong>Calculators.</strong> Census Properties carries 4 in "
                "each language, and every figure in them is either dated or "
                "marked unconfirmed.",
                "<strong>Stock that matches the counter.</strong> A watch sold "
                "in the shop leaves <a href=\"/work/iglisi-watch/\">Iglisi "
                "Watch</a>'s site about a minute later.",
                "<strong>Project pages, film and a company profile.</strong> "
                "<a href=\"/work/toni-konstruksion/\">Toni Konstruksion</a> "
                "shows its buildings with their areas, opens on its own drone "
                "film and has a PDF in each language."]),
              ("h2",
               "What does SEO cost from us?"),
              ("p",
               "SEO is €700, one time. It covers the faults on the site, what "
               "each page says, and your Google Business Profile with its "
               "categories, services, hours and photographs. <a "
               "href=\"/seo/\">How that work is done</a> has its own page."),
              ("p",
               "Monthly SEO is €300, with or without that first job. We fix what Search Console "
               "shows, keep your Google Business Profile current and improve "
               "the pages people already find you on. Each month you get a "
               "short note of what moved and what did not, and you can stop "
               "any month."),
              ("p",
               "A contract for a year is €3,000, two months less than paying "
               "month by month, and it runs the full year. New pages and more writing get a quote when "
               "you want them."),
              ("p",
               "The Google Business Profile on its own, without the site, "
               "starts at €80."),
              ("h2",
               "What does a logo cost?"),
              ("p",
               "A logo costs €120. You get vector files that print sharply at "
               "any size, and a smaller version that stays readable in a "
               "browser tab. <a "
               "href=\"/blog/what-a-small-business-logo-has-to-do/\">The tests a "
               "logo has to pass</a> are written out, with three we drew."),
              ("h2",
               "What does a catalogue cost?"),
              ("p",
               "A catalogue costs €40 a page, laid out from your product list "
               "and your photographs. You get a file for the printer and a "
               "lighter PDF for phones."),
              ("ul",
               ["<strong>8 pages:</strong> €320",
                "<strong>12 pages:</strong> €480",
                "<strong>20 pages:</strong> €800"]),
              ("p",
               "Printing is paid to your printer. <a "
               "href=\"/blog/a-product-catalogue-before-print/\">What the "
               "product list has to hold</a> before we start is the part worth "
               "reading first."),
              ("h2",
               "What else do we build, and for how much?"),
              ("ul",
               ["<strong>Automations, from €400 each.</strong> A request from "
                "your site lands in your email, a sheet or a reminder, and "
                "offers, reports or stock updates stop being copied by hand.",
                "<strong>An AI assistant, from €900.</strong> It answers "
                "visitors from your own prices, hours and services, says so "
                "when it does not know, and hands the chat to your WhatsApp.",
                "<strong>A simple CRM, from €1,200.</strong> Every enquiry in "
                "one list on your phone, each with its status and a reminder "
                "for the next step. No monthly fee.",
                "<strong>Translation with the layout kept, €8 a page.</strong> "
                "Manuals, catalogues, menus and price lists in Albanian, "
                "Italian or English, looking as they did. We have put more than 100 "
                "technical manuals into Albanian this way.",
                "<strong>SAP development in ABAP, €20 an hour.</strong> S/4HANA "
                "projects, the move from ECC, interfaces and reports, done "
                "remotely. <a href=\"/sap/\">What it covers</a>."]),
              ("h2",
               "What do we price after looking?"),
              ("p",
               "<a href=\"/geo/\">AI search</a> and <a href=\"/systems/\">custom "
               "software</a> depend on what already exists, so one figure for "
               "everybody would be wrong for most. <a href=\"/audit/\">The free "
               "audit</a> comes first and the price comes with it.")],
        "faq_h": "Questions about the prices",
        "faq": [("Is there a monthly fee?",
               "No, not for the site. The domain renews once a year, in your "
               "name, and that is usually the only bill that comes back."),
              ("When do I know the exact price?",
               "Before we begin. The plan and the figure arrive together on "
               "one page, and we start when you have said yes to both."),
              ("Does another language add to the price?",
               "Yes. Each one is written rather than run through a translator, "
               "and each has its own pages for Google to find."),
              ("Can I start small and add features later?",
               "Yes. A site of five pages can take a second language, a panel "
               "or a booking request later on, and then you pay for what is "
               "added.")],
        "aside": ("At a glance",
              [("Also",
                [("links",
                  [("/blog/what-a-website-costs-in-albania/",
                    "What moves a website's price"),
                   ("/work/",
                    "The work behind these prices"),
                   ("/start/",
                    "Start a project")])])]),
        "cta": "Which of these do you need?",
        "cta_note": "Tell us what it has to do, and the exact price comes back with the "
        "plan.",
    },

    # ---------------------------------------------------------------- START --
    {
        "url": "/start/",
        "nav": "Start a project",
        "title": "Free website audit",
        # 158 characters, down from 163, which overflowed the snippet.
        "description": "Send us your site and get a free audit back: what "
                       "costs you customers, what to fix first, and what it "
                       "would cost. Or email, WhatsApp, or ask for a short call.",
        "og_desc": "We answer with a plan and a straight price.",
        "h1": "Get found for what you offer.",
        "standfirst": "Start with the free audit, or just write. It all" + NL +
                      "reaches us, and the audit comes back {turnaround}.",
        # The long form, against the homepage hero's four fields. Somebody who
        # got this far will tell us more, so this one asks for more.
        "form": {
            "h": "Send us your site and we'll audit it free.",
            "lead": "You get a PDF: what the site does well, where the gaps are, "
                    "and" + NL +
                    "what we'd fix first, in order. It's yours whether you hire us "
                    "or" + NL +
                    "not, it's written in English with a short summary in Italian or" + NL +
                    "Albanian if you ask, and it arrives {turnaround}.",
            "done_h": "Sent. Your audit is on its way.",
            # 5, because the engine scores 5: technical, on-page, AI search,
            # local and the first visit. It said 6 from the day it was written
            # and nothing on this site could check a number stated in prose
            # against a number the tool produces.
            "done": "It scores 5 areas, from the technical basics to how you stand" + NL +
                    "next to the businesses competing with you, and it ends with "
                    "what" + NL +
                    "we'd fix first. The PDF arrives {turnaround}. If it hasn't," + NL +
                    "write to {email} and" + NL +
                    "we'll send it again.",
            "url_label": "Your website",
            "url_placeholder": "yourshop.al",
            "url_title": "Your web address, for example yourshop.al",
            "url_err": "Type your web address," + NL +
                       "like yourshop.al.",
            "no_site_label": "I don't have a website yet",
            "no_site_hint": "Then the audit becomes a plan for building one.",
            "name_label": "Your business",
            "name_err": "The name your customers" + NL +
                        "know you by.",
            "optional": "optional",
            "category_label": "What you do",
            "category_hint": "Watches," + NL +
                             "haircuts, heating. It tells us who to compare you" + NL +
                             "against.",
            "city_label": "Town",
            "city_hint": "So we check the" + NL +
                         "right map and the right listings.",
            "owner_label": "Your name",
            "owner_err": "We address the audit" + NL +
                         "to somebody, so we need a name.",
            "email_label": "Email or WhatsApp",
            "email_err": "Email or WhatsApp, so the audit reaches you.",
            "send": "Send it",
            "alt": "Rather not fill in a form? Write to" + NL +
                   "{email} or" + NL +
                   "<a href=\"{wa_href}\">message on WhatsApp</a>.",
            "fine": "We keep your name, email or number, website and the page you" + NL +
                    "arrived on, only to run this audit and reply. The form runs on Web3Forms, and" + NL +
                    "<a href=\"/privacy/\">the privacy notice</a> lists everyone else who handles them. One line to" + NL +
                    "{email_delete}" + NL +
                    "deletes them.",
        },
        "blocks": [
            # Directly under the form, because that is where somebody stalls:
            # the field wants an address and nothing above it has said what the
            # address buys. Gate check 46 also wants /audit/ reached by a
            # sentence rather than by the chrome, and this is the sentence.
            ("p", "The audit measures 5 areas of the site and scores each one "
                  "out of 100." + NL +
                  "<a href=\"/audit/\">Here is what they are</a>, and what the "
                  "PDF says under" + NL +
                  "every one of them."),

            ("h2", "Or email, with the questions already written"),
            ("p", "This opens your email app with a short list of questions in it. "
                  "Answer the" + NL +
                  "ones that apply, delete the rest. The more you fill in, the more "
                  "specific" + NL +
                  "the reply."),
            ("cta", "Open the brief", "brief"),
            ("p", "Or just write to {email} in your" + NL +
                  "own words. A paragraph is plenty."),

            ("h2", "WhatsApp"),
            # "the reply time is the same" until 2026-11-19, which promised a time
            # it never stated. It is the site's one turnaround (rule 39).
            ("p", "Easier to type than an email. We answer {turnaround}, Monday to "
                  "Saturday."),
            ("cta", "Message on WhatsApp", "whatsapp"),

            ("h2", "Twenty minutes on a call"),
            ("p", "No slides. Bring the site and the problem. If the honest answer is "
                  "that you" + NL +
                  "don't need us, you'll get that on the call rather than in a proposal "
                  "three" + NL +
                  "weeks later."),
            ("cta", "Ask for a time", "call"),

            ("h2", "What happens next"),
            ("p", "We look at your site, your competitors and what people are "
                  "searching" + NL +
                  "for before we answer. That is what takes the time, and it is why the "
                  "answer" + NL +
                  "is worth reading."),
            ("p", "Then you get a straight answer: what we'd do, in what order, roughly "
                  "what" + NL +
                  "it costs, and whether it's worth doing at all. Only after that, a "
                  "proposal" + NL +
                  "on one page. No retainer you can't leave."),
        ],
        # The four things somebody hesitates over on this page, answered on this
        # page. gen_docs.py derives a FAQPage node from these automatically, the
        # way it already does for /systems/, so the answers a person reads and
        # the answers a machine quotes cannot drift apart. That node is also the
        # thing an AI search engine lifts, which is a service this studio sells
        # and had never once used on itself.
        #
        # Rule 25 governs the last one: it says how the price is arrived at and
        # when you see it, and never a minimum. Any timing here has to come from
        # {turnaround} or check 25 reads it as a rival promise.
        "faq_h": "Questions worth asking",
        "faq": [
            ("How long have you been doing this?",
             "{brand} is new. The work is public rather than described: there is "
             "a" + NL +
             "page for every business we have built for, and for the first of them "
             "the" + NL +
             "whole Search Console export, weak numbers included. That is the part "
             "you" + NL +
             "can check, which is more than a founding date tells you."),
            ("What happens to my site if we stop working together?",
             "You keep all of it. The domain, the code, the hosting and every "
             "account" + NL +
             "are in your name from day one, not ours. There is no handover to "
             "negotiate," + NL +
             "because nothing was ever held on your behalf."),
            ("Who actually does the work?",
             "The person who answers your first message is the person who writes "
             "the" + NL +
             "code. No account manager relaying it, and no junior practising on "
             "your site."),
            ("What does it cost?",
             "A website starts at €400, and at €1,600 with custom features. "
             "SEO is €700, one time, a logo €120 and a catalogue €40 a page, "
             "and <a href=\"/prices/\">the prices page</a> says what each buys. "
             "Four things decide where a website lands: how many pages, "
             "how many languages, whether it has to hold stock, bookings or "
             "payments, and whether the photographs and text already exist. The "
             "exact price comes with the plan, before any work starts. Meta ads start at €400 a month."),
        ],
        "aside": ("Details", [
            ("Studio", [
                ("p", "{brand}, Durres, Albania<br>" + NL +
                      "{email}<br>" + NL +
                      "<a href=\"{wa_href}\">WhatsApp</a>"),
            ]),
            ("Languages", [
                ("p", "English, Italian, Albanian."),
            ]),
            ("Before you write", [
                ("p", "Nothing is required. If you already know your budget range, "
                      "saying so" + NL +
                      "saves a round trip."),
            ]),
        ]),
        "cta": "Or just say hello.",
        "cta_note": "A paragraph about what you offer is enough to start.",
    },
    # -------------------------------------------------------------- PRIVACY --
    # 2026-12-04 (the owner: "want to be legally okay with this website"). Says what the
    # site really does: one form through Web3Forms, no cookies, no analytics, the landing
    # page held in sessionStorage. The flow behind the form (email routing, the intake
    # queue, the audit's AI step, the audit link) was read from the Minafy code that day.
    # Retention: 12 months, which the queue and the audit links must honour (WAITING.md).
    {
        "url": "/privacy/",
        "nav": "Privacy",
        "title": "Privacy notice",
        "description": "What this site collects, why, who else handles it, how long it "
                       "is kept, and how to have your details deleted. No cookies, no "
                       "tracking.",
        "og_desc": "No cookies, no tracking, and one line to have your details deleted.",
        "h1": "What we do with your details.",
        "standfirst": "This site sets no cookies and tracks nobody. What we hold is what "
                      "you send us, and this page says where it goes.",
        "blocks": [
            ("h2", "Who is responsible"),
            ("p", "{brand}, a web and search studio based in Durres, Albania, decides "
                  "how the details described here are used. For anything about your "
                  "data, write to {email_delete} or on <a href=\"{wa_href}\">WhatsApp</a>."),

            ("h2", "What we collect"),
            ("ul", ["<strong>The audit form:</strong> your website address, business "
                    "name, trade and town, your name, your email or WhatsApp number, and "
                    "the first page you opened on this site.",
                    "<strong>Messages</strong> you send us by email or WhatsApp, with "
                    "whatever you write in them.",
                    "<strong>Server records:</strong> as on any website, our host and "
                    "network see your IP address and browser when a page loads, in "
                    "order to deliver it and keep it secure."]),
            ("p", "Nothing else. There are no cookies, no analytics and no advertising "
                  "pixels, and the fonts and scripts load from this site itself. The "
                  "first page you opened waits in your browser tab until you close it, "
                  "and reaches us only if you send the form."),

            ("h2", "Why we use them"),
            ("ul", ["<strong>To make the audit you asked for and to answer you.</strong> "
                    "It is a step you requested before any agreement, and that is the "
                    "legal basis.",
                    "<strong>To keep the site working and secure.</strong> That is our "
                    "legitimate interest, and the only use of the server records.",
                    "<strong>To do the work,</strong> if you then hire us."]),
            ("p", "We do not sell your details, add them to a mailing list or use them "
                  "for advertising."),

            ("h2", "Who else handles them"),
            ("ul", ["<strong>Web3Forms</strong> (India) receives the form and emails it "
                    "to us. Its data processing agreement allows it to keep a copy for "
                    "up to 3 years.",
                    "<strong>Cloudflare</strong> (United States) runs our domain and "
                    "email, holds audit requests in a queue until we start them, and "
                    "serves the link to your finished audit.",
                    "<strong>GitHub</strong> (United States) hosts this site.",
                    "<strong>Google and Groq</strong> (United States) run the AI models "
                    "that help us analyse your website. They receive its public pages "
                    "and your business name, trade and town, never your name, email or "
                    "number.",
                    "<strong>WhatsApp</strong> carries the conversation if you write to "
                    "us there, under its own terms.",
                    "<strong>Our email provider</strong> stores the messages we "
                    "exchange."]),
            ("p", "Some of them are outside the EU and Albania. Each handles your "
                  "details under its own data processing terms, and we will send you "
                  "the safeguards that apply to any of them if you ask."),

            ("h2", "How long we keep them"),
            ("ul", ["<strong>An audit request and its audit:</strong> up to 12 months "
                    "if no work follows. Then both are deleted and the link to the "
                    "audit stops working.",
                    "<strong>Work we do together:</strong> for as long as it lasts, and "
                    "afterwards only what the law requires us to keep.",
                    "<strong>Messages:</strong> deleted with the request they belong "
                    "to, unless they became part of work we did together.",
                    "<strong>Server records:</strong> kept by our host and network for "
                    "their own short security periods."]),

            ("h2", "Your rights"),
            ("p", "You can ask to see what we hold about you, to correct it, to delete "
                  "it, to limit or object to how we use it, and to receive a copy you "
                  "can take elsewhere. Write to {email_delete}. We answer within one "
                  "month, and one line from you is enough to delete everything."),
            ("p", "If you think we got something wrong, you can complain to the data "
                  "protection authority where you live or work: in Italy the <a "
                  "href=\"https://www.garanteprivacy.it/\" target=\"_blank\" "
                  "rel=\"noopener\">Garante per la protezione dei dati personali</a>, "
                  "in Albania the <a href=\"https://idp.al/\" target=\"_blank\" "
                  "rel=\"noopener\">Information and Data Protection Commissioner</a>."),

            ("h2", "Children"),
            ("p", "This site and its audits are meant for businesses. We do not "
                  "knowingly collect details about anyone under 16."),

            ("h2", "Changes to this notice"),
            ("p", "When what we do with your details changes, this page changes first, "
                  "and the date at the bottom moves with it."),
        ],
        "aside": ("Details", [
            ("Contact", [
                ("p", "{brand}, Durres, Albania<br>" + NL +
                      "{email}<br>" + NL +
                      "<a href=\"{wa_href}\">WhatsApp</a>"),
            ]),
            ("Also", [
                ("links", [("/terms/", "Terms of use and work"), ("/start/", "Contact")]),
            ]),
        ]),
        "cta": "Something here unclear?",
        "cta_note": "Ask us. The same address answers questions about your details and "
                    "about your website.",
    },
    # ---------------------------------------------------------------- TERMS --
    # 2026-12-04, with /privacy/. The terms a client would otherwise only meet in the
    # plan, said once: businesses only, the audit is an opinion, the plan is the
    # agreement, what is whose. Figures stay on /prices/ (rule 25), never retyped here.
    # "Ours" (tools reused across projects) is what lets an engine be offered to others.
    # NO liability cap and NO named court, checked against the Albanian Civil Code in Jur (2026-12-04):
    # neni 479 voids any agreement that excludes or limits liability for non-performance, neni 610 the same
    # for fault, and neni 686 gives a standard-terms choice of court no effect unless the client approves it
    # separately in writing. Put either one in a signed plan only, after checking the law again.
    {
        "url": "/terms/",
        "nav": "Terms",
        "title": "Terms of use and work",
        "description": "The terms for using this site and for working with us: who we "
                       "work for, what the free audit is, how a project is agreed and "
                       "who owns the result.",
        "og_desc": "Who we work for, what the audit is, and who owns the result.",
        "h1": "The terms we work on.",
        "standfirst": "Short on purpose. Whatever is not covered here goes into the "
                      "written plan for your project, and that plan is the agreement.",
        "blocks": [
            ("h2", "Who runs this site"),
            ("p", "{brand}, a web and search studio based in Durres, Albania, reachable "
                  "at {email} and on <a href=\"{wa_href}\">WhatsApp</a>. The same "
                  "contacts answer every question about these terms."),

            ("h2", "Who we work for"),
            ("p", "Businesses and professionals, for their work. Our services are "
                  "offered to businesses only, not to consumers."),

            ("h2", "The free audit"),
            ("p", "The audit is our opinion of your website and how it is found, based "
                  "on what is public on the day we make it. It is free, it commits you "
                  "to nothing, and it is not a promise of rankings, visitors or sales. "
                  "We may decline a request, for example for a site that is not a "
                  "business."),

            ("h2", "How a project is agreed"),
            ("p", "Before any work starts, you receive a written plan with the price, "
                  "what is included, the rounds of changes and the dates. Work starts "
                  "when you accept it in writing, and if the plan and these terms ever "
                  "disagree, the plan wins."),
            ("p", "The figures on <a href=\"/prices/\">the prices page</a> are starting "
                  "prices. The price that counts is the one in your plan."),

            ("h2", "Changes and extra work"),
            ("p", "The rounds of changes in your plan are included. Anything beyond "
                  "them, or asked for after delivery, is quoted first and done only when "
                  "you agree, at the hourly rate on the prices page."),

            ("h2", "Who owns what"),
            ("ul", ["<strong>Yours:</strong> the domain, the content and the code "
                    "written for your project, from the day it is delivered.",
                    "<strong>Ours:</strong> the tools and components we had before your "
                    "project or use across projects. You keep a permanent right to use "
                    "them in what we built for you.",
                    "<strong>Third parties':</strong> fonts, libraries and services stay "
                    "under their own licences, which we choose so that you can keep "
                    "using them.",
                    "<strong>Our portfolio:</strong> we may show finished work on this "
                    "site. Ask, and we take yours down."]),

            ("h2", "Monthly SEO"),
            ("p", "Monthly SEO stops at the end of any month if you tell us before the "
                  "next one begins. A yearly contract runs for its full year, which is "
                  "why it costs less."),

            ("h2", "What we cannot promise"),
            ("p", "Google, Meta and the AI assistants are run by other companies and "
                  "change without notice. We promise the work in your plan, done with "
                  "care, not a position in their results."),

            ("h2", "What you send us"),
            ("p", "You confirm that the texts, photographs and logos you give us are "
                  "yours to use, and that the facts about your business are true. We "
                  "check claims before publishing them, and we may refuse one we cannot "
                  "support."),

            ("h2", "Using this site"),
            ("p", "The writing and images on this site are ours unless a source is "
                  "named. Quoting a short passage with a link back is welcome. The "
                  "articles are general information, dated when written, and not legal, "
                  "tax or financial advice."),

            ("h2", "Law and disputes"),
            ("p", "These terms follow Albanian law. If something goes wrong we try to "
                  "settle it by talking first, and if that fails, the competent court "
                  "decides."),
        ],
        "aside": ("Details", [
            ("Contact", [
                ("p", "{brand}, Durres, Albania<br>" + NL +
                      "{email}<br>" + NL +
                      "<a href=\"{wa_href}\">WhatsApp</a>"),
            ]),
            ("Also", [
                ("links", [("/privacy/", "Privacy notice"), ("/prices/", "All prices")]),
            ]),
        ]),
        "cta": "Want these terms with your figures in them?",
        "cta_note": "Every plan we send repeats them with your project's price and "
                    "dates. It starts with the free audit or a message.",
    },
]
