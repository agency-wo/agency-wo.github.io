"""Writing, in Albanian. It mirrors posts.py record for record.

The 5 rules in posts.py all survive the move, and 2 of them get harder:

1. `title` gets 52 characters in Albanian too, and Albanian pays for its
   definiteness in suffixes. One of the 3 titles below is written rather than
   translated, and it says so in a comment above it. `h1` is the full sentence
   and takes back what the title had to drop.

2. `summary` is only on /blog/ and `standfirst` is only on the post, so no
   sentence may sit in both. Check 11 counts sentences of 9 words or more and
   does not care which language they are in.

4. The 3 `payoff` lines ask for 3 different things, as in English: the map, the
   number somebody quoted you, and the thing you still count by hand.

NUMBERS ARE REFORMATTED, NEVER RE-DERIVED. 8.8 -> 8,8, 82k -> 82k,
80.9% -> 80,9%, 137,210 -> 137.210. Every figure in here was typed by a person
reading Search Console, and this file only ever moved a separator.

Register is ti: faqja jote, biznesi yt, adresën tënde, and every imperative is
singular (kërko, bëje, rregullo, provoje, na thuaj). Every ë and ç is a real
character: this file is UTF-8 and carries no HTML entity anywhere.

A newline inside a copy string is a soft wrap and carries no meaning, so the
wraps below were placed for this text rather than copied from the English.
"""

NL = chr(10)

import study_lombardy as S  # the Lombardy study post's figures, read from its published spreadsheet

POSTS = [
    # ================================================================ SEO ===
    {
        "slug": "map-listing-first",
        "src": "43333df9",
        "date": "2026-08-14",
        "updated": "2026-11-19",
        "topic": "Kërkim lokal",
        "work": "iglisi-watch",
        "service": ("/seo/", "SEO dhe kërkim lokal"),

        "title": "Sa kohë i duhet një dyqani të ri për t'u renditur",
        "h1": "Ja si duken 3 muajt e parë të një dyqani të ri në Google.",
        "summary": "Grafiku i vërtetë i Search Console për një biznes që nisi "
                   "pa faqe interneti, përfshirë pjesët që askush nuk i vë në "
                   "screenshot.",
        "standfirst": "Pozicioni 8,8. Përqindje klikimesh 1,1%. Një kulm në "
                      "korrik që nuk kishte lidhje me ne.",
        "description": "Numrat e vërtetë të Search Console nga 3 muajt e parë "
                       "online të një dyqani orësh në Durrës, dhe çfarë duhet "
                       "të rregullojë një biznes lokal para renditjes.",
        "og_desc": "900 klikime nga qershori në gusht 2026, pozicion mesatar 8,8 dhe pjesët që askush nuk i vë në screenshot.",

        "body": [
            ("Përgjigjja e shkurtër", [
                "<p>Nëse nis pa faqe interneti, prit muaj, jo javë, dhe prit që "
                "numrat e parë të duken modestë. Iglisi Watch shkoi nga asgjë "
                "në maj në 900 klikime nga 2 qershori deri më 30 gusht 2026. Pozicion "
                "mesatar 8,8. Përqindje klikimesh 1,1%.</p>",
                "<p>Janë numrat e një biznesi që Google ka nisur ta besojë dhe "
                "nuk ka mbaruar ende së besuari. Njihi të dyja gjysmat para se të punësosh dikë.</p>",
            ]),
            ("Çfarë tregon në të vërtetë grafiku", [
                "<p>Dy vija. Herë e shfaqur, domethënë sa shpesh dyqani doli në "
                "një kërkim. Klikimet, domethënë sa shpesh e zgjodhi dikush. "
                "Herët e shfaqura u ngjitën vazhdimisht nga qershori dhe u "
                "hodhën lart në javën e dytë të korrikut. Klikimet ndoqën, nga "
                "larg.</p>",
                "<p>Kulmi nuk ishte fushatë. Atë javë nuk u nis asgjë. Google "
                "rivlerësoi një faqe që po e kampiononte prej 6 javësh dhe nisi "
                "ta shfaqë për më shumë gjëra, që është pamja që ka zakonisht "
                "lëvizja e parë e vërtetë: jo një vijë që ngjitet, por një "
                "shkallë.</p>",
                "<p>Të gjithë grafikun, të dyja dritaret, mund ta shohësh te "
                "<a href=\"/work/iglisi-watch/\">faqja e Iglisi Watch</a>.</p>",
            ]),
            ("Pse pozicioni 8,8 është titulli i ndershëm", [
                "<p>Pozicion mesatar 8,8 do të thotë fundi i faqes së parë. Një "
                "përqindje klikimesh 1,1% është pak a shumë sa paguan fundi i "
                "faqes së parë. Shumica e studimeve të rastit do t'i linin "
                "jashtë të dyja dhe do të printonin 900-shin.</p>",
                "<p>Kanë rëndësi sepse të thonë ku është puna tjetër. Faqja "
                "shfaqet 82k herë dhe e kthen 1,1% të kësaj në vizita. Kalimi "
                "nga pozicioni 8 te pozicioni 3 nuk shton herë të shfaqura. "
                "Shumëzon atë që ato herë vlejnë tashmë.</p>",
            ]),
            ("Rregullo profilin në Google para faqes", [
                "<p>Në telefon harta vjen e para: 3 biznese, një vlerësim, një "
                "distancë dhe një buton për të telefonuar, e gjitha mbi linkun "
                "e parë të një faqeje. Shumë njerëz nuk zbresin kurrë më "
                "poshtë.</p>",
                "<p>Ajo hartë nuk është faqja jote. Është Profili i Biznesit në "
                "Google, është falas, dhe është i vetmi zë i kësaj liste që "
                "merr një pasdite në vend të muajve.</p>",
                "<p>Shumica e bizneseve të vogla këtu ose nuk janë atje, ose "
                "janë me orare që ishin të sakta në 2019. Kategoritë janë "
                "plotësuar përgjysmë, fotot janë stok, dhe askush nuk u është "
                "përgjigjur pyetjeve që klientët i bëjnë vazhdimisht.</p>",
                "<p>Është gjëja më e lirë e kësaj liste dhe është gjëja që "
                "vendos nëse të merr në telefon dikush 400 metra larg apo "
                "dyqani më poshtë në rrugë. Gjithçka te <a href=\"/seo/\">pjesa "
                "tjetër e punës në kërkim</a> merr muaj. Kjo merr një "
                "pasdite.</p>",
            ]),
            ("Çfarë mori vërtet kohë", [
                "<p>Faqja është në 3 gjuhë, domethënë 3 grupe faqesh, jo një "
                "widget përkthimi. Çdo orë ka faqen e vet. Shton një dhe faqja "
                "e produktit, lista e dyqanit, sitemap-i dhe çdo numër i "
                "shkruar në tekst përditësohen bashkë, në të 3 gjuhët, pa e "
                "prekur askush asgjë.</p>",
                "<p>Kjo pjesë e fundit nuk është zbukurim. Katalogët vjetërohen "
                "sepse mbajtja e njërit të përditësuar është puna e dikujt, dhe "
                "ai dikush po shërben një klient.</p>",
            ]),
            ("Kontrollo vetë", [
                "<p>Kërko riparim orësh në Durrës. Pastaj kërko një dyqan orësh "
                "në Durrës. Bëje në shqip, pastaj në italisht. Preferojmë ta "
                "kontrollosh sesa të na besosh në fjalë, dhe nëse përgjigjja ka "
                "lëvizur që nga gushti, ajo është gjendja e ndershme e kësaj "
                "pune dhe jo një screenshot i zgjedhur nga ne.</p>",
            ]),
        ],
        "payoff": "Auditimi mat si qëndron ti krahas bizneseve që konkurrojnë "
                  "me ty, që në telefon do të thotë ajo hartë. Na dërgo "
                  "adresën tënde dhe e shohim.",
        "related": [("/seo/", "SEO dhe kërkim lokal"), ("/geo/", "Kërkimi me AI")],
    },

    # ================================================================ GEO ===
    {
        "slug": "what-nobody-can-promise-ai-search",
        "src": "acd54645",
        "date": "2026-08-14",
        "updated": "2026-08-14",
        "topic": "Kërkimi me AI",
        "work": "iglisi-watch",
        "service": ("/geo/", "Kërkimi me AI"),

        # WRITTEN, not translated. The full "Çfarë askush nuk mund të të
        # premtojë për kërkimin me AI" is 55 characters and the budget is 52,
        # and every shorter word for premtoj promises something weaker. The
        # object clitic "të" is what goes: the title says nobody can promise
        # this, the h1 says nobody can promise it TO YOU, and the reader meets
        # the h1 second.
        "title": "Kërkimi me AI: çfarë s'mund të premtojë askush",
        "h1": "Çfarë s'mund të të premtojë askush për kërkimin me AI.",
        "summary": "Shifra 40% që citojnë të gjithë nuk do të thotë atë që "
                   "thonë. Dhe 97% e skedarëve llms.txt nuk janë lexuar kurrë.",
        "standfirst": "Ne e shesim këtë shërbim. Ja provat kundër pjesës më të "
                      "madhe të asaj që shitet bashkë me të.",
        "description": "Shesim optimizim për kërkimin me AI, dhe ja çfarë "
                       "tregojnë vërtet studimet: 40%-shi i cituar gabim, "
                       "skedarët llms.txt që askush nuk i lexon dhe ku është "
                       "leva e vërtetë.",
        "og_desc": "Ne e shesim këtë. Ja provat kundër pjesës më të madhe të asaj që shitet me të.",

        "body": [
            ("Përgjigjja e shkurtër", [
                "<p>Askush nuk mund të të premtojë një vend në një përgjigje të "
                "AI, dhe studimet e publikuara nuk mbështesin pjesën më të "
                "madhe të asaj që shitet si GEO. Ne e shesim këtë shërbim. "
                "Prapëseprapë preferojmë ta dish cilat pjesë janë matur dhe "
                "cilat janë përsëritur.</p>",
            ]),
            ("Shifra 40% nuk do të thotë atë që të thanë", [
                "<p>Pothuajse çdo agjenci që shet kërkim me AI citon një rritje "
                "dukshmërie prej 40% nga punimi origjinal GEO i 2024-s. "
                "<a href=\"https://arxiv.org/abs/2607.14035\" "
                "target=\"_blank\" rel=\"noopener\">Vështrimi kritik mbi 45 "
                "studime GEO</a> i Olivier Martinez, nga korriku i 2026-s, "
                "shpjegon çfarë përshkruan ai numër: një fitim relativ brenda "
                "një simulatori ku 5 dokumente janë vendosur tashmë në "
                "kontekstin e modelit.</p>",
                "<p>Nuk është zbulim që rishkrimi i faqes tënde të bën të "
                "gjendesh 40% më shpesh. Kush e citon sikur të ishte, nuk ka "
                "lexuar përtej abstraktit.</p>",
            ]),
            ("97% e skedarëve llms.txt nuk janë lexuar kurrë", [
                "<p>Shembulli më i pastër i një taktike që shitet pa asgjë "
                "prapa. <a href=\"https://ahrefs.com/blog/llmstxt-study/\" "
                "target=\"_blank\" rel=\"noopener\">Ahrefs kontrolloi 137.210 "
                "domene</a> gjatë majit 2026. Rreth 28% publikojnë një skedar "
                "llms.txt, dhe 97% e atyre skedarëve morën zero kërkesa në një "
                "muaj. Nga 3%-shi që u tërhoq, pjesa më e madhe e trafikut "
                "ishin mjete auditimi SEO, jo crawler-a të AI.</p>",
                "<p>Gary Illyes i Google "
                "<a href=\"https://www.seroundtable.com/openai-crawling-llms-txt-files-39811.html\" "
                "target=\"_blank\" rel=\"noopener\">tha se Google nuk e "
                "mbështet dhe nuk ka plane ta bëjë</a>. Skedarin e "
                "shtojmë njësoj, sepse nuk kushton asgjë, dhe e themi qartë te "
                "<a href=\"/geo/\">faqja e kërkimit me AI</a> se asnjë ofrues i "
                "madh nuk del ta lexojë.</p>",
            ]),
            ("Pjesa më e madhe e punës nuk është te faqja jote", [
                "<p>Kjo është e pakëndshmja. Në studimet për atë që citojnë "
                "asistentët e AI, përmbajtja në faqen e vetë biznesit zë rreth "
                "2% të citimeve. AI Search Lab i Wix Studio "
                "<a href=\"https://www.wix.com/studio/ai-search-lab/research/content-types-most-cited-by-llms\" "
                "target=\"_blank\" rel=\"noopener\">lexoi 1 milion "
                "citime</a>: në shërbimet profesionale, listat e palëve të "
                "treta morën 80,9% të citimeve kundrejt 19,1% për faqen e vetë "
                "kompanisë.</p>",
                "<p>Pra puna me leverdinë më të madhe është kryesisht të "
                "përmendesh diku tjetër: direktori, shtypi lokal, një "
                "përmbledhje, një temë forumi, një video. Një agjenci që të shet "
                "kërkim me AI dhe prek vetëm faqet e tua po të shet 2%-shin.</p>",
            ]),
            ("Numrat lëvizin më shpejt se këshillat", [
                "<p>Ahrefs mati sa citime të AI Overview vinin nga 10 rezultatet "
                "e para të Google. Në "
                "<a href=\"https://ahrefs.com/blog/search-rankings-ai-citations\" "
                "target=\"_blank\" rel=\"noopener\">korrik 2025 shifra ishte "
                "76%</a>. 7 muaj më vonë "
                "<a href=\"https://ahrefs.com/blog/ai-overview-citations-top-10\" "
                "target=\"_blank\" rel=\"noopener\">e njëjta matje dha "
                "38%</a>.</p>",
                "<p>Kjo nuk është kundërthënie. Është fusha që lëviz nën këmbët "
                "e të gjithëve, dhe prandaj e datojmë atë që publikojmë dhe e "
                "rishikojmë në vend që ta lëmë aty.</p>",
            ]),
            ("Çfarë nuk dimë", [
                "<p>Nuk kemi të dhëna për Claude. Praktikisht çdo studim i "
                "publikuar mbulon ChatGPT, Perplexity, Gemini dhe AI Overviews "
                "e Google. Nëse dikush të thotë si i zgjedh Claude burimet, "
                "pyet nga erdhi numri.</p>",
                "<p>Nuk kemi të dhëna as për kërkimet në shqip apo në italisht. "
                "Çdo studim që kemi lexuar është në anglisht, mbi faqe "
                "kryesisht amerikane. Për një dyqan në Durrës ai boshllëk nuk "
                "është akademik.</p>",
            ]),
            ("Çfarë ia vlen vërtet të bësh", [
                "<p>Përgjigju pyetjes në 100 fjalët e para, nën një titull që e "
                "bën atë pyetje. Ji konkret: emra, numra, data dhe vende. Ato që "
                "citohen janë faktet që nxirren lehtë, dhe formatimi më vete bën "
                "shumë pak.</p>",
                "<p>Mbaje faqen të mirëmbajtur, sepse freskia sipas datës së "
                "përditësimit të fundit është një nga të paktat sinjale që "
                "qëndron. Pastaj shko dhe përmendu diku që nuk është e "
                "jotja.</p>",
                "<p>Asgjë nga këto nuk është emocionuese dhe e gjitha mund të "
                "kontrollohet, që është ndryshimi mes kësaj dhe një "
                "premtimi.</p>",
            ]),
            ("Provoje me një biznes të vërtetë", [
                "<p>Pyet ChatGPT ku të riparosh një orë në Durrës, pastaj "
                "kërkoji një dyqan orësh në Durrës. "
                "<a href=\"/work/iglisi-watch/\">watch.al</a> e kemi ndërtuar "
                "ne dhe preferojmë ta bësh atë kontroll sesa të besosh një "
                "screenshot.</p>",
            ]),
        ],
        "payoff": "Nëse dikush të ka cituar një numër për kërkimin me AI, "
                  "dërgoje bashkë me faqen tënde dhe të themi nga erdhi ai "
                  "numër.",
        "related": [("/geo/", "Kërkimi me AI"), ("/seo/", "SEO dhe kërkim lokal")],
    },

    # =========================================================== SOFTWARE ===
    {
        "slug": "four-lines-that-were-five",
        "src": "c81cff37",
        "date": "2026-08-14",
        "updated": "2026-08-14",
        "topic": "Software me porosi",
        "work": "iglisi-watch",
        "service": ("/systems/", "Software me porosi"),

        # "kanale të ardhurash", not "zëra". An earlier note here argued that
        # "zë" is the Albanian accounting word for a money line. The founder,
        # who is Albanian, says it is not the word anybody uses, and he is the
        # authority on that. It is replaced everywhere in this record.
        #
        # What the old note got right is kept: "rreshta" still means the 4
        # lines of CODE the bug hid in, and the money sense now has its own
        # word rather than sharing one. English says "lines" for both and
        # leaves the reader to tell them apart; Albanian does not have to.
        "title": "Numrat që një biznes i vogël duhet të ndjekë",
        "h1": "4 kanalet e të ardhurave që në fakt ishin 5.",
        "summary": "Një bug që u fsheh brenda një grafiku për një fazë të tërë, "
                   "dhe çfarë thotë ai për software-in që mban në këmbë një "
                   "biznes të vogël.",
        "standfirst": "Një grafik me shtresa nuk ka një total të vetin që t'i "
                      "dalë kundër, prandaj gënjeu në heshtje me javë.",
        # 172 of the 175 gen_blog allows. "kanale të ardhurash" is 8 characters
        # longer than the "zëra parash" it replaced, which pushed the old
        # phrasing to 181 and stopped the build -- the shorter verb is what
        # bought the room back, not a cut to what the sentence says.
        "description": "Si e mblodhi software-i i një dyqani orësh 4 kanale të "
                       "ardhurash kur ishin 5, pse asnjë test nuk e kapi dhe "
                       "çfarë do të thotë për një biznes që mbahet me fletë "
                       "llogaritëse.",
        "og_desc": "Një grafik me shtresa nuk ka një total të vetin që t'i dalë kundër.",

        "body": [
            ("Përgjigjja e shkurtër", [
                "<p>Software-i që mban në këmbë një biznes zakonisht nuk "
                "prishet me zhurmë. Prishet duke lënë jashtë diçka në heshtje, "
                "dhe biznesi i beson numrit sepse doli nga një ekran.</p>",
                "<p>Ja një që gjetëm në ndërtimin tonë, sa kushtoi dhe pse tani "
                "e kontrollojmë ndryshe.</p>",
            ]),
            ("Një grafik që s'kishte si të gabonte, dhe gaboi", [
                "<p>Sistemi i ndjek paratë në kanale të veçanta që pronari të "
                "shohë cila pjesë e biznesit fiton vërtet. U shtua një kanal i "
                "5-të, dhe 5 grafikë vazhduan të mblidhnin 4.</p>",
                "<p>Nuk u prish asgjë. Asgjë nuk dukej e çuditshme. Një grafik me "
                "shtresa nuk ka një total të vetin që t'i dalë kundër, prandaj "
                "pamja mbeti e besueshme dhe paratë në heshtje nuk dilnin. Punoi "
                "ashtu për një fazë të tërë pune.</p>",
            ]),
            ("Kontrolli që e gjeti, dhe ai që nuk mundi", [
                "<p>Shkruam një kontroll që kërkon në kod çdo vend ku 4 kanalet "
                "origjinale përmenden bashkë. I gjeti 5 grafikët menjëherë.</p>",
                "<p>Nuk mundi ta gjente problemin e 6-të. Një funksion i "
                "emërtonte 4 kanalet si një objekt i shtrirë në 4 rreshta kodi, "
                "që për një kërkim teksti nuk i ngjan aspak një liste.</p>",
                "<p>Ditën që ekzistoi një kanal i 5-të, ai funksion nxori gabim "
                "dhe mori me vete gjithë panelin e statistikave. Një crawler që "
                "hap çdo ekran dhe klikon gjithçka e gjeti brenda një minute. "
                "Asnjë kërkim teksti nuk do ta kishte gjetur.</p>",
                "<p>Kontrolli zëvendësues i pyet vetë funksionet nëse çdo rresht "
                "mban çdo kanal. Kap formën në vend të fjalëve.</p>",
            ]),
            ("Pse ky është argumenti për software-in me porosi", [
                "<p>I njëjti dyqan kishte një problem të dytë të së njëjtës "
                "familje. Të ardhurat dhe paraja ishin i njëjti numër. Nuk "
                "janë.</p>",
                "<p>Paraja fitohet kur ora i kthehet klientit, dhe merret kur ai "
                "paguan vërtet. Një muaj me dorëzime të mëdha dhe pagues të "
                "ngadaltë del si triumf ndërsa arka është bosh.</p>",
                "<p>Një fletë llogaritëse nuk do të ta thotë kurrë këtë, sepse "
                "një fletë llogaritëse nuk ka mendim. Mbledh atë ku e "
                "drejton.</p>",
                "<p>Një i tretë: një orë e shitur me çmim që nuk u sinkronizua "
                "kurrë numërohej si një orë dhe zero para. E panjohura nuk është "
                "zero, prandaj numri i artikujve pa çmim tani udhëton bashkë me "
                "totalin dhe printohet pranë tij.</p>",
            ]),
            ("Çfarë bën në një ditë të zakonshme", [
                "<p>Stoku, riparimet, kush ka borxh çfarë, dhe muaji në një faqe "
                "të printueshme. Punon në një dhomë të pasme me mure të trasha "
                "dhe pa sinjal, sepse biblioteka e referencës janë faqe të "
                "vërteta dhe jo një thirrje te një server. Nuk kushton asgjë në "
                "muaj.</p>",
                "<p>Dhe është e lidhur me faqen e dyqanit: shet një orë te "
                "banaku dhe faqja pushon së ofruari rreth një minutë më vonë, pa "
                "prekur askush një kompjuter. Ajo minutë nuk është figurë "
                "letrare. "
                "Është një cache 60-sekondëshe, dhe ka një test që dështon nëse "
                "zhvendoset.</p>",
                "<p>I gjithë ndërtimi është te "
                "<a href=\"/work/iglisi-watch/\">faqja e Iglisi Watch</a>, dhe "
                "çfarë do të ndërtonim për një zanat tjetër është te "
                "<a href=\"/systems/\">faqja e software-it me porosi</a>.</p>",
            ]),
            ("Pjesa që ia vlen të vidhet", [
                "<p>Nëse një numër në ekranin tënd nuk ka rënë kurrë në "
                "kundërshtim me asgjë, nuk është kontrolluar kurrë. Gjej vendin "
                "ku sistemi yt mbledh diçka, dhe shko mblidhe një herë me dorë. "
                "Është një pasdite falas dhe kështu e gjetëm tonën.</p>",
            ]),
        ],
        "payoff": "Na thuaj çfarë numëron ende me dorë çdo javë. Të themi nëse "
                  "ia vlen të ndërtohet diçka, dhe ta themi edhe kur nuk ia "
                  "vlen.",
        "related": [("/systems/", "Software me porosi"),
                    ("/web-design/", "Faqe interneti")],
    },
    # =========================================================== WEB, 3 LANG ===
    {
        "slug": "a-website-in-3-languages",
        "src": "8ae58264",
        "date": "2026-08-14",
        "updated": "2026-08-14",
        "topic": "Faqe interneti",
        "work": "iglisi-watch",
        "service": ("/web-design/", "Faqe interneti"),

        # "mbetet pas" and not "mbetet në një hap". The English is "stays in
        # step" and the first translation carried the idiom across word for
        # word, which in Albanian says "stays in one pace" and means nothing.
        # Italian did not make this mistake: it says "resta allineato". The
        # Albanian idiom for a thing falling out of sync is "mbetet pas", so
        # the title says no language falls behind.
        "title": "Një faqe në shqip, italisht dhe anglisht",
        "h1": "Një faqe në 3 gjuhë, dhe askush nuk rishkruan asgjë.",
        "summary": "Shumica e faqeve shumëgjuhëshe shmangen nga njëra-tjetra "
                   "derisa 2 nga 3 gjuhët janë gabim. Ja ndërtimi që s'mund "
                   "ta bëjë këtë.",
        "standfirst": "3 gjuhë do të thotë 3 grupe faqesh, jo një widget. "
                      "Pyetja është se çfarë i mban të pajtuara.",
        "description": "Si një dyqan orësh në Durrës e mban faqen në "
                       "shqip, italisht dhe anglisht pa rishkruar njeri "
                       "asnjë fjalë, dhe pse një widget përkthimi nuk "
                       "është e njëjta punë.",
        "og_desc": "3 gjuhë, 58 orë, dhe askush nuk rishkruan asgjë.",

        "body": [
            ("Përgjigjja e shkurtër", [
                "<p>Një faqe e vërtetë shumëgjuhëshe është 3 grupe "
                "faqesh, një për gjuhë, secila e lexueshme nga Google në "
                "adresën e vet. <a href=\"/work/iglisi-watch/\">watch.al</a> "
                "funksionon kështu në shqip, italisht dhe anglisht, me 58 "
                "orë, dhe askush s'e ka përditësuar të njëjtin fakt 2 "
                "herë.</p>",
            ]),
            ("Pse një widget përkthimi nuk është kjo", [
                "<p>Widget-i e rishkruan faqen pasi ajo hapet. Adresa "
                "mbetet një e vetme, kështu Google lexon vetëm një gjuhë, "
                "dhe ai që kërkon në italisht nuk e gjen kurrë faqen "
                "italiane.</p>",
                "<p>Faqet e ndara kushtojnë më shumë, por vetëm një herë. "
                "Janë edhe e vetmja zgjidhje që renditet në çdo gjuhë, që "
                "është arsyeja pse i ke.</p>",
            ]),
            ("Pjesa që zakonisht dështon", [
                "<p>Jo hapja. Faqja është e saktë ditën e parë në të 3 "
                "gjuhët, sepse e kontrolluan të gjithë. Prishet ditën kur "
                "një çmim ndryshon dhe rregullohet vetëm në një gjuhë, "
                "ose një orë shitet dhe hiqet nga 2 prej 3 faqeve që e "
                "listojnë.</p>",
                "<p>Kemi parë tekste të rishkruara në 3 gjuhë të dalin "
                "gabim në 2 prej tyre. Askush s'e bën me qëllim. T'i "
                "mbash 3 faqe njësoj me dorë është punë më vete, dhe ai "
                "që e mban ka edhe një dyqan për të drejtuar.</p>",
            ]),
            ("Çfarë ndërtojmë ne në vend të kësaj", [
                "<p>Çdo fakt jeton në një vend të vetëm. Shto një orë dhe "
                "faqja e produktit, lista e dyqanit, sitemap-i dhe çdo "
                "numër i shkruar në tekst përditësohen bashkë, në të 3 "
                "gjuhët, pa prekur njeri asgjë.</p>",
                "<p>Kjo nuk është veçori që e blen. Është mënyra si është "
                "ndërtuar faqja: fjalët i shkruajnë njerëzit, një herë, "
                "dhe struktura gjenerohet, kështu 3 gjuhët s'mund të mos "
                "pajtohen për çfarë ka në magazinë apo sa kushton.</p>",
            ]),
            ("Çfarë do të thotë për një dyqan si yti", [
                "<p>Nëse klientët e tu kërkojnë në më shumë se një gjuhë, "
                "gjuhët janë dyer të ndara, dhe secila ose ekziston ose "
                "jo. <a href=\"/web-design/\">Puna jonë me faqet</a> i "
                "ndërton të gjitha nga një burim i vetëm, kështu një derë "
                "e dytë s'do të thotë kurrë të paguash dikë që ta mbajë "
                "të vërtetë.</p>",
            ]),
        ],
        "payoff": "Na trego në cilat gjuhë kërkojnë klientët e tu, dhe të "
                  "themi çfarë kërkon një faqe në të gjitha.",
        "related": [("/web-design/", "Faqe interneti"),
                    ("/systems/", "Software me porosi")],
    },

    # ============================================================= COMPOUND ===
    {
        "slug": "the-last-4-weeks",
        "src": "7e4dcad8",
        "date": "2026-08-14",
        "updated": "2026-11-19",
        "topic": "Kërkim lokal",
        "work": "iglisi-watch",
        "service": ("/seo/", "SEO dhe kërkimi lokal"),

        "title": "Rezultatet SEO: pse muaji 3 ia kalon të parit",
        "h1": "4 javët e fundit të tremujorit mundin 8 të parat.",
        "summary": "Nga 900 klikime, nga 2 qershori deri më 30 gusht 2026, 458 "
                   "erdhën në 28 ditët e fundit. Çfarë tregon ajo kurbë para se "
                   "të shpenzosh gjë.",
        "standfirst": "Kërkimi nuk paguan njëtrajtshëm. Tremujori me "
                      "pozicion mesatar 8,8 i vuri mbi gjysmën e "
                      "klikimeve në fund.",
        # Under the 175 characters gen_blog holds every language to.
        "description": "Tremujori i parë online i një dyqani në Durrës, nga "
                       "qershori në gusht 2026: 900 klikime nga Google, 458 në 28 "
                       "ditët e fundit. Pse kërkimi grumbullohet, me numrat e "
                       "vërtetë.",
        "og_desc": "900 klikime nga qershori në gusht 2026. 458 në 28 ditët e fundit.",

        "body": [
            ("Përgjigjja e shkurtër", [
                "<p>Puna me kërkimin paguan në fund, jo njëtrajtshëm. Në "
                "tremujorin e parë online të "
                "<a href=\"/work/iglisi-watch/\">watch.al</a>, nga 2 qershori deri më 30 gusht 2026, Google dërgoi 900 klikime, dhe 458 prej tyre, mbi gjysma, erdhën mes 3 gushtit dhe 30 gushtit, 28 ditët e fundit.</p>",
            ]),
            ("Dritarja më vete", [
                "<p>Ato 28 ditë më vete: 458 klikime nga 33,7k herë e shfaqur, me pozicion mesatar 9,7. Tremujori në tërësi bënte 8,8, pra pozicioni u këqesësua ndërsa klikimet shpejtonin. Përqindja e klikimeve shkoi nga ana tjetër, 1,1% për tremujorin dhe 1,4% në ato 4 javë.</p>",
                "<p>Ajo dyshe faktesh vlen më shumë se secili më vete. Rritja s'erdhi nga renditja më lart, erdhi nga shfaqja për më shumë kërkime, që është ajo çfarë bën Google me një faqe të cilës i ka zënë besë. Pjesët e thonë të njëjtën dy herë: gjysma e klikimeve të tremujorit erdhi nga 41% e herëve të shfaqura, pra ajo që erdhi vonë ktheu më mirë se ajo që erdhi e para.</p>",
            ]),
            ("Pse kurba ka këtë formë", [
                "<p>Një faqe e re i kalon javët e para nën provë. Google "
                "e shfaq pak, sheh çfarë bëjnë njerëzit, dhe zgjeron a "
                "ngushton sipas kësaj. Klikimet që vijnë në muajin e 3-të "
                "i fitoi puna e muajit të 1-rë.</p>",
                "<p>Ta gjykosh punën me kërkimin në javën e 6-të është si "
                "ta gjykosh bukën në gjysmë të pjekjes. Prova e ndershme "
                "është drejtimi i kurbës, jo lartësia e saj.</p>",
            ]),
            ("Çfarë do të thotë për buxhetin tënd", [
                "<p>Provo <a href=\"/seo/\">punën me kërkimin</a> për 2 "
                "muaj dhe ndalo, dhe ke paguar pjesën e sheshtë të "
                "kurbës, pastaj ikën para pjesës që ajo po blinte. Forma "
                "e tremujorit thotë të kundërtën e asaj që sugjeron një "
                "faturë 2-mujore.</p>",
            ]),
            ("Krahasoje me grafikun tënd", [
                "<p>Nëse ke Search Console, shih 90 ditët e tua të fundit "
                "dhe ndaji në 3. Një faqe e re e shëndetshme anon nga e "
                "njëjta anë: e treta e fundit i mund 2 të parat. Një vijë "
                "e sheshtë për 90 ditë është ajo për t'u shqetësuar, dhe "
                "ia vlen një bisedë.</p>",
            ]),
        ],
        "payoff": "Na dërgo grafikun tënd të Search Console dhe e lexojmë "
                  "kurbën bashkë me ty, me fjalë të thjeshta.",
        "related": [("/seo/", "SEO dhe kërkimi lokal"),
                    ("/geo/", "Kërkimi me AI")],
    },

    # ================================================================ PHONE ===
    {
        "slug": "a-shop-that-updates-its-own-site",
        "src": "4a6c0d4e",
        "date": "2026-08-14",
        "updated": "2026-08-14",
        "topic": "Faqe interneti",
        "work": "victoria-boutique",
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Një faqe që e përditëson vetë nga telefoni",
        "h1": "E përditëson faqen nga telefoni, dhe s'paguan njeri.",
        "summary": "Artikujt e rinj dalin në faqe për rreth një minutë, "
                   "nga telefoni, pa licencë dhe pa pagesë mujore.",
        "standfirst": "Kostoja e vërtetë e faqes së një dyqani s'është "
                      "ndërtimi. Është licenca, pagesa mujore dhe njeriu "
                      "që duhet të marrësh në telefon.",
        "description": "Victoria Boutique në Durrës shton, ndryshon dhe "
                       "heq artikuj nga telefoni, në 3 gjuhë, pa asgjë "
                       "për të licencuar dhe pa njeri për të thirrur. Si "
                       "funksionon ai ndërtim.",
        "og_desc": "Mall i ri në faqe për rreth një minutë, nga telefoni, "
                   "me zero kosto në muaj.",

        "body": [
            ("Përgjigjja e shkurtër", [
                "<p><a href=\"/work/victoria-boutique/\">Victoria "
                "Boutique</a> në Durrës shton, ndryshon dhe heq artikuj "
                "nga telefoni. Një artikull i ri është në faqe për rreth "
                "një minutë, në shqip, italisht dhe anglisht. S'ka "
                "sistem përmbajtjesh për të licencuar, s'ka pagesë "
                "mujore, dhe s'ka njeri për të thirrur.</p>",
            ]),
            ("Ku shkojnë zakonisht paratë", [
                "<p>Shumica e faqeve të dyqaneve mbajnë 3 kosto të "
                "rregullta që pronari s'i ka zgjedhur kurrë: licencën e "
                "një sistemi përmbajtjesh, pagesën mujore të një "
                "platforme, dhe zhvilluesin që e merr në telefon për çdo "
                "ndryshim, se sistemi është tepër i ndërlikuar për t'u "
                "prekur.</p>",
                "<p>Secila është e vogël. Bashkë janë një abonim te faqja "
                "jote vetë, përgjithmonë, dhe janë arsyeja pse kaq shumë "
                "faqe dyqanesh heshtazi ndalojnë së përditësuari.</p>",
            ]),
            ("Çfarë bën ajo konkretisht", [
                "<p>E fotografon artikullin, hap një panel në telefon, "
                "dhe shkruan një emër e një çmim. Të tjerat i bën faqja: "
                "artikulli del në të 3 gjuhët, dhe kur shitet e heq në "
                "të njëjtën mënyrë.</p>",
                "<p>Paneli u ndërtua për të, një herë. Asgjë s'rinovohet, "
                "asgjë s'skadon, dhe faqja vazhdon të punojë, u "
                "dëgjofshim përsëri a jo. Është e saja në kuptimin më të "
                "thjeshtë: punon pa ne.</p>",
            ]),
            ("Pse kjo s'është oferta e zakonshme", [
                "<p>Agjencitë shesin abonime sepse abonimet i paguajnë "
                "agjencitë. Një faqe që s'kushton asgjë për t'u mbajtur "
                "është biznes më i keq për ne dhe më i mirë për dyqanin, "
                "dhe prandaj nisim që andej. Ajo që nisi si punë e "
                "vetme për të, tani ia dorëzojmë klientit të "
                "radhës.</p>",
                "<p><a href=\"/web-design/\">Faqet tona</a> ndërtohen "
                "kështu si parazgjedhje. Kostoja e mbajtjes është një "
                "emër domaini.</p>",
            ]),
        ],
        "payoff": "Na pyet sa të kushton në vit ta mbash faqen që ke, dhe "
                  "sa do të kushtonte ta kishe vërtet tënden.",
        "related": [("/web-design/", "Faqe interneti"),
                    ("/systems/", "Software me porosi")],
    },

    # ================================================================ ANSWER ===
    {
        "slug": "whoever-answers-first",
        "src": "80244259",
        "date": "2026-08-14",
        "updated": "2026-08-14",
        "topic": "Meta ads",
        "work": "pro-affy",
        "service": ("/meta-ads/", "Meta ads"),

        "title": "Pse punën e merr ai që përgjigjet i pari",
        "h1": "Puna i shkon atij që përgjigjet i pari.",
        "summary": "Reklamat e blejnë telefonatën. Kush e fiton punën "
                   "vendoset në minutat pas saj.",
        "standfirst": "Ai që mbetet pa ngrohje merr 3 numra dhe rezervon "
                      "atë që përgjigjet. Reklama është gjysma më e "
                      "vogël.",
        "description": "Pse mjeshtrit humbin punë që i paguan për t'i "
                       "gjetur: kërkesa u shkon 3 firmave dhe fiton "
                       "përgjigjja më e shpejtë. Çfarë mësuam duke "
                       "ndërtuar për sektorin e ngrohjes.",
        "og_desc": "3 firma e marrin telefonatën. Puna i shkon asaj që "
                   "përgjigjet.",

        "body": [
            ("Përgjigjja e shkurtër", [
                "<p>Në zanatet, reklama s'e fiton punën. Ai që mbetet pa "
                "ngrohje merr 3 numra dhe rezervon atë që përgjigjet. "
                "Gjithçka që shpenzon për t'u gjetur vendoset në minutat "
                "pasi dikush të ka gjetur.</p>",
            ]),
            ("Forma e klientit në emergjencë", [
                "<p>Ai që i ka vdekur kaldaja s'bën kërkime. Po zbret "
                "nëpër një listë, dhe lista është e shkurtër. Të jesh "
                "aty është ajo që <a href=\"/meta-ads/\">reklamat</a> e "
                "blejnë. Të qëndrosh aty më gjatë se një telefonatë pa "
                "përgjigje varet nga ti.</p>",
                "<p>Prandaj 2 firma mund të xhirojnë të njëjtën reklamë, "
                "të paguajnë të njëjtat para, dhe të kenë muaj krejt të "
                "ndryshëm. Ndryshimi s'ka qenë kurrë reklama.</p>",
            ]),
            ("Çfarë ndërtuam për një biznes ngrohjeje", [
                "<p><a href=\"/work/pro-affy/\">ProAffy</a> gjeneron "
                "kërkesa për firma ngrohjeje dhe ftohjeje, pra ky "
                "problem është gjithë biznesi i tyre. Faqja që ndërtuam "
                "për ta është formuar rreth shpejtësisë së përgjigjes "
                "më shumë se rreth pamjes: e vetmja punë e faqes është "
                "ta nisë bisedën tani.</p>",
                "<p>Garancia rri hapur në faqe në vend që të groposet në "
                "kushte, sepse një klient me ngut kushtet s'i lexon, "
                "dhe besimi ka rreth një fjali kohë për të lindur.</p>",
            ]),
            ("90 sekondat që vendosin gjithçka", [
                "<p>Pjesa më e madhe e rezultatit vendoset në 90 "
                "sekondat pas prekjes. A hapet faqja, a e thotë atë që "
                "i duhet, a ka një mënyrë të qartë për të të gjetur, "
                "dhe a merr vërtet përgjigje ajo mënyrë.</p>",
                "<p>Çdo hap rregullohet, dhe asnjëri s'është më shumë "
                "shpenzim reklamash. Prandaj do të ta themi kur "
                "rregullimi i ndershëm është koha jote e përgjigjes, jo "
                "buxheti yt.</p>",
            ]),
        ],
        "payoff": "Na pyet sa shpejt mori përgjigje kërkesa jote e "
                  "fundit. Nëse s'e di, ajo është përgjigjja.",
        "related": [("/meta-ads/", "Meta ads"),
                    ("/web-design/", "Faqe interneti")],
    },
    # ====================================================== INDUSTRY: WATCH ===
    {
        "slug": "watch-shops-and-jewellers",
        "src": "ab66c833",
        "ask": ("dyqan orësh", "Durrës"),
        "date": "2026-08-14",
        "updated": "2026-12-04",
        "topic": "Kërkim lokal",
        "work": "iglisi-watch",
        "service": ("/seo/", "SEO dhe kërkim lokal"),

        "title": "SEO për dyqane orësh në Durrës",
        "h1": "Një dyqan orësh janë 2 biznese, dhe vetëm 1 ka ngut.",
        "summary": "Riparimet kërkohen me ngut. Orët studiohen me javë. Një "
                   "dyqan i vetëm duhet t'u përgjigjet të dyjave.",
        "standfirst": "Ai që ka bateri të mbaruar dhe ai që po mbledh para për "
                      "një Seiko nuk janë i njëjti njeri, dhe asgjë nuk i "
                      "kap të dy njëherësh.",
        "description": "Riparimi i orës është kërkim lokal me ngut, blerja e "
                       "saj është kërkim i ngadaltë. Çfarë bëri një dyqan në "
                       "Durrës për të dyja, dhe numrat pas 3 muajsh.",
        "og_desc": "Riparimet kanë ngut. Shitjet jo. Një dyqan, 2 kërkime "
                   "krejt të ndryshme.",

        "body": [
            ("Përgjigjja e shkurtër", [
                "<p>Një dyqan orësh shet 2 gjëra që sillen krejt ndryshe. Një "
                "riparim është një hall që dikush do ta heqë qafe këtë javë. "
                "Një orë është një vendim që dikush e rrotullon në kokë një "
                "muaj të tërë.</p>",
                "<p>Shumica e dyqaneve ndërtojnë për njërën dhe pastaj pyesin "
                "pse tjetra nuk vjen kurrë.</p>",
            ]),
            ("Ai që riparon ka ngut dhe është aty pranë", [
                "<p>Një orë e ndalur kërkohet nga telefoni, zakonisht me një "
                "vend brenda fjalëve: bateri, rrip, kurorë. Ai njeri nuk po "
                "krahason mjeshtëri. Do dikë afër që e ka hapur.</p>",
                "<p>Ai kërkim fitohet në hartë, jo në faqe. Orari, adresa dhe "
                "nëse të ka vlerësuar njeri e vendosin, dhe të 3 rrinë te i "
                "njëjti profil falas.</p>",
            ]),
            ("Ai që blen shkon ngadalë dhe lexon gjithçka", [
                "<p>Kush shpenzon kursimet e 3 muajve për një orë lexon me "
                "javë para se të hyjë brenda. Krahason të njëjtin model nga "
                "dyqan në dyqan, kërkon një çmim dhe do të dijë se shitësi "
                "ekziston vërtet.</p>",
                "<p>Atij klienti i duhet një faqe për çdo orë, me emrin e "
                "modelit shkruar ashtu si e shkruan ai dhe një çmim sipër. Një "
                "dyqan me një faqe të vetme që thotë shesim orë në atë "
                "krahasim nuk hyn fare.</p>",
            ]),
            ("Pse një dyqani i duhen të dyja", [
                "<p>Riparimet paguajnë qiranë ndërsa faqet e modeleve "
                "vjetërohen sa duhet për t'u gjetur. Kërkimi shpërblen një "
                "faqe që ekziston prej kohësh, harta shpërblen një biznes që "
                "përgjigjet këtë javë.</p>",
                "<p>Të mbash vetëm gjysmën e shpejtë do të thotë të nisesh nga "
                "zeroja çdo tremujor. Të mbash vetëm atë të ngadaltën do të "
                "thotë të presësh me muaj me banak bosh.</p>",
            ]),
            ("Çfarë deshi te një dyqan në Durrës", [
                "<p><a href=\"/work/iglisi-watch/\">Iglisi Watch</a> nuk "
                "kishte fare faqe, prandaj te numri i nisjes nuk ka asgjë për "
                "t'u mburrur: ishte zero. Një faqe për secilën nga 58 orët, në "
                "3 gjuhë, plus profili në Google.</p>",
                "<p>Nga 2 qershori deri më 30 gusht 2026 Google solli 900 klikime, me "
                "renditje mesatare 8,8 dhe përqindje klikimesh 1,1%. Këta 2 "
                "numrat e fundit janë të dobët, dhe rrinë te grafiku i "
                "<a href=\"/work/iglisi-watch/\">faqes së tyre</a> bashkë me "
                "pamjen nga erdhën. Marrë në gusht 2026, dhe kërkimi nuk rri "
                "në vend, prandaj kontrolli yt do të tregojë diçka "
                "tjetër.</p>",
            ]),
            ("Çfarë tjetër i duhet një dyqani orësh", [
                "<p>Një <a href=\"/prices/\">katalog</a> i shtypur i orëve që "
                "ke në dyqan, për blerësin që do ta mendojë në shtëpi. <a "
                "href=\"/meta-ads/\">Meta ads</a> kur vjen një markë e re ose "
                "një grup orësh të përdorura, që t'u shfaqen njerëzve që mund "
                "të vijnë me makinë.</p>",
                "<p>Kur një orë e shitur në banak duhet të hiqet edhe nga "
                "faqja, kjo bëhet me një <a href=\"/systems/\">software të bërë "
                "për dyqanin</a>, si ai që përdor Iglisi Watch. Manualet dhe "
                "fletët e garancisë mund t'i <a href=\"/prices/\">sjellim në "
                "shqip</a> duke ruajtur faqosjen.</p>",
            ]),
        ],
        "payoff": "Na thuaj cila gjysmë e dyqanit tënd rri e qetë, riparimet "
                  "apo shitjet, dhe ta themi cili kërkim po të mungon.",
        "faq": [
            ("Pjesa më e madhe e punës sime janë riparimet, jo shitjet. "
             "A ndihmon kërkimi aty?",
             "Riparimet janë gjysma më e lehtë. Kush ka një orë të "
             "ndalur shkruan problemin, markën ose rripin, dhe kërkon "
             "brenda pak kilometrave. Atë kërkim mund ta fitosh. Të "
             "shesësh është më e vështirë, sepse aty ke përballë çdo "
             "shitës online të Evropës."),
            ("A duhet t'i rendis të gjitha markat e orëve që riparoj?",
             "Rendit ato që riparon vërtet, me emër, në një faqe që një "
             "njeri mund ta lexojë. Kështu të gjen kush kërkon markën e "
             "vet. Të rendisësh marka që nuk di t'i riparosh vetëm sa do "
             "të thotë se telefonata vjen, ti thua jo, dhe e ke paguar."),
            ("Shes të përdorura. A ndryshon gjë?",
             "Ndihmon. Një copë e përdorur është unike, ndaj faqja e saj "
             "nuk ka thuajse konkurrencë, dhe njerëzit kërkojnë modele "
             "të sakta. Funksionon vetëm nëse çdo copë merr fjalët e "
             "veta dhe fotot e veta në vend që të përfundojë në një "
             "galeri."),
            ("A më duhet dyqan online, apo mjafton të gjendem?",
             "Për shumicën e punishteve që jetojnë me riparime, mjafton "
             "të gjendesh. Të arkëtosh online është punë më e madhe dhe "
             "detyrim më i madh, dhe nuk i shërben atij që është në "
             "rrugë para teje me kapësen e thyer. Do të shesësh online "
             "më vonë, nëse kërkesa del e vërtetë."),
            ("Çfarë e përcakton çmimin?",
             "Sa copë do në vitrinë, nëse arkëton online, dhe sa gjuhë. "
             "Një faqe që bën të gjendet një punishte është e vogël. Një "
             "katalog me dyqind copë me çmime dhe gjendje është punë "
             "tjetër, dhe të themi cilën po kërkon."),
        ],
        "related": [("/seo/", "SEO dhe kërkim lokal"),
                    ("/web-design/", "Faqe interneti")],
    },

    # ==================================================== INDUSTRY: FASHION ===
    {
        "slug": "fashion-boutiques",
        "src": "53d73cf7",
        "ask": ("butik veshjesh", "Durrës"),
        "date": "2026-08-14",
        "updated": "2026-12-04",
        "topic": "Faqe interneti",
        "work": "victoria-boutique",
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Faqe për një butik në Durrës",
        "h1": "Halli i një butiku nuk është trafiku. Është vjetërimi.",
        "summary": "Malli ndërrohet çdo javë. Një faqe që tregon sezonin e "
                   "shkuar bën më shumë dëm sesa mos ta kesh fare.",
        "standfirst": "Rrobat janë vetë biznesi. Nëse faqja tregon atë që "
                      "shite në mars, po flet kundër teje.",
        "description": "Pse faqja e një butiku vjetërohet brenda një sezoni, "
                       "sa të kushton, dhe si një zonjë dyqani në Durrës e "
                       "mban të vetën të freskët nga telefoni.",
        "og_desc": "Një faqe që tregon sezonin e shkuar flet kundër teje.",

        "body": [
            ("Përgjigjja e shkurtër", [
                "<p>Një butik e ndërron mallin më shpejt nga sa ka qejf njeri "
                "të përditësojë një faqe. Kështu faqja mbetet pas, dhe klientja "
                "që bëri rrugë për një copë të shitur në mars nuk kthehet "
                "më.</p>",
                "<p>Zgjidhja nuk është disiplina. Është ta bësh përditësimin "
                "punë një minute.</p>",
            ]),
            ("Si blen vërtet një kliente", [
                "<p>Sheh një copë në Instagram, pastaj do të dijë 2 gjëra: a "
                "është ende aty dhe sa kushton. Asnjëra prej të dyjave nuk "
                "rri në një postim 3 javësh.</p>",
                "<p>Atëherë kërkon dyqanin me emër, hyn te faqja dhe brenda "
                "një minute vendos nëse ky vend punon ende.</p>",
            ]),
            ("Pse shumica e këtyre faqeve kalben", [
                "<p>Faqen e bën dikush tjetër. Të shtosh një copë do të thotë "
                "t'i shkruash, të presësh dhe të kontrollosh që doli si duhet. "
                "Në muajin e tretë nuk e bën më njeri, dhe faqja bëhet në "
                "heshtje fotografia e një jave pranvere.</p>",
                "<p>Një pagesë mujore e keqëson punën në vend që ta "
                "përmirësojë: tani dyqani po paguan për atë që ka mbetur "
                "jashtë kohe.</p>",
            ]),
            ("Çfarë ndërtojmë për një dyqan të tillë", [
                "<p><a href=\"/work/victoria-boutique/\">Victoria "
                "Boutique</a> sjell marka greke në Shqipëri dhe e ndërron "
                "mallin me sezonin. Zonja fotografon një copë, hap një panel "
                "në telefon dhe e ngjit vetë.</p>",
                "<p>Asnjë sistem për të licencuar, asnjë pagesë mujore, askush "
                "për të marrë në telefon. Faqja është shqip, anglisht dhe "
                "italisht, dhe ndërrimi i gjuhës punon edhe me JavaScript të "
                "fikur.</p>",
            ]),
            ("Çfarë do të thotë kjo për dyqanin tënd", [
                "<p>Pyet veten çfarë do të të duhej që të vije një copë online "
                "tani, aty ku je në këmbë. Nëse përgjigjja e ndershme përfshin "
                "një njeri tjetër, faqja do të ketë mbetur jashtë kohe brenda "
                "sezonit tjetër dhe s'ke ç'i bën.</p>",
            ]),
            ("Çfarë tjetër i duhet një butiku", [
                "<p><a href=\"/meta-ads/\">Meta ads</a> në javën kur vjen një "
                "koleksion i ri, që të çojnë te rrobat që janë tashmë në faqe e "
                "jo te faqja kryesore. Një <a href=\"/prices/\">logo</a> që "
                "lexohet edhe mbi një qese, një etiketë dhe ekranin e "
                "telefonit.</p>",
                "<p>Një lookbook për çdo stinë, i faqosur si <a "
                "href=\"/prices/\">katalog</a> me fotot e tua dhe i dërguar "
                "klientëve të rregullt në WhatsApp. <a href=\"/seo/\">SEO</a> "
                "për markat që mban, sepse shumë njerëz shkruajnë emrin e "
                "markës para se të dinë emrin e ndonjë dyqani.</p>",
            ]),
        ],
        "payoff": "Na dërgo fotografinë e diçkaje që e vure në vitrinë këtë "
                  "javë, dhe ta themi sa do të zgjaste ta vije online.",
        "faq": [
            ("Malli ndryshon çdo javë. A do të jetë faqja e vjetëruar "
             "pas një muaji?",
             "Vetëm nëse është ndërtuar që për ta ndryshuar të duhemi "
             "ne. E jotja është ndërtuar që ta ndryshosh nga telefoni, "
             "si poston: çfarë hyri, çfarë mbaroi, çfarë sapo erdhi. Një "
             "faqe që askush nuk di ta përditësojë fillon të gënjejë për "
             "mallin që në javën e dytë."),
            ("A duhet të shes online apo mund vetëm të tregoj çfarë kam?",
             "Mund vetëm ta tregosh, dhe për shumë butika është zgjedhja "
             "e duhur. Njerëzit kontrollojnë nëse e ke atë copë në masën "
             "e tyre dhe pastaj vijnë. Të shesësh online shton pagesat, "
             "dërgesat dhe kthimet, që janë tre punë në vend të një."),
            ("Instagrami tashmë më funksionon. Pse më duhet një faqe?",
             "Mbaje Instagramin, aty shihet. Ajo që nuk do të bëjë është "
             "të dalë kur dikush kërkon një fustan në qytetin tënd, dhe "
             "nuk është i yti. Faqja është pjesa që e zotëron ti dhe "
             "pjesa që kërkimi di ta lexojë."),
            ("Po masat dhe kthimet?",
             "Shkruaji aty ku klienti i gjen pa pyetur. Gati të gjitha "
             "pyetjet që u përgjigjesh në mesazhe çdo ditë janë të "
             "njëjtat pesë, dhe një faqe që u përgjigjet të kursen "
             "mesazhet dhe u përgjigjet edhe atyre që nuk do të kishin "
             "shkruar kurrë."),
            ("Çfarë e përcakton çmimin?",
             "Sa copë vendos online, nëse arkëton, dhe sa gjuhë. Të "
             "tregosh një stendë në një gjuhë është e vogël. Një dyqan "
             "me pagesa, dërgesa dhe kthime në tre gjuhë jo."),
        ],
        "related": [("/web-design/", "Faqe interneti"),
                    ("/seo/", "SEO dhe kërkim lokal")],
    },

    # =================================================== INDUSTRY: LINGERIE ===
    {
        "slug": "lingerie-shops",
        "src": "1233ca11",
        "ask": ("dyqan të brendshmesh", "Durrës"),
        "date": "2026-08-14",
        "updated": "2026-12-04",
        "topic": "Faqe interneti",
        "work": "intimo-bruna",
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Një faqe për një dyqan të brendshmesh",
        "h1": "Këtu arka është gjëja e gabuar për t'u ndërtuar.",
        "summary": "Masa është e pasigurt dhe blerja është private. Të dyja e "
                   "shtyjnë klienten të pyesë në vend që të klikojë.",
        "standfirst": "Një dyqan mund të shpenzojë gjithçka për një arkë që "
                      "s'e përdor njeri, sepse pyetjen që ka klientja nuk ia "
                      "zgjidh dot një buton.",
        "description": "Klientet e të brendshmeve shkruajnë në vend që të "
                       "përdorin arkën, sepse për masën duhet një njeri. Si "
                       "ndërtoi një dyqan në Durrës mbi zakonin që kishin.",
        "og_desc": "Për masën duhet një njeri. Prandaj arka mbetet bosh.",

        "body": [
            ("Përgjigjja e shkurtër", [
                "<p>Të brendshmet blihen me 2 dyshime ngjitur: a do të më "
                "vijnë, dhe kush e sheh që i bleva. Një arkë nuk i përgjigjet "
                "asnjërës, dhe prandaj kaq shumë prej tyre rrinë pa u "
                "përdorur.</p>",
                "<p>Dyqanet që këtu shesin vërtet online, shesin brenda një "
                "mesazhi.</p>",
            ]),
            ("Masa është pyetje, jo listë me zgjedhje", [
                "<p>Masat ndryshojnë nga marka në markë dhe shumica e "
                "klienteve të vetën e dinë vetëm përafërsisht. Përballë një "
                "liste dhe pa njeri për të pyetur, klientja e kujdesshme e "
                "mbyll faqen në vend që të rrezikojë.</p>",
                "<p>E njëjta kliente ia bën pyetjen shitëses pa problem. Nuk "
                "të vjen turp të pyesësh kur ka dikë që përgjigjet.</p>",
            ]),
            ("Privatësia e ndërron vendin ku njerëzit pranojnë të blejnë", [
                "<p>Një bisedë duket private siç s'do të dukej kurrë një "
                "formular me kartë, dhe në një qytet të vogël kjo peshon më "
                "shumë se gjetkë. Diskrecioni është pjesë e asaj që "
                "shitet.</p>",
            ]),
            ("Ndërto mbi zakonin që e kanë tashmë", [
                "<p>Te <a href=\"/work/intimo-bruna/\">Intimo Bruna</a> "
                "klientet shkruanin tashmë në vend që të plotësonin formularë, "
                "prandaj t'i çoje te një arkë do të thoshte të projektoje për "
                "një zakon që nuk e kanë.</p>",
                "<p>Çdo faqe produkti kalon te WhatsApp me artikullin e "
                "shkruar që në mesazh, që zonja të mos pyesë se cilin. Malli "
                "dhe çmimet mbahen të freskëta nga telefoni.</p>",
            ]),
            ("Çfarë ka kjo të bëjë me dyqanet e tjera", [
                "<p>Mësimi nuk ka të bëjë me të brendshmet. Ka të bëjë me të "
                "parit se si blejnë tashmë klientët e tu dhe me ndërtimin e "
                "asaj, në vend që të blesh arkën që ta shesin të gjithë sepse "
                "e kanë të gjitha dyqanet e tjera.</p>",
            ]),
            ("Çfarë tjetër i duhet një dyqani të brendshmesh", [
                "<p><a href=\"/seo/\">SEO</a> për pyetjet që klientët i bëjnë "
                "me turp në banak: si del një masë, si merren masat, si "
                "ndryshojnë 2 modele. Një faqe që u përgjigjet lexohet natën "
                "vonë, në telefon, pa njeri pranë.</p>",
                "<p>Një <a href=\"/prices/\">CRM i thjeshtë</a> me kush ka "
                "kërkuar cilën masë, që kush pret një masë të rikthehet në "
                "dyqan ta mësojë i pari. Një <a href=\"/prices/\">logo</a> aq e "
                "qetë sa të shkojë mbi qesen me të cilën del klienti nga "
                "dyqani.</p>",
            ]),
        ],
        "payoff": "Na thuaj si të mbërritën vërtet 10 porositë e fundit, dhe "
                  "ta themi nëse një arkë do të të kishte ndihmuar.",
        "faq": [
            ("A nuk rrezikon një faqe të jetë shumë e ftohtë për atë që "
             "shes?",
             "Mund të jetë, nëse ndërtohet si supermarket. Këtu shet "
             "biseda, ndaj detyra e faqes është ta sjellë dikë "
             "mjaftueshëm afër sa ta nisë: masat, si rri, çfarë mban, "
             "dhe një mënyrë e thjeshtë për të pyetur. Jo një arkë për "
             "diçka që askush nuk e blen pa pyetur më parë."),
            ("A duhet t'i tregoj çmimet?",
             "Ndihmon më shumë nga sa të kushton. Kush ikën për një çmim "
             "nuk do të kishte blerë, dhe edhe kush nuk e gjen shpesh "
             "ikën njësoj. Nëse gama është e gjerë, mjafton një "
             "interval."),
            ("A mund të pyesin klientët privatisht?",
             "Kjo është pjesa që ka rëndësi. WhatsApp ose një formular i "
             "shkurtër, të cilit i përgjigjesh ti, këtu vlen më shumë se "
             "çdo veçori e zgjuar. Pyetjet se si rri janë private dhe në "
             "publik nuk i bën askush."),
            ("Po diskrecioni?",
             "Thuaj si e bën. Nëse paketimi është pa shenja, shkruaje në "
             "faqe. Është pyetja që njerëzit kanë turp ta bëjnë, dhe t'i "
             "përgjigjesh para se të bëhet është gati gjithë zanati."),
            ("Çfarë e përcakton çmimin?",
             "Sa pjesë e gamës shkon online, nëse arkëton, dhe sa gjuhë. "
             "Një faqe që tregon çfarë mban dhe hap një bisedë është e "
             "vogël. Një dyqan i plotë me masa, gjendje dhe arkë është "
             "punë më e madhe."),
        ],
        "related": [("/web-design/", "Faqe interneti"),
                    ("/meta-ads/", "Meta ads")],
    },

    # ==================================================== INDUSTRY: HEATING ===
    {
        "slug": "heating-and-cooling-trades",
        "src": "4d58cd36",
        "ask": ("instalues kondicionerësh", "Durrës"),
        "date": "2026-08-14",
        "updated": "2026-12-04",
        "topic": "Kërkim lokal",
        "work": "pro-affy",
        "service": ("/seo/", "SEO dhe kërkim lokal"),

        "title": "SEO për instalues ngrohjeje në Durrës",
        "h1": "Java jote më e ngarkuar vendos pjesën më të madhe të vitit.",
        "summary": "Ngrohja kërkohet brenda pak ditësh të ftohta, nga telefoni, "
                   "në një orë që nuk e planifikon njeri.",
        "standfirst": "Profilin nuk e ndërton dot gjatë të ftohtit. Atëherë "
                      "kërkimet po ndodhin tashmë dhe përgjigjja është ajo që "
                      "Google ka në dorë.",
        "description": "Puna e ngrohjes vjen e gjitha brenda pak ditësh dhe "
                       "kërkimi bëhet nga telefoni, vonë. Pse puna duhet bërë "
                       "muaj para se të vijë i ftohti.",
        "og_desc": "Puna vjen brenda pak ditësh. Profili duhet të ekzistojë "
                   "para tyre.",

        "body": [
            ("Përgjigjja e shkurtër", [
                "<p>Puna e ngrohjes nuk vjen njëtrajtësisht. Vjen javën e parë "
                "vërtet të ftohtë, e gjitha përnjëherë, nga njerëz që javën e "
                "shkuar nuk po të mendonin fare.</p>",
                "<p>Gjithçka që vendos nëse të gjejnë duhej të ishte gati para "
                "se ajo javë të niste.</p>",
            ]),
            ("Kërkimi ndodh në një orë të keqe dhe në një ekran të vogël", [
                "<p>Kaldaja prishet në mbrëmje. Kërkimi shkruhet nga telefoni, "
                "në një shtëpi të ftohtë, nga dikush që faqen e dytë të "
                "rezultateve nuk do ta hapë.</p>",
                "<p>Ajo që i del është një hartë me pak firma sipër. Të jesh "
                "një nga ato të paktat është punë tjetër nga të kesh faqe të "
                "bukur, dhe vendoset javë më parë.</p>",
            ]),
            ("Pse gjatë të ftohtit është vonë për të nisur", [
                "<p>Një profil i marrë dhe i plotësuar javën e pikut garon me "
                "profile që mbledhin vlerësime që nga qershori. Kërkimi nuk e "
                "shpërblen firmën që u shfaq bashkë me punën.</p>",
                "<p>Muajt bosh janë ata ku kjo kushton pak. Janë edhe ata ku "
                "nuk ka qejf ta bëjë njeri.</p>",
            ]),
            ("Të gjendesh dhe të kapesh janë 2 prishje të ndryshme", [
                "<p>Një firmë mund ta fitojë kërkimin dhe prapë ta humbasë "
                "punën se nuk përgjigjet, që është argumenti i "
                "<a href=\"/work/pro-affy/\">faqes së ProAffy</a> dhe i "
                "<a href=\"/blog/whoever-answers-first/\">një shkrimi më "
                "vete</a>.</p>",
                "<p>Prishen veç e veç dhe rregullohen veç e veç. Të jesh i "
                "kapshëm nuk vlen asgjë nëse nuk ishe mes 3 firmave në listë, "
                "dhe të jesh në listë nuk vlen nëse telefoni bie bosh.</p>",
            ]),
            ("Çfarë të bësh në stinën e qetë", [
                "<p>Merr profilin, rregullo zonat që mbulon dhe orarin, dhe "
                "kërko një vlerësim nga klientët e dimrit të shkuar sa i kanë "
                "ende mend. Asgjë nga këto nuk kushton, dhe të gjitha duan "
                "kohë që të numërojnë.</p>",
            ]),
            ("Çfarë tjetër i duhet një firme ngrohjeje dhe ftohjeje", [
                "<p><a href=\"/seo/\">SEO çdo muaj</a> gjatë muajve të qetë, që "
                "faqet të jenë gati para javës së parë të ftohtë. Një <a "
                "href=\"/prices/\">logo</a> që lexohet në anën e furgonit nga "
                "trotuari përballë.</p>",
                "<p>Një kujtesë për çdo klient kur i vjen radha servisit "
                "vjetor, e dërguar nga një <a href=\"/prices/\">automatizim</a> "
                "e jo sipas mendjes. Manualet e kondicionerëve dhe kaldajave që "
                "vendos, <a href=\"/prices/\">në shqip</a> me skemat e "
                "ruajtura, për t'ia lënë klientit pas punës.</p>",
            ]),
        ],
        "payoff": "Na thuaj cili është muaji yt më i qetë, dhe ta themi çfarë "
                  "ia vlen ta kesh mbaruar para se të vijë i ftohti.",
        "faq": [
            ("Puna ime është sezonale. A ia vlen të paguaj gjithë vitin?",
             "Puna është sezonale, kërkimet jo, dhe renditja do muaj të "
             "vijë. Nëse nis në nëntor, dimrin e ke humbur. Arsyeja për "
             "ta ndërtuar në muajt e qetë është që ditën e parë të "
             "ftohtë të jetë tashmë aty."),
            ("Më marrin në telefon në njëmbëdhjetë të natës. Si më "
             "gjejnë atëherë?",
             "Nga skeda në hartë, me telefon, nga shtrati. Ndaj oraret e "
             "tua duhet të thonë çfarë bën vërtet jashtë orarit, dhe "
             "numri duhet të jetë me një prekje. Gati gjithë puna "
             "urgjente shkon tek ai që gjendet, jo tek ai që është më i "
             "mirë."),
            ("Punoj me një furgon. A më duhet vërtet një faqe?",
             "Të duhet më shumë skeda, dhe një skedë pa vitrinë prapë "
             "mund të mbulojë një zonë. Një faqe e vogël e paguan veten "
             "duke thënë cilat punë merr dhe cilat jo, gjë që të kursen "
             "telefonatat që nuk i doje."),
            ("A duhet t'i rendis markat që servisoj?",
             "Po, me emër, sepse pajisja në shtëpinë e dikujt ka një "
             "emër sipër dhe ai është ajo që do të shkruajë. Vetëm ato "
             "që servison vërtet."),
            ("Çfarë e përcakton çmimin?",
             "Sa zona mbulon, sa shërbime rendit, dhe nëse të duhet më "
             "shumë se një gjuhë. Të bësh një furgon të gjendet në një "
             "qytet është punë e vogël."),
        ],
        "related": [("/seo/", "SEO dhe kërkim lokal"),
                    ("/meta-ads/", "Meta ads")],
    },
    # ================================================ INDUSTRY: RESTAURANTS ===
    {
        "slug": "restaurants-and-cafes",
        "src": "bce12df1",
        "ask": ("restorant", "Durrës"),
        "date": "2026-08-14",
        "updated": "2026-12-04",
        "topic": "Kërkim lokal",
        "work": None,
        "service": ("/seo/", "SEO dhe kërkim lokal"),

        "title": "SEO për restorante: menuja që Google lexon",
        "h1": "Menuja jote është fotografi, prandaj s'e kërkon dot njeri.",
        "summary": "Një menu e ruajtur si fotografi është e padukshme për "
                   "Google dhe për çdo asistent që dikush e pyet ku të hajë.",
        "standfirst": "Gjella për të cilën të njohin është shkruar diku ku "
                      "asnjë makinë s'e lexon dot, që është njësoj sikur të "
                      "mos e kishe shkruar fare.",
        "description": "Shumica e menuve të restoranteve janë fotografi ose "
                       "PDF, prandaj asnjë motor kërkimi nuk lexon dot as një "
                       "gjellë të vetme. Sa të kushton, dhe çfarë të bësh.",
        "og_desc": "Një menu e ruajtur si fotografi është e padukshme për "
                   "gjithçka që bën kërkimin.",

        "body": [
            ("Përgjigjja e shkurtër", [
                "<p>Ai që ka uri shkruan një gjellë, jo një restorant. Nëse "
                "menuja jote është fotografi ose PDF, ato fjalë për kërkimin "
                "nuk ekzistojnë, dhe as ti nuk ekziston.</p>",
                "<p>Një menu e shkruar si tekst në një faqe është gjëja më e "
                "lirë e kësaj liste dhe pothuajse nuk e bën njeri.</p>",
            ]),
            ("Si zgjidhet vërtet ku të hahet", [
                "<p>Vendoset nga telefoni, zakonisht brenda pak minutash, "
                "shpesh duke ecur. Ajo që shihet është harta: fotografitë, "
                "orari, sa larg është dhe çfarë kanë thënë të tjerët.</p>",
                "<p>Faqja rrallë është ajo që vendos. Vendos profili, dhe "
                "profili është falas.</p>",
            ]),
            ("Pse një foto e menusë të kushton", [
                "<p>Motori i kërkimit lexon tekst. Fotografia e një menuje nuk "
                "ka tekst brenda, ka vetëm pika ngjyre të vendosura sa për t'i "
                "ngjarë. Kështu çdo gjellë për të cilën të njohin është e "
                "padukshme, dhe ai kërkim i shkon atij që të vetën e "
                "shkroi.</p>",
                "<p>Një asistent të cilit i kërkon një vend për një gjellë të "
                "caktuar e ka të njëjtin hall, për të njëjtën arsye.</p>",
            ]),
            ("Fotografitë punojnë më shumë se dizajni", [
                "<p>Njerëzit shohin fotot e ushqimit dhe të sallës para se të "
                "lexojnë një fjalë. Fotografitë e bëra te lokali yt, me dritë "
                "dite, bëjnë më shumë se çdo pamje e blerë, sepse klienti e "
                "dallon ndryshimin dhe po kontrollon nëse vendi është i "
                "vërtetë.</p>",
            ]),
            ("Çfarë të bësh këtë javë", [
                "<p>Shkruaje menunë si tekst në një faqe, me çmimet, dhe mbaje "
                "po deshe edhe variantin e bukur. Plotëso orarin, përfshirë atë "
                "që ndryshon në verë. Vër fotografi nga kuzhina jote.</p>",
                "<p>Asnjëra nga këto nuk është projekt, dhe të gjitha janë "
                "pjesa që lexohet.</p>",
            ]),
            ("Çfarë tjetër i duhet një restoranti", [
                "<p>Menuja <a href=\"/prices/\">në italisht dhe anglisht</a> "
                "pranë shqipes, e faqosur si origjinali, për turistët e verës "
                "që përndryshe porosisin me gisht. <a href=\"/meta-ads/\">Meta "
                "ads</a> brenda disa kilometrave, në orët kur njerëzit vendosin "
                "ku do hanë.</p>",
                "<p><a href=\"/geo/\">Kërkimi me AI</a>, sepse disa udhëtarë "
                "tani e pyesin ChatGPT ku të hanë, dhe përgjigjja ndërtohet nga "
                "ajo që është shkruar për çdo lokal. Një <a "
                "href=\"/prices/\">logo</a> që funksionon mbi tabelë, në menu "
                "dhe në faturë.</p>",
            ]),
        ],
        "payoff": "Na dërgo menunë ashtu si e gjen klienti, dhe ta themi cilat "
                  "gjellë janë të padukshme.",
        "faq": [
            ("A më duhet një faqe interneti nëse kam Instagram dhe "
             "skedën e Google?",
             "Për shumë lokale skeda bën pothuajse gjithë punën. Ajo që "
             "nuk mund të bëjë është të mbajë një menu që kërkimi di ta "
             "lexojë, ose një faqe për pjatën për të cilën të njohin. "
             "Nis nga skeda, shto menunë si tekst, dhe vetëm pastaj "
             "mendo për pjesën tjetër."),
            ("Menuja ndryshon çdo javë. A duhet ta rishkruaj faqen çdo "
             "herë?",
             "Jo. Është ndërtuar që pjatat dhe çmimet t'i ndryshosh "
             "vetë, nga telefoni, si të ndryshoje një shënim. E bëjmë ne "
             "nëse preferon, por një menu që varet nga dikush tjetër "
             "është një menu që vjetërohet."),
            ("Nuk përballoj dot një fotograf. A është problem?",
             "Më pak nga sa mendon. Fotot e bëra në kuzhinën tënde me "
             "dritë dite ia kalojnë atyre të blera, sepse klienti po "
             "kontrollon nëse vendi është i vërtetë. Mjafton një telefon "
             "i këtyre viteve pranë një dritareje. Një pjatë në errësirë "
             "nën një llambë të verdhë jo."),
            ("A e mbulon këtë të qenit në një aplikacion dërgesash?",
             "Mbulon dërgesat. Nuk të vendos në hartë kur dikush këtu "
             "afër kërkon atë pjatë, dhe aplikacioni e mban klientin në "
             "vend që të ta japë ty. Trajtoje si një raft më shumë, jo "
             "si praninë tënde."),
            ("Çfarë e përcakton çmimin?",
             "Sa e gjatë është menuja, në sa gjuhë duhet, dhe nëse fotot "
             "ekzistojnë tashmë. Një menu njëfaqëshe në një gjuhë është "
             "punë e vogël. Njëqind pjata në tre gjuhë me një formular "
             "rezervimi jo. Ta themi para se të pranosh asgjë."),
        ],
        "related": [("/seo/", "SEO dhe kërkim lokal"),
                    ("/web-design/", "Faqe interneti")],
    },

    # ===================================================== INDUSTRY: HOTELS ===
    {
        "slug": "hotels-and-guesthouses",
        "src": "d37565a7",
        "ask": ("hotel", "Durrës"),
        "date": "2026-08-14",
        "updated": "2026-12-04",
        "topic": "Kërkimi me AI",
        "work": "vila-flamuri",
        "service": ("/geo/", "Kërkimi me AI"),

        "title": "Kërkimi me AI për hotele në Durrës",
        "h1": "I njëjti mysafir të kushton më pak nëse vjen drejtpërdrejt.",
        "summary": "Për hotelet kërkimi është derë më e ngushtë se dikur, dhe "
                   "dikush tjetër po ta faturon mysafirin që kalon nga e tija.",
        "standfirst": "Çdo rezervim që vjen nga një agjenci është i njëjti "
                      "mysafir në të njëjtën dhomë, me një pjesë të çmimit që "
                      "ikën gjetkë.",
        "description": "Më pak udhëtarë nisin të kërkojnë hotel nga një motor "
                       "kërkimi sesa një vit më parë, dhe më shumë nisin nga "
                       "një agjenci. Çfarë do të thotë për një bujtinë të "
                       "vogël.",
        "og_desc": "I njëjti mysafir, e njëjta dhomë, pa një komision që nuk "
                   "duhej ta paguaje.",

        "body": [
            ("Përgjigjja e shkurtër", [
                "<p>Një bujtinë ka 2 mënyra për t'u gjetur: dikush kërkon, ose "
                "një agjenci ia shfaq atij dhe mban një pjesë të çmimit. E "
                "dyta është më e lehtë dhe nuk është falas.</p>",
                "<p>Të gjendesh vetë është mënyra si e mban ndryshimin te "
                "rezervimet që do të kishin ardhur gjithsesi.</p>",
            ]),
            ("Dera ka lëvizur", [
                "<p><a href=\"https://www.siteminder.com/changing-traveller-report/\" target=\"_blank\" rel=\"noopener\">Changing Traveller Report 2026</a> i SiteMinder "
                "gjeti se pjesa e udhëtarëve që nis kërkimin e një qëndrimi "
                "nga një motor kërkimi ra në 21%, nga 36% një vit më parë, "
                "ndërsa ata që nisin nga një agjenci u ngjitën në 26%.</p>",
                "<p>I njëjti raport i vë në 4% ata që nisin nga një asistent, "
                "nga 1,1% më parë. Është pak, dhe u katërfishua brenda një viti, "
                "dhe kanë rëndësi të dyja gjysmat e kësaj fjalie.</p>",
            ]),
            ("Agjencitë nuk janë armiku dhe nuk janë falas", [
                "<p>Një agjenci të vë përpara dikujt që nuk e ka dëgjuar kurrë "
                "emrin e qytetit tënd. Kjo ia vlen të paguhet, dhe për një "
                "bujtinë të re shpesh është e vetmja mënyrë për të mbushur "
                "sezonin e parë.</p>",
                "<p>Ajo që nuk ia vlen është ta paguash atë pjesë për një "
                "mysafir që e dinte emrin tënd dhe shkoi të të kërkonte. Ato "
                "rezervime janë arsyeja pse ekzistojnë një faqe dhe një "
                "profil.</p>",
            ]),
            ("Mysafiri që të kontrollon para se të rezervojë", [
                "<p>I njëjti raport gjeti se 18% e udhëtarëve që nisin nga një "
                "agjenci pastaj rezervojnë drejtpërdrejt me hotelin, një pjesë "
                "që u rrit me 3,3 pikë përqindjeje brenda vitit.</p>",
                "<p>Ai njeri është bindur tashmë. Po kërkon faqen tënde për të "
                "parë nëse vendi është i vërtetë dhe nëse rezervimi i "
                "drejtpërdrejtë është më i thjeshtë. Nëse nuk gjen asgjë, "
                "kthehet dhe rezervon në mënyrën e shtrenjtë.</p>",
            ]),
            ("Çfarë duhet të ketë një vend i vogël", [
                "<p>Fotografi të vërteta të dhomave të vërteta, çmimin, dhe "
                "një mënyrë për të rezervuar a për të pyetur që nuk kërkon "
                "llogari. Pastaj profilin në hartë, të plotësuar si duhet, "
                "sepse një mysafir në mes të rrugës me valixhe kërkon në hartë "
                "dhe askund tjetër.</p>",
            ]),
            ("Çfarë tjetër i duhet një hoteli të vogël", [
                "<p><a href=\"/meta-ads/\">Meta ads</a> para sezonit, drejt "
                "qyteteve nga erdhën mysafirët e vitit të kaluar. Një <a "
                "href=\"/prices/\">logo</a> për tabelën buzë rrugës, varësen e "
                "çelësit dhe konfirmimin e rezervimit.</p>",
                "<p>Informacioni për dhomat, rregullat e shtëpisë dhe menuja e "
                "mëngjesit <a href=\"/prices/\">në italisht, anglisht dhe "
                "shqip</a>, të faqosura siç janë sot. <a href=\"/seo/\">SEO çdo "
                "muaj</a> mes sezoneve, që skeda në hartë dhe faqet e dhomave "
                "të jenë të përditësuara kur fillon kërkimi.</p>",
            ]),
        ],
        "payoff": "Na thuaj afërsisht sa nga rezervimet e tua vijnë përmes një "
                  "agjencie, dhe ta themi për cilat po paguaje dy herë.",
        "faq": [
            ("Portalet e rezervimeve tashmë më sjellin mysafirë. Pse ta "
             "bëj këtë?",
             "Sepse nga secili marrin një pjesë, dhe një mysafir që të "
             "gjen drejtpërdrejt vlen më shumë dhe kthehet te ti në vend "
             "se tek ata. Mbaji portalet. Këtu flitet për mysafirët që "
             "pyesin diku tjetër më parë."),
            ("Çfarë do të thotë vërtet të përmendesh nga një AI?",
             "Dikush i kërkon një asistenti një bujtinë pranë detit me "
             "parkim dhe asistenti përgjigjet me dy a tre emra. Nëse je "
             "mes tyre varet nga ajo që ekziston për ty në një tekst që "
             "një makinë di ta lexojë, dhe nga kush e thotë përveç teje. "
             "Jo nga dizajni yt."),
            ("A më duhet sistem rezervimi i imi?",
             "Jo për të nisur. Një formular dhe një përgjigje e shpejtë "
             "ia kalojnë një motori rezervimesh që nuk mbaron kurrë së "
             "konfiguruari. E shton kur rezervimet e drejtpërdrejta e "
             "justifikojnë."),
            ("Vlerësimet e mia janë të gjitha te portalet. A ka rëndësi "
             "faqja ime?",
             "Vlerësimet mbeten aty ku janë, dhe kjo është në rregull. "
             "Faqja jote është ajo që një asistent lexon për të ditur "
             "çfarë je, ku je dhe çfarë ofron. Portalet të përshkruajnë "
             "me fjalët e tyre. Kjo është ajo me fjalët e tua."),
            ("Çfarë e përcakton çmimin?",
             "Sa dhoma përshkruan, nëse do rezervim të drejtpërdrejtë, "
             "dhe sa gjuhë, që për një bujtinë në këtë bregdet zakonisht "
             "do të thotë të paktën tre."),
        ],
        "related": [("/geo/", "Kërkimi me AI"),
                    ("/web-design/", "Faqe interneti")],
    },

    # ================================================ INDUSTRY: HAIRDRESSERS ===
    {
        "slug": "hairdressers-and-salons",
        "src": "cb286e13",
        "ask": ("parukeri", "Durrës"),
        "date": "2026-08-14",
        "updated": "2026-12-04",
        "topic": "Faqe interneti",
        "work": None,
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Faqe për një parukeri në Durrës",
        "h1": "Të gjendesh është gjysma e lehtë. T'i kthesh është zanati.",
        "summary": "Një parukeri nuk ka hall trafiku. Ka një boshllëk mes një "
                   "vizite dhe tjetrës, dhe kjo është punë tjetër për t'u "
                   "rregulluar.",
        "standfirst": "Një kliente që kthehet çdo 6 javë vlen më shumë se 10 "
                      "që erdhën një herë, dhe gati të gjitha këshillat që të "
                      "shesin flasin për të 10-at.",
        "description": "Pse numri i vërtetë i një parukerie është vizita e "
                       "kthimit dhe jo klientet e reja, dhe çfarë ndryshon kjo "
                       "te faqja dhe te aplikacioni i rezervimeve.",
        "og_desc": "Një kliente që kthehet çdo 6 javë i mund 10 që erdhën një "
                   "herë.",

        "body": [
            ("Përgjigjja e shkurtër", [
                "<p>Një parukeri është biznes kthimi i veshur si dyqan. Paratë "
                "janë te dikush që kthehet 8 herë në vit, jo te takimi i "
                "parë.</p>",
                "<p>Prandaj pyetja nuk është si të gjendesh. Është çfarë ndodh "
                "në 6 javët pasi një kliente ulet në karrigen tënde.</p>",
            ]),
            ("Vizita e parë është kërkim dhe të tjerat jo", [
                "<p>Kush është e re shikon hartën, fotografitë dhe vlerësimet, "
                "dhe rezervon te ai që duket i zoti dhe është afër. Ai është "
                "hall kërkimi dhe ia vlen të zgjidhet një herë.</p>",
                "<p>Të gjithë pas saj rezervojnë një njeri të cilit i besojnë "
                "tashmë. Asnjë punë kërkimi nuk e prek atë gjysmë.</p>",
            ]),
            ("Aplikacioni të prezanton një kliente dhe vazhdon ta prezantojë", [
                "<p>Aplikacionet e tregut të sjellin dikë që kërkonte një "
                "parukeri dhe jo ty, dhe mbajnë një pjesë të asaj prezantimi. "
                "Për një kliente vërtet të re kjo mund të jetë shkëmbim i "
                "drejtë.</p>",
                "<p>Pushon së qeni i drejtë kur një kliente e rregullt nis të "
                "rezervojë nga aplikacioni sepse është e vetmja mënyrë që "
                "ofron. Tani po paguan prezantim për dikë që vjen prej një "
                "viti.</p>",
            ]),
            ("Çfarë do të thotë vërtet ta kesh ti rezervimin", [
                "<p>Një mënyrë për të rezervuar te faqja jote, dhe një profil "
                "që e lë dikë të rezervojë a të telefonojë pa aplikacion në "
                "mes. Asnjëra s'ka pse të jetë e zgjuar. Të dyja duhet të jenë "
                "të tuat.</p>",
                "<p>Prova është e thjeshtë: po të mbyllej aplikacioni nesër, a "
                "do ta kishe ende numrin e zonjës që vjen çdo muaj.</p>",
            ]),
            ("Fotografitë janë portofoli", [
                "<p>Flokët janë i vetmi zanat ku puna është vetë reklama. "
                "Fotografitë e asaj që ke bërë, mbi kliente të vërteta që kanë "
                "pranuar, bëjnë më shumë se çdo fjalë në faqe. Është edhe ajo "
                "që shfletohet para se dikush të vendosë të të besojë "
                "kokën.</p>",
            ]),
            ("Çfarë tjetër i duhet një salloni", [
                "<p>Një mesazh për çdo klient kur mbushen 6 javët e zakonshme, "
                "i dërguar nga një <a href=\"/prices/\">automatizim</a> nga "
                "lista jote e jo nga një aplikacion që u tregon edhe sallone të "
                "tjera. <a href=\"/meta-ads/\">Meta ads</a> të bëra me fotot e "
                "punës tënde, që u shfaqen njerëzve aty pranë.</p>",
                "<p>Një <a href=\"/prices/\">logo</a> që lexohet mbi një kartë "
                "takimi, në pasqyrë dhe si foto profili. Një <a "
                "href=\"/prices/\">listë çmimesh</a> e shtypur për banakun, e "
                "njëjtë me atë në faqe dhe e faqosur me logon.</p>",
            ]),
        ],
        "payoff": "Na thuaj si rezervon sot një kliente e rregullt, dhe ta "
                  "themi sa po të kushton ajo mënyrë.",
        "faq": [
            ("Klientet e mia rezervojnë sërish në karrige. Çfarë do të "
             "më jepte një faqe?",
             "Atyre asgjë. Është për ata që u zhvendosën këtu muajin e "
             "kaluar dhe po kërkojnë dikë. Nëse karrigia është plot, "
             "shpenzoji paratë diku tjetër. Nëse të martën ke boshllëqe, "
             "kjo është ajo që i mbush."),
            ("A më duhet rezervimi online?",
             "Vetëm nëse do ta mbash të përditësuar. Një faqe që tregon "
             "orare që i ke mbushur tashmë të kushton më shumë se të mos "
             "e kesh fare. Shumë salone punojnë më mirë me një mesazh "
             "dhe një përgjigje të shpejtë."),
            ("A duhet t'i tregoj çmimet?",
             "Një listë çmimesh ndal pyetjen së cilës i përgjigjesh "
             "njëzet herë në javë, dhe heq nga mesi atë që do të "
             "mërzitej te arka. Aty ku puna ndryshon, një interval është "
             "në rregull."),
            ("Gjithë puna ime është në Instagram. A mund ta tregojë "
             "faqja?",
             "Jo duke e tërhequr drejtpërdrejt. Kjo faqe nuk ngarkon "
             "asgjë nga askush tjetër, dhe kjo është pjesë e arsyes pse "
             "është e shpejtë, dhe një feed i integruar prishet ditën që "
             "platforma ndryshon diçka. Fotot e tua më të mira kopjohen "
             "në faqe dhe rrinë aty."),
            ("Çfarë e përcakton çmimin?",
             "Sa shërbime rendit, nëse do rezervimin, dhe sa gjuhë. Një "
             "listë çmimesh, fotot dhe një hartë janë punë e vogël."),
        ],
        "related": [("/web-design/", "Faqe interneti"),
                    ("/seo/", "SEO dhe kërkim lokal")],
    },
    # ==================================================== INDUSTRY: DENTISTS ===
    {
        "slug": "dentists-and-clinics",
        "src": "6ab3eed2",
        "ask": ("dentist", "Durrës"),
        "date": "2026-08-14",
        "updated": "2026-12-04",
        "topic": "Faqe interneti",
        "work": None,
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Faqe për një klinikë dentare në Durrës",
        "h1": "Dikush ua dha emrin tënd. Faqja vendos se çfarë ndodh më pas.",
        "summary": "Dentisti zgjidhet me fjalën e dikujt shumë më shpesh sesa "
                   "me një kërkim, dhe kjo ndryshon se për çfarë shërben "
                   "faqja.",
        "standfirst": "Faqja nuk po bind një të panjohur. Po vërteton atë që "
                      "një shok e ka thënë tashmë, para dikujt që po "
                      "kontrollon.",
        "description": "Pacientët e zgjedhin dentistin me rekomandim shumë më "
                       "shpesh sesa me kërkim. Pse kjo e bën faqen një "
                       "vërtetim dhe jo një reklamë.",
        "og_desc": "Një shok ua dha emrin tënd. Faqes i mbetet vetëm të "
                   "provojë se shoku kishte të drejtë.",

        "body": [
            ("Përgjigjja e shkurtër", [
                "<p>Dentisti nuk kërkohet si kërkohet një restorant. I pyesin "
                "dikujt që i besojnë, marrin një emër, dhe pastaj atë emër "
                "shkojnë e kontrollojnë.</p>",
                "<p>Prandaj faqja nuk ka për të fituar një debat. Ka për t'i "
                "qëndruar një kontrolli.</p>",
            ]),
            ("Çfarë gjeti vërtet studimi", [
                "<p>Një studim me 466 pacientë në 3 qytete gjermane, botuar te "
                "<a href=\"https://pmc.ncbi.nlm.nih.gov/articles/PMC9324363/\" target=\"_blank\" rel=\"noopener\">International Journal of Environmental Research and Public Health</a>, "
                "i pyeti si kishin dëgjuar për dentistin e tyre. 65,6% thanë "
                "një rekomandim. 7,3% thanë internetin.</p>",
                "<p>Është një vend i vetëm dhe intervistat janë të vitit 2012 "
                "dhe 2013, prandaj merre si formë dhe jo si matje të Durrësit "
                "sot. Forma është pjesa e dobishme, dhe atje ku është pyetur "
                "që atëherë nuk është përmbysur.</p>",
            ]),
            ("Të kontrollohesh është punë tjetër nga të gjendesh", [
                "<p>Ai që mori emrin tënd e shkruan drejtpërdrejt. Kërkon një "
                "adresë, një fotografi të vendit, orarin dhe një shenjë që aty "
                "brenda punon një njeri i vërtetë.</p>",
                "<p>Nëse nuk del asgjë, rekomandimi dobësohet në heshtje. Jo "
                "se dyshojnë te shoku, por sepse një klinikë pa gjurmë duket "
                "si një klinikë që mund të ketë mbyllur.</p>",
            ]),
            ("Çfarë të vësh në faqe, me radhë", [
                "<p>Emrin e dentistit dhe një fotografi të tij. Adresën me një "
                "hartë. Orarin. Çfarë kuron vërtet, me fjalët që do të "
                "përdorte një pacient dhe jo me ato klinike.</p>",
                "<p>Çmimet janë zgjedhje dhe jo detyrim, dhe si të vendosësh, "
                "të mos thuash asgjë është varianti që të kushton pacientin e "
                "pasigurt.</p>",
            ]),
            ("Ku e vlen ende kërkimi", [
                "<p>Dy raste. Urgjenca, ku ai që ka dhimbje kërkon dhe merr "
                "atë që e pret. Dhe ai që sapo ka ardhur në qytet e nuk njeh "
                "njeri, që në një qytet me kaq lëvizje nuk është grup i "
                "vogël.</p>",
                "<p>Të dy gjenden në hartë dhe jo përmes faqes, që e bën "
                "profilin gjysmën më të lirë të kësaj pune.</p>",
            ]),
            ("Çfarë tjetër i duhet një klinike", [
                "<p>Fletët e trajtimeve dhe të kujdesit pas tyre <a "
                "href=\"/prices/\">në italisht dhe anglisht</a>, të faqosura si "
                "origjinalet, për pacientët që udhëtojnë për t'u kuruar. <a "
                "href=\"/geo/\">Kërkimi me AI</a>, sepse disa nga këta pacientë "
                "e pyesin ChatGPT për një klinikë para se të pyesin dikë që "
                "njohin.</p>",
                "<p>Një <a href=\"/prices/\">CRM i thjeshtë</a> në telefonin e "
                "recepsionit, çdo kërkesë me hapin e radhës dhe një kujtesë, që "
                "një ofertë e kërkuar në mars të mos harrohet deri në maj. Një "
                "<a href=\"/prices/\">logo</a> aq e qetë sa për sallën e "
                "pritjes dhe kartën e takimit.</p>",
            ]),
        ],
        "payoff": "Kërkoje klinikën tënde si do ta kërkonte një pacient, me "
                  "emrin që do t'i kishte dhënë një shok, dhe na thuaj çfarë "
                  "gjete.",
        "faq": [
            ("Gati të gjithë pacientët e mi vijnë me rekomandim. Çfarë "
             "ndryshon kjo?",
             "E mbështet. Kush e ka marrë emrin tënd prapë të kërkon "
             "para se të telefonojë, dhe ajo që gjen vendos nëse "
             "telefonon. Gjysma e kësaj pune është për njerëz që kanë "
             "dëgjuar tashmë për ty."),
            ("Çfarë mund të them?",
             "Përshkruaj çfarë bën, kush e bën dhe çfarë përfshin. Mos "
             "premto rezultate. Rregullat ndryshojnë dhe versioni i "
             "kujdesshëm lexohet edhe si më i zoti, ndaj kjo nuk të "
             "kushton asgjë."),
            ("A më duhet rezervimi online i takimeve?",
             "Zakonisht jo në fillim. Një numër i qartë, orare të "
             "vërteta dhe një formular që arrin te një njeri e mbulojnë "
             "gati gjithçka. Sistemet e rezervimit dështojnë në klinikat "
             "ku axhenda e vërtetë rri te banaku."),
            ("A kanë rëndësi vlerësimet për një klinikë?",
             "Më shumë se në shumicën e zanateve, sepse vendimi merret "
             "me ankth. Kërkoji në çastin kur dikush thotë se është i "
             "kënaqur. Përgjigju me qetësi dhe publikisht atyre të "
             "këqijave, sepse përgjigjen e lexon pacienti tjetër, jo ai "
             "që u ankua."),
            ("Çfarë e përcakton çmimin?",
             "Sa trajtime përshkruan, sa njerëz prezanton, dhe sa gjuhë. "
             "Një klinikë e vetme me gjashtë trajtime është punë e "
             "vogël."),
        ],
        "related": [("/web-design/", "Faqe interneti"),
                    ("/seo/", "SEO dhe kërkim lokal")],
    },

    # ================================================== INDUSTRY: CAR REPAIR ===
    {
        "slug": "car-repair-and-garages",
        "src": "cabe3d20",
        "ask": ("servis makinash", "Durrës"),
        "date": "2026-08-14",
        "updated": "2026-12-04",
        "topic": "Kërkim lokal",
        "work": None,
        "service": ("/seo/", "SEO dhe kërkim lokal"),

        "title": "SEO për një ofiçinë në Durrës",
        "h1": "Kërkojnë zhurmën që bën makina.",
        "summary": "Shoferi përshkruan një shenjë, jo një shërbim, dhe gjen "
                   "atë ofiçinë që atë shenjë e ka shkruar diku.",
        "standfirst": "Një faqe që thotë riparim makinash i përgjigjet një "
                      "kërkimi që s'e bën njeri. Një faqe për një zhurmë "
                      "kërcitëse i përgjigjet atij që e bëjnë.",
        "description": "Shoferët kërkojnë një zhurmë, një dritë sinjalizuese "
                       "ose një erë, jo një ofiçinë. Çfarë do të thotë kjo për "
                       "mënyrën si gjendet një mekanik.",
        "og_desc": "Nuk shkruajnë mekanik. Shkruajnë zhurmën që bën në "
                   "shpejtësi të ulët.",

        "body": [
            ("Përgjigjja e shkurtër", [
                "<p>Shoferi me një problem nuk e di çfarë është prishur. E di "
                "që bën zhurmë kur kthen, ose që u ndez një dritë, ose që ka "
                "një erë pas një rruge të gjatë.</p>",
                "<p>Kjo është ajo që shkruhet. Ofiçina që ato fjalë i ka "
                "shkruar diku është ajo që del.</p>",
            ]),
            ("Tregu janë makinat e vjetra, dhe vjetërohen edhe më", [
                "<p>Në 2022 makinat në Bashkimin Evropian ishin mesatarisht "
                "12,3 vjeç, nga 10,9 në 2013, sipas "
                "<a href=\"https://www.eea.europa.eu/en/analysis/publications/product-lifespans-monitoring-trends/evolution-of-the-average-passenger-car-age-in-the-eu-between-2013-and-2022\" target=\"_blank\" rel=\"noopener\">shifrave të Agjencisë Evropiane të Mjedisit</a> "
                "marrë nga Eurostat.</p>",
                "<p>Ai është Bashkimi Evropian dhe Shqipëria nuk bën pjesë, "
                "prandaj numri përshkruan fqinjët dhe jo këtë treg. Mbetet e vërtetë gjithsesi: një park makinash që plaket është një zanat "
                "riparimi që rritet, kudo ku është numëruar.</p>",
            ]),
            ("Shkruaj atë që të sjellin vërtet njerëzit", [
                "<p>Për një muaj mbaj shënim si e përshkruajnë klientët "
                "prishjen kur marrin në telefon. Ato fjali, me fjalët e tyre, "
                "janë faqet e tua.</p>",
                "<p>Nuk kushton asgjë, s'ka nevojë për dizajn, dhe është më "
                "afër asaj që shkruan dikush sesa çdo listë shërbimesh që një "
                "ofiçinë do të shkruante për vete.</p>",
            ]),
            ("Kërkimi kur mbetesh në rrugë është kërkim në hartë", [
                "<p>Ai që ka mbetur në anë të rrugës nuk lexon. Do vendin më "
                "të afërt që është hapur dhe një buton që e merr në telefon. "
                "Orari, vendndodhja dhe një numër telefoni e vendosin, dhe të "
                "3 rrinë te profili e jo te faqja.</p>",
            ]),
            ("Në këtë zanat e gjithë vështirësia është besimi", [
                "<p>Çdo shoferi i është ofertuar një punë që dyshon se ishte e "
                "shpikur. Ai dyshim është konkurrenti i vërtetë, jo ofiçina "
                "më poshtë në rrugë.</p>",
                "<p>Fotografitë e punës, një ofertë me shkrim para se të "
                "nisësh, dhe të thuash çfarë nuk do ta bësh vlejnë më shumë se "
                "çdo gjë që një faqe mund të pretendojë për cilësinë.</p>",
            ]),
            ("Çfarë tjetër i duhet një servisi makinash", [
                "<p>Një <a href=\"/systems/\">sistem për punët dhe pjesët</a> "
                "që mban historinë e çdo makine: çfarë u bë, cilat pjesë u "
                "vunë, sa ishte oferta. Një gjurmë e shkruar e tillë është edhe "
                "përgjigja ndaj dyshimit me të cilin jeton ky zanat.</p>",
                "<p>Një kujtesë kur i vjen afati servisit ose kolaudimit të një "
                "klienti, e dërguar nga një <a "
                "href=\"/prices/\">automatizim</a>. <a href=\"/meta-ads/\">Meta "
                "ads</a> para verës për kontrollin e kondicionerit dhe para "
                "dimrit për gomat, dhe një <a href=\"/prices/\">logo</a> për "
                "tabelën mbi derë.</p>",
            ]),
        ],
        "payoff": "Na thuaj 3 ankesat që dëgjon më shpesh në telefon, fjalë "
                  "për fjalë, dhe të tregojmë çfarë po shkruajnë njerëzit.",
        "faq": [
            ("Askush nuk kërkon emrin tim. Atëherë çfarë kërkojnë?",
             "Problemin dhe vendin. Një zhurmë, një dritë e ndezur, një "
             "markë, dhe afër meje. Ato janë faqe që mund t'i fitosh, "
             "dhe gati askush në zanat nuk merret t'i shkruajë."),
            ("A duhet t'i rendis të gjitha markat e makinave që riparoj?",
             "Ato për të cilat punon vërtet, me emër, sepse ajo është "
             "çfarë shkruhet. Një listë me çdo stemë të Evropës nuk bind "
             "askënd dhe të sjell telefonata që duhet t'i refuzosh."),
            ("A më duhet një faqe apo mjafton skeda në hartë?",
             "Skeda e para, gjithmonë. Është falas dhe në telefon rri "
             "sipër gjithçkaje. Faqja është ajo që thotë cilat punë "
             "merr, cilat jo, dhe nëse mund të të lihet makina, dhe në "
             "skedë për këto nuk ka vend."),
            ("A mund të jap oferta online?",
             "Mund të thuash sa kushtojnë zakonisht gjërat dhe çfarë i "
             "ndryshon. Një ofertë e prerë pa e parë makinën është një "
             "premtim që do të duhet ta thyesh, dhe ta thyesh është më "
             "keq se të mos e kesh dhënë."),
            ("Çfarë e përcakton çmimin?",
             "Sa shërbime dhe sa marka rendit, dhe sa gjuhë. Të bësh një "
             "ofiçinë të gjendet në një qytet është e vogël."),
        ],
        "related": [("/seo/", "SEO dhe kërkim lokal"),
                    ("/web-design/", "Faqe interneti")],
    },

    # =============================================== INDUSTRY: ESTATE AGENTS ===
    {
        "slug": "estate-agents",
        "src": "1c1710c2",
        "ask": ("agjenci imobiliare", "Durrës"),
        "date": "2026-08-14",
        "updated": "2026-12-04",
        "topic": "Meta ads",
        "work": "census-properties",
        "service": ("/meta-ads/", "Meta ads"),

        "title": "Reklama Facebook për agjenci imobiliare",
        "h1": "Portali i ka tashmë blerësit. Ti po konkurron për atë që shet.",
        "summary": "Blerësit janë te portali çfarëdo që të bësh. Porosia është "
                   "ajo për të cilën konkurron vërtet, dhe vjen nga gjetkë.",
        "standfirst": "Çdo agjenci e qytetit u reklamon të njëjtat apartamente "
                      "të njëjtëve blerës në të njëjtën faqe. Asgjë nga këto "
                      "nuk vendos kush e merr porosinë tjetër.",
        "description": "Konkurrenca e vërtetë e një agjencie imobiliare është "
                       "për porosinë, jo për blerësin. Çfarë ndryshon kjo për "
                       "vendin ku shkojnë paratë e marketingut.",
        "og_desc": "Blerësit vijnë nga portali. Ata që shesin vijnë nga diçka "
                   "që duhet ta ndërtosh.",

        "body": [
            ("Përgjigjja e shkurtër", [
                "<p>Blerësit shkojnë te portali, sepse aty janë të gjitha "
                "pronat. Njoftimi yt aty konkurron me çmimin, me fotografitë "
                "dhe me pak gjë tjetër.</p>",
                "<p>Ai që shet është gjëja e paktë. Ta fitosh atë është punë "
                "tjetër dhe pothuajse askush nuk shpenzon për të.</p>",
            ]),
            ("Pse portali nuk është marketingu yt", [
                "<p>Të paguash për të botuar te një portal të vë në radhë me "
                "çdo konkurrent, në një faqe që është e portalit, para një "
                "blerësi që emrin tënd nuk do ta mësojë kurrë. Është shpërndarje "
                "dhe është e nevojshme.</p>",
                "<p>Nuk është arsye pse dikush do të zgjidhte ty për të shitur "
                "apartamentin e vet, që është i vetmi vendim që e rrit një "
                "agjenci.</p>",
            ]),
            ("Çfarë po vendos vërtet ai që shet", [
                "<p>Kush mendon të shesë do të dijë sa vlen shtëpia e tij, sa "
                "kohë do të duhet, dhe nëse ti ke shitur diçka të ngjashme aty "
                "afër.</p>",
                "<p>Zakonisht e mendon me muaj para se t'i telefonojë "
                "kujtdo. Ajo periudhë e gjatë e qetë është e gjithë mundësia, "
                "dhe nuk është te portali.</p>",
            ]),
            ("Ku duhet të shkojnë paratë", [
                "<p>Faqe për rrugët ku shet vërtet, çfarë ka ikur së fundmi "
                "dhe pak a shumë për sa. Reklama drejtuar atyre që kanë pronë "
                "në ato rrugë, jo të gjithëve që kërkojnë të blejnë.</p>",
                "<p>Është publik më i vogël dhe distancë shumë më e shkurtër "
                "deri te një porosi.</p>",
            ]),
            ("Fotografitë janë vetë produkti", [
                "<p>Ai që shet të gjykon nga njoftimi i fundit që ke botuar, "
                "sepse është e vetmja provë se si do të dalë i tiji. "
                "Fotografitë e këqija nuk të kushtojnë vetëm atë shitje. Të "
                "kushtojnë porosinë tjetër, nga dikush që i pa dhe vendosi në "
                "heshtje.</p>",
            ]),
            ("Çfarë tjetër i duhet një agjencie imobiliare", [
                "<p>Një <a href=\"/prices/\">CRM i thjeshtë</a> për shitësit, "
                "jo vetëm për blerësit: çdo kërkesë vlerësimi në një listë të "
                "vetme, me telefonatën e radhës dhe një kujtesë. Kërkim pronash "
                "me hartë dhe listë të preferuarash, siç ka <a "
                "href=\"/work/census-properties/\">Census Properties</a> në 3 "
                "gjuhë.</p>",
                "<p><a href=\"/seo/\">SEO</a> për faqet e lagjeve që lexon një "
                "shitës para se të zgjedhë agjentin. Një <a "
                "href=\"/prices/\">broshurë</a> e shtypur për çdo pronë që e "
                "meriton, e faqosur me fotot e tua.</p>",
            ]),
        ],
        "payoff": "Na thuaj nga erdhën 3 porositë e tua të fundit, dhe ta "
                  "themi nëse portali kishte ndonjë lidhje me to.",
        "faq": [
            ("Njoftimet e mia janë te portalet. Pse një faqe imja?",
             "Portalet të shesin tek ata që blejnë. Faqja jote të shet "
             "tek ata që shesin, dhe ata që shesin janë aty ku janë "
             "paratë. Është faqe tjetër që bën një argument tjetër."),
            ("A duhet të reklamoj pronat apo veten?",
             "Pronat marrin klikimet. Të reklamosh veten merr porositë. "
             "Bëji reklamat e pronave nëse do trafikun, por fushata që "
             "paguan është ajo drejtuar dikujt që po vendos kujt t'ia "
             "lërë shtëpinë."),
            ("Çfarë ndodh me një njoftim pasi shitet?",
             "Mbaje, i shënuar si i shitur. Një faqe me atë që ke shitur "
             "është argumenti për të marrë porosinë tjetër, dhe ta "
             "fshish hedh poshtë të vetmen provë që ke."),
            ("Sa shpejt duhet të përgjigjem?",
             "Më shpejt nga sa mendon. Kërkesat shkojnë tek ai që "
             "përgjigjet i pari shumë më shpesh se tek ai që është më i "
             "mirë, dhe gati të gjitha vijnë jashtë orarit."),
            ("Çfarë e përcakton çmimin?",
             "Nëse do faqen, reklamat apo të dyja, sa gjuhë, dhe nëse "
             "pronat dalin nga një sistem që e përdor tashmë. Vetëm "
             "reklamat janë një vendosje e vogël."),
        ],
        "related": [("/meta-ads/", "Meta ads"),
                    ("/web-design/", "Faqe interneti")],
    },
    {
        "slug": "what-a-website-costs-in-albania",
        "src": "9b4a553c",
        "date": "2026-08-21",
        "updated": "2026-12-03",
        "topic": "Faqe interneti",
        "work": None,
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Sa kushton një faqe interneti në Shqipëri në 2027",
        "h1": "Sa kushton një faqe këtu, dhe çfarë e lëviz numrin.",
        "summary": "Çmimet tona për 2027, dhe katër gjërat që vendosin ku bie "
                   "një faqe.",
        "standfirst": "Tonat nisin nga 400 €, dhe nga 1.600 € me funksione me "
                      "porosi. Këto janë katër gjërat që e "
                      "lëvizin vërtet shifrën, që ta dish afërsisht ku je para se t'i kërkosh "
                      "kujtdo.",
        "description": "Sa kushton një faqe interneti në Shqipëri në 2027: nga "
                       "400 €, me funksione me porosi nga 1.600 €. E vendosin "
                       "faqet, gjuhët, gjendja dhe fotot.",
        "og_desc": "Katër gjëra vendosin sa kushton një faqe. Sa i bukur "
                   "është dizajni nuk është një prej tyre.",

        "body": [
            ("Pse çmimet janë tri", [
                "<p>Nga 400, nga 800 dhe nga 1.600 € nisin tri punë të "
                "ndryshme. E para janë disa faqe që thonë kush je. E fundit ka "
                "funksione të bëra për një zanat të vetëm, "
                "dhe <a href=\"/prices/\">lista e plotë për 2027</a> i emëron ato që i "
                "kemi ndërtuar tashmë.</p>",
                "<p>Për ta ditur ku bie jotja duhet parë çfarë shet dhe kë ke përballë. "
                "Të shohim nuk paguhet, dhe është e vetmja mënyrë për të të dhënë një "
                "çmim që do të jetë ende i vërtetë një muaj më vonë.</p>",
            ]),
            ("Katër gjërat që e lëvizin", [
                "<p><strong>Sa faqe.</strong> Një dyqan me një gjë për të "
                "thënë do rreth pesë. Një klinikë që përshkruan tetë "
                "trajtime do tetë të tjera, dhe secila është një faqe që "
                "dikush duhet ta shkruajë.</p>",
                "<p><strong>Sa gjuhë.</strong> Vetëm shqip është një punë. "
                "Shqip, italisht dhe anglisht janë tre, dhe jo tre kopje të "
                "një faqeje: çdo gjuhë do fjalët e veta për të njëjtën "
                "ide.</p>",
                "<p><strong>Nëse duhet të mbajë diçka.</strong> Të tregosh "
                "çfarë shet është pak. Të arkëtosh, të mbash llogari se "
                "çfarë ka mbetur dhe të trajtosh një kthim janë tre punë të "
                "ndara me tre mënyra të ndara për të shkuar keq.</p>",
                "<p><strong>Nëse fotot ekzistojnë.</strong> Fotografi të "
                "vendit tënd tashmë në telefon janë një javë e kursyer. "
                "Gjithçka ende për t'u fotografuar është një javë më "
                "shumë.</p>",
            ]),
            ("Çfarë nuk e lëviz", [
                "<p>Sa i zgjuar është dizajni. Një faqe që hapet para se "
                "klienti të heqë dorë dhe përgjigjet në gjuhën që ai shkroi "
                "shet më shumë se një e bukur, dhe nuk është pjesa e "
                "shtrenjtë për t'u ndërtuar.</p>",
                "<p>As platforma, jo në mënyrën që e pret bota. Këtu nuk "
                "licencohet asgjë muaj për muaj, ndaj poshtë çmimit nuk "
                "mbetet një tarifë përgjithmonë.</p>",
            ]),
            ("Çfarë blen çmimi", [
                "<p>Dy oferta për të njëjtin numër faqesh mund të jenë shumë "
                "larg, dhe arsyeja nuk janë faqet. Ndryshimi është nëse "
                "tekstet i përgjigjen asaj që shkruan bota, nëse faqja hapet "
                "shpejt në telefon, dhe nëse arrin ta gjejë gjë.</p>",
                "<p>Prandaj krahaso punën para shifrave. Kërkoji secilit një "
                "faqe që ka bërë, hape në telefonin tënd, dhe pyet me cilin "
                "kërkim e gjejnë njerëzit.</p>",
            ]),
            ("Çfarë vjen para se të zotohesh", [
                "<p>Një plan i shkruar: çfarë do të ndryshonim, në çfarë "
                "radhe, pse ka rëndësi secila pjesë, dhe çmimi për të "
                "gjithën. Një faqe, para se të nisë çdo punë.</p>",
                "<p>Nëse përgjigjja e ndershme është se nuk të duhemi ende, "
                "merr atë, dhe kushton sa plani.</p>",
            ]),
        ],
        "payoff": "Na dërgo faqen që ke, ose adresën që do të përdorje, dhe "
                  "të themi cila nga të katërtat po ta ngre numrin.",
        "faq": [
            ("A më jep një interval afërsisht tani?",
             "Po: nga 400 €, nga 800 €, ose nga 1.600 € me funksione me "
             "porosi, dhe katër gjërat më sipër thonë cili është i yti. Ajo që mund të bëjmë brenda 24 orëve është të shohim "
             "faqen tënde, konkurrentët dhe çfarë shkruan bota, dhe të kthehemi me "
             "numrin e saktë dhe arsyetimin pas tij."),
            ("Pse një faqe kushton katër herë sa një tjetër?",
             "Sepse bën një punë tjetër. E vogla thotë kush je. E madhja merr "
             "rezervime, mban gjendjen ose përgjigjet në tri gjuhë, dhe secila "
             "nga këto duhet ndërtuar, provuar dhe shkruar. Shpejtësia dhe të "
             "gjendurit janë në të dyja."),
            ("A paguaj çdo muaj?",
             "Jo neve, për vetë faqen. Nuk ka licencë dhe nuk ka tarifë "
             "platforme poshtë saj. Domeni kushton diçka një herë në vit dhe "
             "zakonisht ai është gjithë kostoja e mbajtjes. Meta ads janë "
             "përjashtimi, dhe janë tarifë fikse e mbajtur veç."),
            ("Kam paguar dikë dhe doli keq. Nisim nga e para?",
             "Zakonisht jo. Gati gjithmonë faqet mbahen dhe riparohet vetëm "
             "ajo që i pengon të gjenden. Cili nga të dy rastet je mund të "
             "ta themi para se të shpenzosh gjë."),
            ("E kujt është kur mbaron?",
             "E jotja: domeni, kodi dhe çdo llogari, në emrin tënd që ditën e parë. Është e vetmja marrëveshje që të lë "
             "të lirë të ikësh nga ne."),
        ],
        "related": [("/web-design/", "Faqe interneti"),
                    ("/seo/", "SEO dhe kërkimi lokal"),
                    ("/prices/", "Çmimet e 2027")],
    },

    {
        "slug": "how-to-come-up-first-on-google",
        "src": "706c659c",
        "date": "2026-08-21",
        "updated": "2026-11-19",
        "topic": "Kërkim lokal",
        "work": "iglisi-watch",
        "service": ("/seo/", "SEO dhe kërkimi lokal"),

        "title": "Si të dalësh i pari në Google",
        "h1": "Vendet e para janë dy, dhe njëri prej tyre është falas.",
        "summary": "Harta dhe lidhjet blu janë gara të ndryshme me rregulla "
                   "të ndryshme, dhe shumica e bizneseve të vogla duhet të "
                   "hyjnë së pari në atë falas.",
        "standfirst": "Të gjithë kërkojnë vendin e parë. Në telefon ka dy, "
                      "fitohen ndryshe, dhe ai që ka më shumë rëndësi në "
                      "zonë nuk kushton asgjë.",
        "description": "Si të dalësh i pari në Google në Shqipëri: skeda në "
                       "hartë dhe rezultatet poshtë janë gara të ndara, që "
                       "fitohen nga gjëra të ndryshme. Cilën ta rregullosh e "
                       "para, dhe çfarë do.",
        "og_desc": "Dy vende të para, rregulla të ndryshme. Ai që nuk "
                   "kushton asgjë zakonisht është ai që ia vlen të fitohet.",

        "body": [
            ("Dy vende të para, jo një", [
                "<p>Kërko diçka në zonë nga telefoni dhe harta del para "
                "gjithçkaje tjetër: tre biznese, një distancë, disa yje. "
                "Poshtë saj rrinë rezultatet e zakonshme, ato që bota "
                "nënkupton kur thotë faqe.</p>",
                "<p>Janë gara të ndara. Harta punon me skedën tënde, me "
                "vlerësimet dhe me sa afër je atij që kërkon. Rezultatet "
                "poshtë punojnë me faqen tënde. Të rregullosh njërën bën "
                "shumë pak për tjetrën.</p>",
            ]),
            ("Fito së pari atë falas", [
                "<p>Skeda në hartë është një profil Google dhe nuk kushton "
                "asgjë. Kategoritë, çdo shërbim i emërtuar, orare që janë "
                "ende të sakta në Krishtlindje, foto të vendit të vërtetë, "
                "dhe pyetjet që të bëjnë në telefon, të përgjigjura aty në "
                "faqe.</p>",
                "<p>Shumica plotësojnë rreth një të tretën dhe pastaj pyesin "
                "pse dyqani në fund të rrugës rri sipër.</p>",
            ]),
            ("Pastaj pjesa që do muaj", [
                "<p>Rezultatet poshtë lëvizin ngadalë, sepse krahasohesh me "
                "këdo që merret me këtë prej më kohësh. Ajo punë është e "
                "vërtetë dhe ia vlen, por kush ta premton brenda javësh po "
                "të shet diçka.</p>",
                "<p>Duhen faqe që i përgjigjen asaj që dikush shkroi, në "
                "gjuhën në të cilën e shkroi, mbi një faqe mjaft të shpejtë "
                "sa ai të jetë ende aty kur hapet.</p>",
            ]),
            ("Si doli për një dyqan", [
                "<p>Një dyqan orësh në Durrës në maj nuk kishte faqe. Nga 2 "
                "qershori deri më 30 gusht 2026 kërkimi i dërgoi 900 klikime, me "
                "pozicion mesatar 8,8, që është fundi i faqes së parë dhe jo "
                "maja e saj.</p>",
                "<p>Kjo është forma e ndershme e punës: jo i pari për "
                "gjithçka brenda një muaji, por i gjendshëm, duke nisur nga "
                "zeroja, brenda një vere.</p>",
            ]),
            ("Çfarë të bësh këtë javë", [
                "<p>Merr skedën nëse nuk është ende e jotja. Plotëso çdo "
                "fushë. Kërkoju një vlerësim katër klientëve të fundit të "
                "kënaqur, në çastin kur thonë se janë të kënaqur dhe jo dy "
                "javë më vonë.</p>",
                "<p>Asgjë nga këto nuk është projekt, dhe është gjysma e "
                "punës që shumica e kapërcejnë ndërsa debatojnë për "
                "faqen.</p>",
            ]),
        ],
        "payoff": "Na dërgo adresën dhe të themi cilën nga të dy garat po "
                  "humbet vërtet.",
        "faq": [
            ("Për sa kohë dal i pari?",
             "Për hartën ndonjëherë javë, sepse as konkurrentët nuk e kanë "
             "plotësuar skedën e tyre. Për rezultatet poshtë, gjashtë deri "
             "në dymbëdhjetë muaj përballë dikujt të vendosur. Çdo datë më e "
             "saktë se kaq është dikush që hamendëson me shpenzimet e tua."),
            ("A mund t'i paguaj Google që të dal i pari?",
             "Mund të paguash për të qëndruar sipër, me shkrim se është "
             "reklamë, dhe mbaron ditën që ndalon së paguari. Vendi në hartë dhe rezultatet poshtë nuk blihen me asnjë çmim."),
            ("A ka rëndësi që konkurrenti ka më shumë vlerësime?",
             "Ka, dhe është hendeku më i riparueshëm i kësaj liste. "
             "Vlerësimet kërkohen, nuk priten. Një grusht i qëndrueshëm dhe "
             "i freskët ia kalon një grumbulli nga tre vjet më parë."),
            ("Nuk kam faqe. A mjafton skeda?",
             "Për disa zanate, për një farë kohe, sinqerisht po. Një ofiçinë "
             "që arrihet nga një hartë dhe një numër mund të punojë ashtu. "
             "Ajo që skeda nuk bën është të mbajë faqet që i përgjigjen asaj "
             "që dikush shkroi, dhe aty jeton pjesa tjetër e punës."),
            ("A duhet të jem në Tiranë që të dal në Tiranë?",
             "Për hartën distanca ka rëndësi, ndaj kush kërkon duke qëndruar "
             "në Tiranë sheh biznese të Tiranës. Për rezultatet poshtë, jo. "
             "Ne jemi në Durrës dhe ndërtojmë nga distanca, dhe prandaj e "
             "themi hapur në vend që të marrim me qira një adresë."),
        ],
        "related": [("/seo/", "SEO dhe kërkimi lokal"),
                    ("/geo/", "Kërkimi me AI")],
    },

    {
        "slug": "web-design-durres",
        "src": "f124b518",
        "date": "2026-08-21",
        "updated": "2026-10-31",
        "topic": "Faqe interneti",
        "work": "iglisi-watch",
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Faqe interneti në Durrës",
        "h1": "Ne jemi në Durrës, dhe po ashtu gjithçka që kemi ndërtuar.",
        "summary": "Çfarë ndryshon vërtet kur e ke dikë në të njëjtin qytet, "
                   "dhe katër adresat që mund të shkosh t'i shohësh.",
        "standfirst": "Gati gjithçka në këtë faqe është bërë për një biznes "
                      "brenda pak kilometrave nga këtu. Kjo e ndryshon punën "
                      "më shumë nga sa e presin njerëzit.",
        "description": "Faqe interneti në Durrës për dyqane, zanate dhe "
                       "klinika. Çfarë përfshin një ndërtim vendas, për kë "
                       "është bërë, dhe çfarë mund të shkosh ta kontrollosh "
                       "vetë.",
        "og_desc": "Katër biznese në këtë qytet, secili me një faqe që e hap "
                   "dhe një adresë ku shkon në këmbë.",

        "body": [
            ("Për kë është", [
                "<p>Dyqane në një rrugë ku klienti është tashmë aty afër. "
                "Zanate që merren në telefon dhe nuk shfletohen. Klinika që "
                "i kërkojnë pasi dikush u ka dhënë emrin.</p>",
                "<p>Të treja gjenden në të njëjtën mënyrë, dhe asnjërës nuk "
                "i duhet faqja që një agjenci ia shet një kompanie me zyrë "
                "marketingu.</p>",
            ]),
            ("Çfarë ndryshon i njëjti qytet", [
                "<p>Mund të kalosh nga zyra. Duket pak dhe është ndryshimi "
                "mes gjashtë javëve dhe tri, sepse një pyetje merr përgjigje "
                "po atë pasdite në vend që të rrijë ditë të tëra brenda një "
                "bisede.</p>",
                "<p>Do të thotë edhe që fotot janë të dhomës tënde me dritën "
                "tënde, që është pjesa nga e cila një klient kupton nëse "
                "vendi është i vërtetë.</p>",
            ]),
            ("Çfarë është ndërtuar këtu", [
                "<p>Një dyqan orësh në Rrugën Aleksandër Goga, një butik, "
                "një dyqan të brendshmesh dhe një agjenci imobiliare. Secili ka "
                "një faqe këtu që thotë çfarë u bë dhe çfarë ndodhi pas.</p>",
                "<p>Dyqani i orëve është ai me numra bashkëngjitur, sepse në "
                "maj nisi nga hiçi dhe ka një eksport për ta vënë pranë "
                "pohimit.</p>",
            ]),
            ("Sa i madh është pellgu", [
                "<p>Ky është treg më i vogël se kryeqyteti, dhe kjo pret nga "
                "të dyja anët: më pak njerëz që shkruajnë, dhe shumë më pak "
                "biznese që janë munduar fare të gjenden.</p>",
                "<p>Gjysma e dytë është e çara. Shumica e konkurrentëve këtu "
                "kanë një skedë të plotësuar një të tretën dhe pas saj asgjë "
                "që ia vlen të lexohet.</p>",
            ]),
        ],
        "payoff": "Na thuaj rrugën dhe çfarë shet, dhe të tregojmë kush rri "
                  "sipër teje sot dhe çfarë e çoi atje.",
        "faq": [
            ("A duhet të vij në zyrë?",
             "Jo, dhe nuk ka një të tillë në kuptimin që po e mendon. Gati "
             "gjithçka kalon me mesazhe dhe një telefonatë. Të qenit në të "
             "njëjtin qytet e bën takimin të lehtë kur ndihmon; nuk është "
             "detyrim që ta vë kush."),
            ("A merrni punë vetëm në këtë qytet?",
             "Jo. Thjesht aty kanë qenë të katër klientët deri tani, dhe "
             "prandaj çdo shembull është vendas. Ndërtimi bëhet nga "
             "distanca, ndaj bregdeti, kryeqyteti dhe çdo vend tjetër i "
             "vendit janë e njëjta punë."),
            ("A mund të shoh diçka që keni bërë?",
             "Po, dhe prandaj rrinë në faqe. Katër biznese, nga një faqe "
             "secili, me adresën e vërtetë të shtypur sipër që ta hapësh "
             "vetë gjënë në vend që të shohësh një pamje të saj."),
            ("Sa kohë do?",
             "Nga tri deri në gjashtë javë për shumicën e dyqaneve, dhe "
             "ndryshorja gati kurrë nuk jemi ne. Është sa shpejt vijnë "
             "tekstet dhe fotot, dhe prandaj kërkohen që në fillim fare."),
            ("A duhet të jetë vetëm shqip?",
             "Vetëm nëse ata janë vërtet klientët e tu. Mjaft tregti në këtë "
             "bregdet bëhet italisht dhe anglisht, dhe një dyqan që ekziston "
             "në një gjuhë nuk gjendet dot nga dy të tjerat."),
        ],
        "related": [("/web-design/", "Faqe interneti"),
                    ("/seo/", "SEO dhe kërkimi lokal")],
    },

    {
        "slug": "web-design-tirana",
        "src": "18d9a54c",
        "date": "2026-08-21",
        "updated": "2026-08-21",
        "topic": "Faqe interneti",
        "work": None,
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Faqe interneti në Tiranë",
        "h1": "Nuk jemi në Tiranë, dhe për këtë punë kjo nuk ndryshon asgjë.",
        "summary": "Një treg më i madh me shumë më tepër konkurrencë, i "
                   "shërbyer nga tridhjetë e pesë kilometra, pa adresa të "
                   "rreme.",
        "standfirst": "Versioni i ndershëm: studioja është në Durrës, "
                      "ndërtimi bëhet nga distanca, dhe e vetmja gjë që "
                      "ndryshon vërtet në kryeqytet është kush është tashmë "
                      "aty.",
        "description": "Faqe interneti për biznese në Tiranë, ndërtuar nga "
                       "distanca prej Durrësit. Çfarë ndryshon një treg më i "
                       "madh, çfarë jo, dhe pse atje nuk ka zyrë.",
        "og_desc": "Treg më i madh, konkurrencë më e ashpër, dhe askush që "
                   "shtiret se rri brenda tij.",

        "body": [
            ("Ku është vërtet studioja", [
                "<p>Në Durrës. Në kryeqytet nuk ka adresë dhe nuk do të ketë "
                "një me qira, sepse gjëja e parë që një klient zbulon për "
                "një adresë me qira është se brenda saj nuk rri askush.</p>",
                "<p>Atë që vendos një ndërtim është nëse puna është e mirë "
                "dhe nëse e arrin personin që e bën. Asnjëra nuk "
                "përmirësohet duke qenë dyzet minuta më afër.</p>",
            ]),
            ("Çfarë ndryshon me të vërtetë", [
                "<p>Më shumë njerëz që shkruajnë atë që shet, dhe shumë më "
                "tepër biznese që e kuptuan të parët. Një frazë me tre "
                "rivalë seriozë në këtë bregdet në kryeqytet mund të ketë "
                "tridhjetë.</p>",
                "<p>Pra metoda nuk ndryshon dhe durimi po. Kush të premton "
                "të kundërtën nuk i ka hapur faqet e konkurrentëve të "
                "tu.</p>",
            ]),
            ("Gjysma që e vendos distanca", [
                "<p>Sa afër je ka rëndësi në hartë, ndaj kush kërkon duke "
                "qëndruar në kryeqytet sheh biznese të kryeqytetit. Ai "
                "avantazh është yti dhe askush nga jashtë nuk mund të ta "
                "japë ose të ta heqë.</p>",
                "<p>Dhe është edhe atje, sido që të jetë, gjysma që shumica "
                "e konkurrentëve e kanë plotësuar vetëm pjesërisht.</p>",
            ]),
            ("Si rrjedh puna nga këtu", [
                "<p>Mesazhe, një telefonatë kur telefonata e meriton vendin, "
                "dhe një plan i shkruar para se të nisë gjë. Kur takimi "
                "ndihmon vërtet, janë tridhjetë e pesë kilometra.</p>",
                "<p>Fotot janë e vetmja gjë ku afërsia ndihmon, dhe "
                "përgjigjja zakonisht është se të tuat i kalojnë tonat, "
                "sepse janë të dhomës së vërtetë.</p>",
            ]),
        ],
        "payoff": "Na dërgo adresën dhe frazën që do, dhe të themi pa dredha "
                  "sa e mbushur është tashmë.",
        "faq": [
            ("Pse të marr dikë që nuk është këtu?",
             "Vetëm nëse puna ose çmimi janë më të mirë. Të qenit afër "
             "pushoi së qeni argument për këtë lloj pune vite më parë, dhe "
             "një studio që nis nga afërsia zakonisht është studio që i kanë "
             "mbaruar argumentet e tjera."),
            ("A është më e vështirë të renditesh në kryeqytet?",
             "Për rezultatet poshtë hartës po, sepse shumë më tepër biznese "
             "garojnë për të njëjtat fraza. Vetë harta varet pjesërisht nga "
             "sa afër është ai që kërkon, dhe ajo pjesë të favorizon kushdo "
             "që ta ndërtojë faqen."),
            ("Si i shohim gjërat që keni ndërtuar?",
             "Çdo klient ka një faqe mbi këtë sajt me adresën, çfarë u bë dhe "
             "çfarë ndryshoi. Hap vetë faqet dhe gjykoji nga telefoni, ku edhe "
             "përdoren."),
            ("A mund të takohemi personalisht?",
             "Po. Është pak rrugë dhe bëhet kur është e dobishme. Ajo që nuk "
             "do ta bëjmë është të lëmë të kuptohet se takimi është ai që e "
             "bën faqen të punojë."),
            ("A ndryshon çmimi?",
             "Jo. I njëjti projekt kushton njësoj kudo qoftë, sepse ndërtimi "
             "bëhet nga distanca në të dyja rastet. Ndryshon sa kohë do "
             "gjysma e kërkimit, dhe ta themi para se të pranosh."),
        ],
        "related": [("/web-design/", "Faqe interneti"),
                    ("/seo/", "SEO dhe kërkimi lokal")],
    },

    {
        "slug": "how-long-seo-takes",
        "src": "914ee0cc",
        "date": "2026-08-21",
        "updated": "2026-11-19",
        "topic": "Kërkim lokal",
        "work": "iglisi-watch",
        "service": ("/seo/", "SEO dhe kërkimi lokal"),

        "title": "Sa kohë do SEO për të punuar",
        "h1": "Javë për njërën gjysmë, muaj për tjetrën.",
        "summary": "Dy afate në vend të një, dhe prandaj një numër i vetëm "
                   "tingëllon gjithmonë si shmangie.",
        "standfirst": "Skeda mund të lëvizë brenda dy javësh. Rezultatet "
                      "poshtë saj duan gati një vit. Një numër i vetëm që i "
                      "mbulon të dyja është hamendje.",
        "description": "Sa kohë do SEO në Shqipëri: javë për skedën në "
                       "hartë, gjashtë deri në dymbëdhjetë muaj për "
                       "rezultatet poshtë, me një shembull të vërtetë "
                       "tremujor.",
        "og_desc": "Dy afate. I shpejti është falas dhe shumica e "
                   "konkurrentëve nuk e kanë mbaruar.",

        "body": [
            ("Gjysma e shpejtë", [
                "<p>Një profil Google i mbaruar si duhet mund ta ndryshojë "
                "atë që sheh brenda dy javësh, nganjëherë më shpejt. Jo nga "
                "ndonjë marifet, por sepse shumica e rivalëve u ndalën në "
                "një të tretën e tyre.</p>",
                "<p>Pikërisht prandaj shkon e para. Kushton pak, është e "
                "shpejtë, dhe fusha është e dobët.</p>",
            ]),
            ("Gjysma e ngadaltë", [
                "<p>Të dalësh në rezultatet e zakonshme do të thotë të "
                "peshohesh kundër kujtdo që publikon prej më kohësh. Gjashtë "
                "deri në dymbëdhjetë muaj është diapazoni i ndershëm për një "
                "faqe të re që ndjek një frazë me para.</p>",
                "<p>Lëvizja e parë brenda asaj kohe zakonisht vjen rreth "
                "javës së tetë dhe duket si asgjë: ca fraza më shumë për të "
                "cilat del, më poshtë nga sa do të doje.</p>",
            ]),
            ("Si doli një tremujor", [
                "<p>Iglisi Watch nisi pa asnjë faqe. Në tremujorin që pasoi, nga 2 qershori deri më 30 gusht 2026, kërkimi solli 900 klikime, me pozicion mesatar 8,8 dhe përqindje klikimesh 1,1%. Prit që pozicioni të këqesësohet para se të përmirësohet: në 4 javët e fundit të atij tremujori ra në 9,7 ndërsa përqindja e klikimeve u ngrit në 1,4%, sepse një faqe që nis të shfaqet për më shumë kërkime shfaqet për mjaft prej tyre poshtë.</p>",
                "<p>Katër javët e fundit sollën më shumë se tetë të parat, "
                "që është forma e kësaj pune: rrafsh, rrafsh, pastaj një "
                "ngjitje.</p>",
            ]),
            ("Kur të ndalosh së paguari dikë", [
                "<p>Nëse në muajin e katërt nuk ka lëvizur asgjë, diçka nuk "
                "shkon dhe duhet thënë me zë në vend që të pritet. Zakonisht "
                "është se faqet nuk i përgjigjen asnjë pyetjeje që dikush e "
                "shkruan vërtet.</p>",
                "<p>Një muaj në të cilin nuk u përmirësua asgjë raportohet "
                "si muaj në të cilin nuk u përmirësua asgjë. Një raport që "
                "është lajm i mirë çdo herë ka pushuar së qeni raport.</p>",
            ]),
        ],
        "payoff": "Na dërgo adresën dhe të themi cila gjysmë mungon, dhe "
                  "afërsisht çfarë do të kërkojë tjetra.",
        "faq": [
            ("A mund ta garantojë dikush vendin e parë?",
             "Jo, dhe ata që e bëjnë mbështeten te fakti se ti nuk "
             "kontrollon pas. Radhën nuk e vendos askush jashtë Google, dhe "
             "kush do të mundej vërtet nuk do ta shiste me këto çmime."),
            ("Pse gjysma e ngadaltë do kaq shumë?",
             "Sepse krahasimi është me faqe që ekzistojnë prej më kohësh dhe "
             "janë lidhur më shpesh, dhe ai krahasim është gjithë mekanizmi. "
             "Nuk ka version të tij që zgjidhet brenda dy javësh."),
            ("A ka gjë më të shpejtë?",
             "Skeda, dhe reklamat me pagesë. Reklamat punojnë ditën që i "
             "ndez dhe mbarojnë ditën që i fik, gjë që i bën të dobishme për "
             "të mbuluar boshllëkun ndërsa poshtë rritet puna e ngadaltë."),
            ("A paguaj çdo muaj për një vit?",
             "Jo domosdoshmërisht. Pjesa më e madhe e kësaj është punë që "
             "një herë e bërë mbetet e bërë: struktura, faqet, skeda. Ajo që "
             "përsëritet vërtet është shumë më e vogël nga sa faturojnë "
             "shumica e agjencive."),
            ("Konkurrenti im e bën prej vitesh. Atëherë?",
             "Atëherë këtë vit nuk ia merr frazën e tij më të mirë. I merr "
             "të dhjetat për të cilat nuk shkroi kurrë një faqe, që aty "
             "ishin klientët gjithsesi."),
        ],
        "related": [("/seo/", "SEO dhe kërkimi lokal"),
                    ("/geo/", "Kërkimi me AI")],
    },

    {
        "slug": "google-business-profile-albania",
        "src": "827e03f2",
        "date": "2026-08-21",
        "updated": "2026-08-21",
        "topic": "Kërkim lokal",
        "work": None,
        "service": ("/seo/", "SEO dhe kërkimi lokal"),

        "title": "Profili i Google për një biznes në Shqipëri",
        "h1": "Gjëja falas që gati askush nuk e mbaron.",
        "summary": "Një kalim fushë për fushë nëpër skedën që vendos nëse të "
                   "merr në telefon dikush aty afër, dhe katër vendet ku "
                   "njerëzit dorëzohen.",
        "standfirst": "Nuk kushton asgjë, bëhet brenda një pasditeje, dhe "
                      "rreth dy të tretat e bizneseve rreth teje e kanë lënë "
                      "gati të gjithën bosh.",
        "description": "Si ta ndërtosh si duhet një profil Google në "
                       "Shqipëri: kategoritë, oraret, zonat e shërbimit, "
                       "fotot, pyetjet dhe vlerësimet, dhe gabimet që e "
                       "mbajnë skedën të padukshme.",
        "og_desc": "Një pasdite e shkruar vendos nëse të sheh ndonjëherë "
                   "dikush 400 metra larg.",

        "body": [
            ("Nis nga kategoria, sepse gjithçka varet prej saj", [
                "<p>Kategoria kryesore është sinjali më i fortë i gjithë "
                "skedës, dhe vendos për cilat kërkime je fare i pranueshëm. "
                "Zgjidh atë që thotë çfarë bën kryesisht, jo më të gjerën që "
                "gjendet.</p>",
                "<p>Pastaj shto ato dytësoret për pjesën tjetër. Një ofiçinë "
                "që bën edhe goma duhet ta thotë; një skedë me një kategori "
                "të paqartë nuk garon për asgjë të caktuar.</p>",
            ]),
            ("Oraret, përfshirë ato që i zënë njerëzit në befasi", [
                "<p>Oraret e zakonshme janë pjesa e lehtë. Ajo që të humbet "
                "klientë janë ato të veçantat: ndryshimi i verës, festa, "
                "pasditja kur mbyll më herët.</p>",
                "<p>Një skedë që thotë hapur kur dera është e mbyllur fiton "
                "një vlerësim të keq nga dikush që erdhi me makinë, dhe ai "
                "vlerësim i mbijeton gabimit me vite.</p>",
            ]),
            ("Ku punon, nëse shkon ti te klienti", [
                "<p>Kush lëviz duhet të vendosë një zonë shërbimi në vend që "
                "të shtiret se furgoni është vitrinë. Është lloj tjetër "
                "skede dhe sillet ndryshe në rezultate.</p>",
                "<p>Mbaje të ndershme zonën. Të pretendosh gjithë vendin të "
                "bën më të dobët kudo në vend që më të fortë diku.</p>",
            ]),
            ("Foto dhe pjesa që e kapërcejnë të gjithë", [
                "<p>Fotot e vendit të vërtetë ia kalojnë çdo gjëje të blerë, "
                "dhe një grusht të bëra me dritë dite mjafton. Brendësia ka "
                "më shumë rëndësi se tabela, sepse pyetja që bëhet është si "
                "është atje brenda.</p>",
                "<p>Pastaj përgjigju pyetjeve që të bëjnë vazhdimisht në "
                "telefon, brenda vetë skedës, në çdo gjuhë që përdorin "
                "klientët e tu. Ai seksion rri bosh në gati çdo profil të "
                "vendit.</p>",
            ]),
            ("Vlerësime, të kërkuara dhe jo të pritura", [
                "<p>Kërkoji në çastin kur dikush thotë se është i kënaqur, "
                "jo dy javë më vonë me mesazh. Një rrjedhë e qëndrueshme dhe "
                "e freskët vlen më shumë se një grumbull nga tre vjet më "
                "parë.</p>",
                "<p>Përgjigju me qetësi dhe publikisht atyre të këqijave. "
                "Përgjigjja nuk shkruhet për atë që u ankua; shkruhet për të "
                "radhës që e lexon.</p>",
            ]),
        ],
        "payoff": "Na dërgo skedën tënde dhe të themi cilat fusha janë bosh "
                  "dhe cila prej tyre po të kushton telefonata.",
        "faq": [
            ("A është vërtet falas?",
             "Krejtësisht, dhe mbetet falas. Kush të merr në telefon për të "
             "të shitur një skedë Google ose për të ta verifikuar me pagesë "
             "po të shet një gjë që e zotëron tashmë falas."),
            ("Nuk kam dyqan fizik. A mund ta kem prapë?",
             "Po, si biznes me zonë shërbimi. Jep një zonë që mbulon në vend "
             "të një adrese ku mund të vijnë, dhe adresa jote mbetet e "
             "fshehur. Ky është rregullimi i saktë për një zanat që punon me "
             "furgon."),
            ("Po nëse skedën e ka marrë dikush tjetër?",
             "Ndodh, zakonisht vite më parë dhe shpesh nga një ish punonjës "
             "ose nga një direktori. Ka një procedurë kërkese, do disa javë, "
             "dhe ia vlen të nisë sot në vend që t'i ndërtosh përreth."),
            ("Skeda duhet shkruar shqip apo anglisht?",
             "Shkruaje në gjuhën në të cilën kërkojnë klientët e tu, që në "
             "këtë bregdet shpesh është më shumë se një. Përshkrimi dhe "
             "pyetjet mund të mbajnë më shumë se një gjuhë, dhe shumica e "
             "konkurrentëve përdorin saktësisht një."),
            ("A ndihmon të postosh përditësime?",
             "Pak, dhe shumë më pak se fushat më sipër. Bëj së pari "
             "kategoritë, oraret, fotot dhe vlerësimet. Nëse postimi është e "
             "vetmja gjë për të cilën ke energji, është gjëja e gabuar ku ta "
             "shpenzosh."),
        ],
        "related": [("/seo/", "SEO dhe kërkimi lokal"),
                    ("/geo/", "Kërkimi me AI")],
    },

    {
        "slug": "wordpress-or-a-built-site",
        "src": "2ab018b7",
        "date": "2026-08-21",
        "updated": "2026-08-21",
        "topic": "Faqe interneti",
        "work": None,
        "service": ("/web-design/", "Faqe interneti"),

        "title": "WordPress apo një faqe e bërë për ty",
        "h1": "Njërën e merr me qira, tjetra është e jotja.",
        "summary": "Një krahasim i ndershëm nga dikush që nuk shet "
                   "WordPress, përfshirë rastet ku WordPress është "
                   "përgjigjja e duhur.",
        "standfirst": "Të dyja punojnë. Prishen ndryshe, kushtojnë ndryshe "
                      "përgjatë pesë vitesh, dhe zgjedhja ka të bëjë "
                      "kryesisht me atë që do ta mirëmbajë.",
        "description": "WordPress apo një faqe e ndërtuar me porosi në "
                       "Shqipëri: sa kushton secila për pesë vjet, si "
                       "prishet secila, dhe rastet ku WordPress është vërtet "
                       "përgjigjja më e mirë.",
        "og_desc": "Të dyja punojnë. Prishen ndryshe, dhe njëra vazhdon të "
                   "të faturojë.",

        "body": [
            ("Për çfarë është vërtet i mirë WordPress", [
                "<p>Dikush tjetër i ka zgjidhur tashmë një mijë probleme për "
                "ty, dhe ka një shtojcë për gati gjithçka. Nëse muajin "
                "tjetër të duhet një zonë anëtarësh, një forum ose një dyqan "
                "i ndërlikuar, ai avantazh është i vërtetë.</p>",
                "<p>Është edhe i lehtë për t'ia dorëzuar një zhvilluesi "
                "tjetër, sepse e njohin shumë veta. Kjo ka më shumë rëndësi "
                "nga sa e pranojnë zakonisht studiot si e jona.</p>",
              "<div class=\"cmp-wrap\"><table "
              "class=\"cmp\"><caption>Shkëmbimi në një "
              "pamje</caption><thead><tr><th></th><th>WordPress</th><th>Ndërtuar "
              "për ty</th></tr></thead><tbody><tr><th>Kostoja "
              "mujore</th><td>strehim dhe shtojca</td><td>vetëm "
              "strehim</td></tr><tr><th>Shpejtësia</th><td>varet nga "
              "shtojcat</td><td>vendoset në "
              "ndërtim</td></tr><tr><th>Përditësimet</th><td>tëtë "
              "përgjithmonë</td><td>asgjë për të "
              "përditësuar</td></tr><tr><th>Të ndryshosh tekstin</th><td>e "
              "bën kushdo</td><td>kërko, ose një "
              "panel</td></tr><tr><th>Prishet kur</th><td>një shtojçë "
              "përditësohet</td><td>dikush prek "
              "kodin</td></tr></tbody></table></div>",
            ]),
            ("Sa kushton pasi të jetë bërë", [
                "<p>Shtojcat përditësohen, temat përditësohen, dhe ato që "
                "pushojnë së mirëmbajturi bëhen mënyra si dikush hyn brenda. "
                "Ajo mirëmbajtje është punë e vërtetë e përsëritur, qofsh ti "
                "që e paguan apo ti që e bën në mesnatë.</p>",
                "<p>Shto një strehim që e nxjerr dot, një licencë a dy, dhe "
                "shifra mujore që të thanë del se nuk ishte shifra.</p>",
            ]),
            ("Çfarë heq dorë një faqe me porosi dhe çfarë mban", [
                "<p>Heq dorë nga rafti i shtojcave. Nëse do një veçori që "
                "nuk e ka shkruar askush, dikush duhet ta shkruajë, dhe ajo "
                "është kohë.</p>",
                "<p>Ajo që mban është shpejtësia dhe qetësia. Asgjë për të "
                "përditësuar çdo javë, asgjë për të licencuar, dhe një faqe "
                "që hapet para se klienti të heqë dorë sepse nuk ka gati "
                "asgjë për t'u ngarkuar.</p>",
            ]),
            ("Pyetja që e vendos", [
                "<p>Pyet kush do të merret me këtë pas dy vitesh. Nëse "
                "përgjigjja është një njeri që e ka qejf, WordPress është në "
                "rregull dhe fleksibël. Nëse përgjigjja është askush, një "
                "faqe pa gjë për të mirëmbajtur është më e sigurta për ta "
                "pasur.</p>",
                "<p>Dyqanet në këtë faqe janë rasti i dytë. I ndryshojnë "
                "vetë fjalët dhe fotot nga telefoni dhe nuk ka gjë tjetër "
                "për ta mbajtur gjallë.</p>",
            ]),
        ],
        "payoff": "Na thuaj çfarë duhet të bëjë faqja pas dy vitesh dhe të "
                  "themi me ndershmëri cilën nga të dyja duhet të blesh.",
        "faq": [
            ("A refuzoni të punoni me WordPress?",
             "Jo. Mjaft nga puna këtu është riparim faqesh që i ka ndërtuar "
             "dikush tjetër, dhe një pjesë e mirë e tyre janë WordPress. Ajo "
             "që nuk do ta bëjmë është të të faturojmë çdo muaj për një "
             "platformë që i bën të pamundura riparimet e nevojshme."),
            ("A është më e vështirë të ikësh nga një faqe me porosi?",
             "Nuk duhet të jetë, dhe nga tonat nuk është: kodi dhe çdo "
             "llogari janë në emrin tënd, dhe një zhvillues lexon HTML dhe "
             "CSS të thjeshtë. Të jesh i vështirë për t'u lënë është model "
             "biznesi, jo fakt teknik."),
            ("Po Wix ose Shopify?",
             "Shopify e meriton tarifën nëse shet vërtet online dhe në sasi, "
             "sepse zgjidh pagesat, gjendjen dhe taksat. Wix është i njëjti "
             "shkëmbim si WordPress me më pak kontroll dhe një faturë që nuk "
             "mbaron kurrë."),
            ("Cila është më e mirë për kërkimin?",
             "Asnjëra, në vetvete. E vendosin shpejtësia, struktura dhe nëse "
             "faqet i përgjigjen asaj që dikush shkroi. Një WordPress i "
             "ngadaltë humbet përballë një të shpejti, dhe një faqe me "
             "porosi e ngadaltë humbet përballë të dyjave."),
            ("A mund ta ndryshoj vetë një faqe me porosi?",
             "Po, dhe është kërkesë e jo shtesë. Nëse për të ndryshuar një "
             "çmim duhet të na marrësh në telefon, çmimi pushon së "
             "ndryshuari dhe faqja fillon të gënjejë për mallin tënd."),
        ],
        "related": [("/web-design/", "Faqe interneti"),
                    ("/systems/", "Software me porosi")],
    },

    {
        "slug": "website-or-just-instagram",
        "src": "497bb77b",
        "date": "2026-08-21",
        "updated": "2026-08-21",
        "topic": "Faqe interneti",
        "work": None,
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Një faqe, apo mjafton Instagrami?",
        "h1": "Në Instagram shohin. Nuk është aty ku kërkojnë.",
        "summary": "Rastet e ndershme kur faqja mund të kapërcehet, dhe tri "
                   "gjërat që një llogari sociale nga struktura nuk mund t'i "
                   "bëjë për ty.",
        "standfirst": "Për disa biznese një llogari vërtet mjafton, tani për "
                      "tani. Ja si ta kuptosh nëse yti është një prej tyre.",
        "description": "A të duhet një faqe nëse ke Instagram? Rastet kur "
                       "një llogari sociale mjafton vërtet, dhe tri gjërat "
                       "që nuk i bën dot me asnjë numër ndjekësish.",
        "og_desc": "Ndonjëherë një llogari vërtet mjafton. Tri gjëra që "
                   "prapë nuk i bën dot.",

        "body": [
            ("Kur një llogari vërtet mjafton", [
                "<p>Nëse shet duke folur, klientët e tu të ndjekin tashmë, "
                "dhe të rinjtë vijnë sepse dikush etiketoi një shok, atëherë "
                "një faqe do të rrinte aty duke qenë e bukur dhe pa bërë "
                "asgjë.</p>",
                "<p>Kjo është situatë e vërtetë dhe përshkruan mjaft dyqane "
                "të vogla. Shpenzoji ato para në mall ose në fotografi.</p>",
              "<div class=\"cmp-wrap\"><table class=\"cmp\"><caption>Çfarë "
              "di të bëjë "
              "secili</caption><thead><tr><th></th><th>Instagram</th><th>Një "
              "faqe</th></tr></thead><tbody><tr><th>Gjendet duke "
              "kërkuar</th><td>me "
              "vështirësi</td><td>po</td></tr><tr><th>Është "
              "yti</th><td>jo</td><td>po</td></tr><tr><th>Lexohet nga "
              "asistentët</th><td>jo</td><td>po</td></tr><tr><th>Kushton</th><td>kohë</td><td>para "
              "dhe pastaj kohë</td></tr><tr><th>I mirë për</th><td>të "
              "treguar risi</td><td>të pyetura me "
              "përgjigje</td></tr></tbody></table></div>",
            ]),
            ("Gjëja e parë që nuk e bën dot: të kërkohet", [
                "<p>Kujt shkruan një fustan dhe një qytet në një motor "
                "kërkimi nuk do t'i dalë rrjeti yt i fotove. Motorët lexojnë "
                "faqe, dhe një përshkrim brenda një aplikacioni nuk është "
                "faqe që ata ta peshojnë.</p>",
                "<p>Sociali punon, por vetëm për ata që tashmë dinë të të kërkojnë.</p>",
            ]),
            ("E dyta: të citohet nga një asistent", [
                "<p>Pyet një asistent për një dyqan si i yti dhe përgjigjet "
                "nga tekst që mund ta lexojë e ta verifikojë. Një biznes që "
                "ekziston vetëm brenda një aplikacioni nuk i jep gjë për të "
                "lexuar, ndaj emërton dikë tjetër.</p>",
                "<p>Kjo është më e re dhe po lëviz shpejt. Mësoje para se të bëhet urgjente.</p>",
            ]),
            ("E treta: të jetë e jotja", [
                "<p>Një llogari është hua. Rregullat ndryshojnë, shtrirja "
                "ndryshon, dhe herë pas here llogaria një të martë nuk është "
                "më aty për një arsye që askush nuk do të ta shpjegojë.</p>",
                "<p>Gjithçka mbi një domen tëndin i mbijeton gjithë kësaj, "
                "dhe ky është argumenti për të pasur ku t'i ulësh njerëzit "
                "edhe nëse shikimi ndodh gjetiu.</p>",
            ]),
        ],
        "payoff": "Na dërgo llogarinë dhe çfarë shet, dhe të themi me "
                  "ndershmëri nëse një faqe do t'i nxirrte paratë tashmë.",
        "faq": [
            ("A mund të kem skedë dhe llogari e asnjë faqe?",
             "Për një farë kohe sinqerisht po, dhe për disa zanate "
             "përgjithmonë. Skeda mbulon të gjendurit aty afër dhe llogaria "
             "mbulon të shikuarit. Ajo që nuk e mbulon asnjëra është faqja "
             "që i përgjigjet një pyetjeje me hollësi."),
            ("A më sjell një faqe më shumë ndjekës?",
             "Jo, dhe kush ta premton po ngatërron dy punë të ndryshme. Një "
             "faqe sjell njerëz që po kërkonin atë që shet dhe nuk kishin "
             "dëgjuar kurrë për ty, që është grup krejt tjetër."),
            ("A mund ta tregojë faqja rrjetin tim të Instagramit?",
             "Jo duke e tërhequr drejtpërdrejt. Asgjë në faqet që ndërtojmë "
             "nuk ngarkohet nga dikush tjetër, dhe kjo është pjesë e arsyes "
             "pse janë të shpejta."),
            ("Cila është faqja më e vogël e dobishme?",
             "Një faqe që thotë çfarë shet, ku je, kur je hapur dhe si të të "
             "gjejnë, në gjuhët që përdorin klientët e tu. Është punë vërtet "
             "e vogël dhe është më shumë nga sa kanë shumica e "
             "konkurrentëve."),
            ("Postoj çdo ditë dhe nuk po ecën. A e rregullon një faqe?",
             "Ndoshta jo vetëm. Nëse postimi çdo ditë nuk kthen shitje, "
             "problemi zakonisht është çfarë shet, kujt, ose me çfarë çmimi, "
             "dhe një faqe e ndërtuar mbi atë pyetje nuk e zgjidh."),
        ],
        "related": [("/web-design/", "Faqe interneti"),
                    ("/meta-ads/", "Meta ads")],
    },

    {
        "slug": "what-meta-ads-cost-in-albania",
        "src": "2cbca205",
        "date": "2026-08-22",
        "updated": "2026-08-22",
        "topic": "Meta ads",
        "work": None,
        "service": ("/meta-ads/", "Meta ads"),

        "title": "Sa kushtojnë Meta ads në Shqipëri",
        "h1": "Dy numra, dhe vetëm njëri prej tyre vjen te ne.",
        "summary": "Tarifa dhe buxheti janë dy gjëra të ndara, dhe një "
                   "agjenci që i bashkon në një përqindje të bën të paguash "
                   "më shumë sa më mirë të shkojë.",
        "standfirst": "Gati gjithë ngatërresa me çmimet e reklamave është "
                      "një e vetme: ajo që i paguan atij që i administron "
                      "nuk është ajo që i paguan Metas.",
        "description": "Sa kushtojnë reklamat Facebook dhe Instagram në "
                       "Shqipëri: tarifa fikse e administrimit dhe buxheti "
                       "janë dy numra të ndarë, dhe pse përqindja është "
                       "marrëveshja e gabuar.",
        "og_desc": "Një përqindje mbi shpenzimin e paguan dikë më shumë për "
                   "të shpenzuar më shumë nga paratë e tua. Një tarifë fikse "
                   "jo.",

        "body": [
            ("Dy numrat", [
                "<p>Buxheti shkon te Meta. Blen herët e shfaqura, e vendos "
                "ti, mund ta ndryshosh të martën, dhe nuk kalon nga duart e "
                "askujt tjetër.</p>",
                "<p>Tarifa shkon tek ai që i ndërton dhe i mbikëqyr "
                "fushatat. Paguan shkrimin, shënjestrimin, kontrollin e "
                "përditshëm dhe raportin e ndershëm në fund të muajit.</p>",
            ]),
            ("Pse përqindja është forma e gabuar", [
                "<p>Një agjenci që merr një pjesë të shpenzimit fiton më "
                "shumë kur ti shpenzon më shumë. Kjo bie ndesh drejtpërdrejt "
                "me të vetmen gjë që do ti, që është i njëjti rezultat me më "
                "pak.</p>",
                "<p>Dhe i ndëshkon muajt e mirë. Shet gjithçka dhe ul "
                "buxhetin, dhe ai që të ndihmoi ta shesësh gjithçka paguhet "
                "më pak për këtë. Këtu tarifa është fikse për këtë arsye dhe "
                "për asnjë tjetër.</p>",
            ]),
            ("Çfarë e përcakton tarifën", [
                "<p>Sa fushata punojnë, në sa gjuhë punojnë, dhe nëse "
                "kreativët bëhen apo i sjell ti. Një fushatë në një gjuhë, "
                "me foto që i ke tashmë, është skaji i vogël.</p>",
                "<p>Tri fushata në shqip dhe italisht, me imazhet e bëra "
                "posaçërisht, janë sasi tjetër pune çdo javë të vetme, dhe "
                "çmohen ashtu.</p>",
            ]),
            ("Sa të vësh në buxhet", [
                "<p>Aq sa platforma të mësojë, që në praktikë do të thotë të "
                "mos e ndalësh dhe ta rindezësh. Një buxhet i vogël që ecën "
                "qëndrueshëm ia kalon një më të madhi që ndizet dhe fiket, "
                "sepse çdo rinisje hedh poshtë atë që u mësua.</p>",
                "<p>Nëse shifra që përballon është vërtet e vogël, kjo duhet "
                "thënë me zë para se dikush të marrë tarifë për ta "
                "administruar. Nganjëherë përgjigjja e duhur është ta "
                "shpenzosh në fotografi.</p>",
            ]),
            ("Ku rrjedhin vërtet paratë", [
                "<p>Jo te shënjestrimi. Rrjedhin mes reklamës dhe "
                "përgjigjes: një reklamë në një gjuhë që ulet mbi një faqe "
                "në një tjetër, ose një mesazh që vjen të premten dhe merr "
                "përgjigje të hënën.</p>",
                "<p>Rregulloji ato të dyja para se të ngresh buxhetin. Nuk "
                "kushtojnë asgjë dhe janë ndryshimi mes të paguarit për "
                "vëmendje dhe të paguarit për një vëmendje që pastaj e "
                "lëshon.</p>",
            ]),
        ],
        "payoff": "Na thuaj çfarë shet dhe kujt ia shet, dhe të themi nëse "
                  "reklamat janë fare gjëja e duhur për ty tani për tani.",
        "faq": [
            ("A merrni përqindje nga sa shpenzoj?",
             "Jo, dhe preferojmë ta shpjegojmë pse në vend që thjesht të "
             "themi jo. Një pjesë e shpenzimit na paguan më shumë për të "
             "shpenzuar më shumë nga paratë e tua, që është pikërisht së "
             "prapthi. Tarifa është fikse dhe rri e ndarë nga buxheti në çdo "
             "faturë."),
            ("A mund të bëj reklama pa faqe?",
             "Mundesh, duke i çuar drejt e te një mesazh ose një bisedë "
             "WhatsApp, dhe për disa zanate kthen më mirë se një faqe. Ajo "
             "që humbet është mundësia për të shpjeguar, që ka më shumë "
             "rëndësi sa më shumë kushton gjëja."),
            ("Pas sa kohe e kuptoj nëse punon?",
             "Rreth dy javë ecuri të qëndrueshme për një lexim të parë, dhe "
             "është lexim e jo verdikt. Kush shpall sukses menjëherë po "
             "shikon një numër që nuk është ulur ende."),
            ("Po nëse nuk punon?",
             "Atëherë thuhet, në raport, në muajin që ndodhi. Nëse "
             "përfundimi i ndershëm është se buxheti yt është shumë i vogël "
             "sa t'ia vlejë administrimi, ta themi në vend që ta zbulosh "
             "duke paguar."),
            ("A më duhen foto të reja?",
             "Zakonisht po, dhe zakonisht jo profesionale. Imazhet e gjësë "
             "së vërtetë me dritë dite ia kalojnë atyre të blera sepse bota "
             "e dallon, dhe ndryshimi duket te klikimet shumë përpara se të "
             "duket gjetiu."),
        ],
        "related": [("/meta-ads/", "Meta ads"),
                    ("/web-design/", "Faqe interneti")],
    },

    {
        "slug": "agency-or-freelancer",
        "src": "ce0e088a",
        "date": "2026-08-22",
        "updated": "2026-08-22",
        "topic": "Faqe interneti",
        "work": None,
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Agjenci apo i pavarur?",
        "h1": "Pyetja e vërtetë është kush përgjigjet kur prishet.",
        "summary": "Një krahasim i ndershëm nga një studio që rri më afër të "
                   "pavarurit, përfshirë rastet ku një agjenci më e madhe "
                   "është zgjedhja e duhur.",
        "standfirst": "Të dy mund të të ndërtojnë diçka të mirë. Prishen "
                      "ndryshe, dhe është mes atyre mënyrave që po zgjedh "
                      "vërtet.",
        "description": "Agjenci apo i pavarur për një faqe në Shqipëri: sa "
                       "kushton secili, si prishet secili, dhe pyetjet për "
                       "t'ua bërë të dyve para se të firmosësh gjë.",
        "og_desc": "Ndërtojnë të dy. Prishen ndryshe, dhe prishja është ajo "
                   "që po zgjedh.",

        "body": [
            ("Çfarë të blen një agjenci", [
                "<p>Mbulim. Nëse njëri sëmuret, një tjetër e merr në dorë, "
                "dhe kur një dyqan varet nga të qenit online ai mbulim vlen "
                "para të vërteta.</p>",
                "<p>Merr edhe specialistë, që në një punë të madhe kanë "
                "rëndësi. Ajo që paguan në këmbim është struktura: një zyrë, "
                "një përgjegjës, një shitës, dhe një fillestar që punon "
                "ndërsa një i vjetër firmos.</p>",
              "<div class=\"cmp-wrap\"><table class=\"cmp\"><caption>Çfarë "
              "po blen "
              "vërtet</caption><thead><tr><th></th><th>Agjenci</th><th>Një "
              "person</th></tr></thead><tbody><tr><th>Flet me</th><td>një "
              "menaxher llogarie</td><td>atë që e bën "
              "punën</td></tr><tr><th>Kapaciteti</th><td>disa "
              "veta</td><td>një axhendë e vetme</td></tr><tr><th>Një "
              "ndryshim do</th><td>një radhë</td><td>një "
              "ditë</td></tr><tr><th>Nëse ikin</th><td>vazhdon dikush "
              "tjetër</td><td>puna ndalet</td></tr><tr><th>I "
              "përshtatet</th><td>shumë pjesëve në lëvizje</td><td>një pune "
              "të qartë</td></tr></tbody></table></div>",
            ]),
            ("Çfarë të blen një i pavarur", [
                "<p>Ai që lexoi faqen tënde është ai që e rregullon. Asgjë "
                "nuk shpjegohet dy herë dhe asgjë nuk humbet mes një takimi "
                "dhe punës.</p>",
                "<p>Ajo që rrezikon është një pikë e vetme prishjeje. Një "
                "sëmundje, një ofertë më e mirë, një zhvendosje jashtë "
                "shtetit, dhe personi që mbante gjithçka të faqes tënde nuk "
                "është më aty.</p>",
            ]),
            ("Ku rri kjo studio", [
                "<p>Më afër të dytit, dhe preferojmë ta shkruajmë se ta lëmë "
                "të zbulohet. Ai që lexon faqen tënde ndërton "
                "rregullimin, dhe kjo qëndron e shkruar në faqen kryesore me "
                "qëllim.</p>",
                "<p>Ajo që bëhet kundër rrezikut është pronësia: domeni, "
                "kodi dhe çdo llogari janë në emrin tënd që ditën e parë, "
                "ndaj të ikësh të kushton një bisedë e jo një rindërtim.</p>",
            ]),
            ("Pyetjet për t'ua bërë të dyve", [
                "<p>E kujt janë kodi dhe llogaritë kur mbaron. Kush shkruan "
                "konkretisht. Çfarë ndodh në muajin e shtatë kur nuk është "
                "më emocionuese për askënd. Për çfarë është tarifa mujore, "
                "zë për zë.</p>",
                "<p>Përgjigjet thonë më shumë se portofoli. Një faqe të "
                "bukur mund ta tregojë kushdo; çfarë ndodh kur ndalojnë nuk "
                "di ta thotë kushdo.</p>",
            ]),
        ],
        "payoff": "Na dërgo një ofertë që të kanë bërë dhe çfarë mbulon, dhe "
                  "të themi hapur nëse është çmim i drejtë për atë punë.",
        "faq": [
            ("A kushton gjithmonë më pak një i pavarur?",
             "Zakonisht te fatura dhe jo gjithmonë përgjatë pesë vitesh. Ajo "
             "që i paguan një agjencie është pjesërisht sigurim, dhe "
             "sigurimi janë para të hedhura vetëm deri ditën kur nuk janë. "
             "Shiko totalin, jo numrin e parë."),
            ("Po nëse i pavaruri zhduket?",
             "Ajo është prishja që duhet parashikuar, dhe plani është "
             "pronësia. Nëse domeni dhe llogaritë janë në emrin tënd dhe "
             "kodi është i thjeshtë, një zhvillues tjetër e merr në dorë. "
             "Nëse jo, rindërton nga një pamje ekrani."),
            ("A është më mirë dikush nga vendi?",
             "Vetëm nëse ndihmon punën. Të jesh afër ka rëndësi për fotot "
             "dhe për t'i zënë besë dikujt, dhe nuk ka fare rëndësi për "
             "ndërtimin. Kush nis nga adresa zakonisht i ka mbaruar "
             "argumentet e tjera."),
            ("Si e kuptoj nëse dikush është i zoti?",
             "Hap faqet që ka bërë, nga telefoni, dhe shih nëse hapen dhe "
             "nëse janë ende të sakta. Pastaj kërko në Google bizneset që "
             "rrinë mbi to. Një imazh portofoli tregon se di të vizatojë; "
             "një faqe e gjallë tregon pjesën tjetër."),
            ("A refuzoni punë?",
             "Po, dhe zakonisht për një nga dy arsye: buxheti është shumë i "
             "vogël sa ta bëjmë si duhet, ose gjëja që na kërkohet nuk e "
             "zgjidh problemin që na përshkruan. Ta dëgjosh tani kushton më "
             "pak se në muajin e tretë."),
        ],
        "related": [("/web-design/", "Faqe interneti"),
                    ("/seo/", "SEO dhe kërkimi lokal")],
    },

    {
        "slug": "what-a-website-audit-contains",
        "src": "cc168bb4",
        "date": "2026-08-22",
        "updated": "2026-08-22",
        "topic": "Kërkim lokal",
        "work": None,
        "service": ("/seo/", "SEO dhe kërkimi lokal"),

        "title": "Çfarë përmban një auditim falas",
        "h1": "Çfarë ka brenda atij falas, dhe çfarë nuk ka.",
        "summary": "Vetë dokumenti, seksion për seksion, që askush të mos "
                   "japë një adresë email për të zbuluar çfarë vjen.",
        "standfirst": "Ofrohet falas në çdo faqe të kësaj faqeje, gjë që "
                      "është arsye për ta përshkruar në vend që ta lësh si "
                      "fjalë.",
        "description": "Çfarë përmban vërtet një auditim falas: shpejtësia, "
                       "struktura, skeda në hartë, çfarë bëjnë konkurrentët, "
                       "dhe në çfarë radhe të rregullohen gjërat. Dhe çfarë "
                       "nuk përmban.",
        "og_desc": "Ofrohet falas në çdo faqe. Ja përmbajtja e vërtetë, para "
                   "se të japësh një adresë email.",

        "body": [
            ("Si qëndron krahasuar me të tjerët, që është pjesa që ka rëndësi", [
                "<p>Faqja jote e vetme është një listë mendimesh. Faqja jote "
                "pranë tri bizneseve që sot rrinë mbi ty është një plan, "
                "sepse tregon cilat dallime janë të vërteta dhe cilat janë "
                "estetike.</p>",
                "<p>Ndaj seksioni i parë është krahasimi, dhe radha e "
                "gjithçkaje që vjen pas del prej andej dhe jo prej një liste "
                "të përgjithshme.</p>",
            ]),
            ("Nëse një makinë arrin të të lexojë", [
                "<p>Për çfarë thotë se flet secila faqe, nëse përshkrimi i "
                "strukturuar përkon me atë të dukshmin, dhe nëse fjalët që "
                "dikush do të shkruante dalin gjëkundi në faqe.</p>",
                "<p>Këtu humbasin gati të gjitha faqet e vogla, dhe "
                "zakonisht jo për pak. Një menu brenda një fotoje dhe një "
                "shërbim i pashkruar kurrë janë të padukshëm njësoj.</p>",
            ]),
            ("Shpejtësia, e matur dhe jo e hamendësuar", [
                "<p>Nga telefoni, në një lidhje normale, që është aty ku "
                "ndodhet vërtet klienti. Një faqe që hapet për një sekondë "
                "në një laptop zyre mund të dojë gjashtë në një autobus në "
                "Durrës.</p>",
                "<p>Numri ka rëndësi sepse Google e publikon si faktor "
                "renditjeje, dhe sepse njerëzit ikin.</p>",
            ]),
            ("Skeda në hartë, fushë për fushë", [
                "<p>Kategoritë, oraret, fotot, pyetjet dhe vlerësimet, të "
                "shënuara si të bëra ose bosh. Është gjëja që kushton më pak "
                "në gjithë listën dhe ajo që më shpesh lihet në një të "
                "tretën.</p>",
            ]),
            ("Çfarë nuk përmban", [
                "<p>Një premtim renditjeje, një notë mbi njëqind e veshur si "
                "diagnozë, ose një listë me dyqind paralajmërime të "
                "parëndësishme vënë aty për t'u dukur e plotë.</p>",
                "<p>Dhe nuk përmban shtytje për të blerë. Nëse përfundimi i "
                "ndershëm është se skeda është gjithë puna dhe një faqe nuk "
                "të duhet ende, kjo është ajo që thotë faqja e fundit.</p>",
            ]),
        ],
        "payoff": "Na dërgo adresën dhe merr vetë dokumentin, që është "
                  "argument më i mirë se çdo përshkrim i tij.",
        "faq": [
            ("A është vërtet falas?",
             "Po, dhe nuk duhet asnjë telefonatë për ta marrë. Vjen si "
             "dokument që mund ta lexosh, ta mbash dhe t'ia japësh dikujt "
             "tjetër, përfshirë një studio tjetër nëse preferon që punën ta "
             "bëjë ajo."),
            ("Sa kohë do të mbërrijë?",
             "Brenda 24 orëve. Kjo qëndron e shkruar në formular, në "
             "konfirmim dhe në përgjigje, dhe kontrolli automatik i kësaj "
             "faqeje e ndal ndërtimin nëse ato të tria nuk thonë të njëjtën "
             "gjë."),
            ("E shikoni ju apo një program?",
             "Të dy, me këtë radhë autoriteti. Mjetet masin sepse e bëjnë më "
             "mirë, dhe një njeri vendos çfarë ka rëndësi dhe çfarë të "
             "shpërfillet, sepse mjetet në këtë janë të tmerrshme."),
            ("Po nëse faqja ime është vërtet në rregull?",
             "Atëherë dokumenti e thotë dhe është shumë më i shkurtër. Ka "
             "ndodhur, dhe të shpikësh punë për të justifikuar ushtrimin do "
             "të kushtonte në besim më shumë se sa do të fitonte puna."),
            ("A do të më shkruani vazhdimisht pastaj?",
             "Jo. Një përgjigje me dokumentin, dhe një mesazh i vetëm pas "
             "tij nëse brenda ke bërë një pyetje. Nuk ka sekuencë dhe nuk ka "
             "listë, dhe prandaj formulari kërkon kaq pak."),
        ],
        "related": [("/seo/", "SEO dhe kërkimi lokal"),
                    ("/geo/", "Kërkimi me AI")],
    },

    {
        "slug": "how-to-choose-a-web-designer",
        "src": "373479d5",
        "date": "2026-08-22",
        "updated": "2026-08-22",
        "topic": "Faqe interneti",
        "work": None,
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Si të zgjedhësh kë të ta bëjë faqen",
        "h1": "Gjashtë pyetje, dhe si tingëllon një përgjigje e keqe.",
        "summary": "Si ta kuptosh, para se t'i paguash dikujt, nëse faqja që "
                   "merr do të jetë ende e jotja dhe ende funksionale pas dy "
                   "vitesh.",
        "standfirst": "Gati të gjithë e zgjedhin për herë të parë, përballë "
                      "dikujt që e bën për të katërqindtën.",
        "description": "Si të zgjedhësh kë të ta bëjë faqen në Shqipëri: "
                       "gjashtë pyetjet para se të paguash, si tingëllon një "
                       "përgjigje e keqe, dhe kontrollet që i bën vetë "
                       "brenda dhjetë minutash.",
        "og_desc": "Gjashtë pyetje. Përgjigjet thonë më shumë se çdo "
                   "portofol.",

        "body": [
            ("Pyet e kujt do të jetë", [
                "<p>Domeni, kodi, strehimi dhe çdo llogari duhet të jenë në "
                "emrin tënd që ditën e parë. Një përgjigje e mirë vjen "
                "menjëherë dhe është paksa e habitur që e pyete.</p>",
                "<p>Një e keqe të shpjegon pse është më e thjeshtë t'i "
                "mbajnë ata. Më e thjeshtë është e vërtetë, dhe është më e "
                "thjeshtë vetëm për njërin nga ju të dy.</p>",
            ]),
            ("Pyet çfarë blen tarifa mujore", [
                "<p>Shpesh ka një të vërtetë: strehim, një licencë, një "
                "platformë. Kërkoji ta zbërthejë zë për zë, dhe pyet çfarë i "
                "ndodh faqes nëse ndalon së paguari.</p>",
                "<p>Nëse përgjigjja është se faqja bie, po merr me qira. "
                "Mund të jetë edhe marrëveshje e mirë, por duhet ta dish se "
                "po e bën.</p>",
            ]),
            ("Pyet të shohësh një nga telefoni", [
                "<p>Jo pamjen e një faqeje, faqen. Hape nga telefoni yt me "
                "internet celular dhe numëro sekondat. Gati të gjithë ata që "
                "do të shohin biznesin tënd do të bëjnë pikërisht këtë.</p>",
                "<p>Pastaj kërko atë biznes me emër dhe shih nëse del. "
                "Dikush klientët e të cilit nuk gjenden ka ndërtuar gjëra të "
                "hijshme.</p>",
            ]),
            ("Pyet kush shkruan konkretisht", [
                "<p>Kush i shkruan fjalët, kush i bën fotot, dhe kush do të "
                "përgjigjet ende në muajin e shtatë. Studiot shesin me një të vjetër dhe dorëzojnë me dikë tjetër. Pyet cilin prej të dyve do të kesh.</p>",
            ]),
            ("Pyet çfarë ndodh kur do të ndryshosh një çmim", [
                "<p>Nëse përgjigjja përfshin t'u shkruash atyre, çmimet e "
                "tua do të vjetërohen, sepse ato të gjithëve vjetërohen. Do "
                "të mund ta ndryshosh një numër nga telefoni, në dyqan.</p>",
                "<p>Kjo pyetje e vetme parashikon më shumë bezdi të ardhshme "
                "se çdo tjetër e listës.</p>",
            ]),
            ("Pyet çfarë nuk bëjnë", [
                "<p>Kush bën gjithçka, për të gjithë, me çdo buxhet, po "
                "përshkruan një faqe shitjeje dhe jo një biznes. Një "
                "përgjigje e vërtetë emërton diçka që e refuzojnë dhe thotë "
                "pse.</p>",
            ]),
        ],
        "payoff": "Na dërgo një ofertë që ke marrë dhe të themi cilave nga "
                  "të gjashtat i përgjigjet dhe cilat i shmang.",
        "faq": [
            ("Sa duhet të pres të paguaj?",
             "Aq sa dikush të paguhet si duhet për ditët që duhen, dhe jo më "
             "shumë. Atë e lëvizin numri i faqeve, numri i gjuhëve, dhe nëse "
             "duhet të mbajë gjendje ose rezervime. Kush jep çmim pa e parë "
             "faqen tënde po hamendëson."),
            ("A është shabllon një shenjë e keqe?",
             "Jo në vetvete. Një shabllon i zgjedhur mirë që hapet shpejt "
             "dhe thotë gjënë e duhur ia kalon një pune me porosi që nuk bën "
             "as njërën as tjetrën. Bëhet shenjë e keqe kur ta shesin si me "
             "porosi."),
            ("A duhet të paguaj gjithçka paraprakisht?",
             "Jo, dhe pak njerëz të arsyeshëm do ta kërkojnë. Diçka në "
             "fillim dhe diçka në fund është normale. Gjithçka para se të "
             "ekzistojë gjë e vë rrezikun krejt mbi atë që di më pak."),
            ("Po nëse atë që kam tashmë e urrej?",
             "Ndodh shpesh, dhe rrallë është përfundimtare. Gati gjithmonë "
             "faqet mbeten dhe riparohet vetëm ajo që pengon të gjenden, që "
             "është punë shumë më e vogël se të nisësh nga e para."),
            ("A më duhet kontratë?",
             "Të duhet diçka me shkrim që thotë e kujt është çfarë, çfarë "
             "dorëzohet dhe sa kushton. Nuk duhet të jetë e gjatë. Duhet të "
             "ekzistojë para se të lëvizin paratë."),
        ],
        "related": [("/web-design/", "Faqe interneti"),
                    ("/systems/", "Software me porosi")],
    },

    {
        "slug": "do-i-need-a-new-website-or-a-fix",
        "src": "260c5d13",
        "date": "2026-08-22",
        "updated": "2026-08-22",
        "topic": "Faqe interneti",
        "work": None,
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Faqe e re, apo riparim?",
        "h1": "Shumica e faqeve që duam t'i bëjmë nga e para vetëm duhen "
              "riparuar.",
        "summary": "Si ta kuptosh nëse ajo që nuk të pëlqen është dizajni "
                   "apo instalimi, sepse vetëm njëra prej tyre kërkon të "
                   "nisësh nga e para.",
        "standfirst": "Të rindërtosh është përgjigjja e shtrenjtë dhe "
                      "zakonisht ajo e gabuara. Ja si ta kuptosh para cilës "
                      "prej të dyjave je.",
        "description": "Faqe e re apo riparim i asaj që ke? Si ta kuptosh "
                       "nëse problemi është dizajni apo instalimi, dhe pse "
                       "rindërtimi është zakonisht përgjigjja e shtrenjtë e "
                       "gabuar.",
        "og_desc": "Rindërtimi hedh poshtë atë që faqet kishin fituar. "
                   "Zakonisht problemi është instalimi.",

        "body": [
            ("Pyetja që askush nuk e bën i pari", [
                "<p>Çfarë nuk shkon vërtet. Jo çfarë nuk të pëlqen ta "
                "shohësh, por çfarë dështon: askush nuk e gjen, ose e gjejnë "
                "dhe ikin, ose nuk mund të ndryshosh një çmim pa i rënë "
                "dikujt në telefon.</p>",
                "<p>Janë tri prishje të ndryshme me tri riparime të "
                "ndryshme, dhe vetëm njëra prej të trejave zgjidhet me një "
                "dizajn të ri.</p>",
              "<div class=\"cmp-wrap\"><table class=\"cmp\"><caption>Cilën "
              "prej të dyjave "
              "ke</caption><thead><tr><th></th><th>Riparim</th><th>Rindërtim</th></tr></thead><tbody><tr><th>Do</th><td>ditë</td><td>javë</td></tr><tr><th>Ruan "
              "pozicionin</th><td>po</td><td>në rrezik</td></tr><tr><th>I "
              "duhur kur</th><td>përmbajtja dhe shpejtësia</td><td>platforma "
              "e bllokon</td></tr><tr><th>Kushton</th><td>një "
              "pjesë</td><td>punën e plotë</td></tr><tr><th>I gabuar "
              "kur</th><td>poshtë nuk punon asgjë</td><td>themelet "
              "mbajnë</td></tr></tbody></table></div>",
            ]),
            ("Riparimi zakonisht mjafton", [
                "<p>Nëse faqet thonë pak a shumë gjërat e duhura dhe adresat "
                "janë të njëjtat prej një kohe, mbajtja e tyre vlen para të "
                "vërteta. Ajo që kanë fituar është ngjitur me ato adresa, jo "
                "me dizajnin.</p>",
                "<p>Ajo që riparohet rri poshtë: shpejtësia, struktura, "
                "fjalët që lexon një makinë, dhe skeda. Asgjë prej tyre nuk "
                "i kërkon askujt të rivizatojë një faqe.</p>",
            ]),
            ("Kur rindërtimi është vërtet i duhuri", [
                "<p>Kur platforma i bën të pamundura riparimet e nevojshme, "
                "kur nuk lexohet dot nga telefoni, ose kur biznesi që "
                "përshkruan nuk ekziston më.</p>",
                "<p>Një dyqan që tani shet diçka tjetër ka problem "
                "përmbajtjeje që asnjë riparim nuk e arrin. Ai është "
                "rindërtim, dhe duhet quajtur ashtu.</p>",
            ]),
            ("Sa kushton ta hedhësh", [
                "<p>Një rindërtim i zeron adresat nëse dikush nuk tregohet i "
                "kujdesshëm, dhe çdo adresë që ndryshon pa një ridrejtim "
                "humbet atë që kishte fituar.</p>",
                "<p>Kjo është pjesa që agjencitë e kapërcejnë kur ofertojnë "
                "një rindërtim, sepse është e padukshme derisa trafiku bie "
                "muajin pas nisjes.</p>",
            ]),
        ],
        "payoff": "Na dërgo adresën dhe të themi cilën nga të tri prishjet "
                  "ke, dhe nëse duhet rindërtim apo riparim.",
        "faq": [
            ("Si ta di nëse faqja ime është shumë e vjetër?",
             "Mosha nuk është matësi. Hape nga telefoni: nëse hapet para se "
             "të mërzitesh dhe e lexon pa e zmadhuar me gishta, nuk është "
             "shumë e vjetër. Nëse nuk ndryshon dot vetë një çmim, ai është "
             "problemi i vërtetë dhe nuk ka lidhje me moshën."),
            ("Ai që ma bëri thotë se duhet rindërtuar. Gabon?",
             "Jo detyrimisht, dhe mund të ketë të drejtë për arsye që i ka "
             "shpjeguar keq. Pyete cilën nga të tri prishjet e zgjidh. Nëse "
             "përgjigjja është vetëm se do të duket më mirë, po blen një "
             "pamje."),
            ("Nëse rindërtoj, humbas pozicionin në Google?",
             "Mundesh, dhe është vetëgoli më i zakonshëm i këtij zanati. Çdo "
             "adresë që ndryshon do një ridrejtim drejt zëvendësueses. E "
             "bërë si duhet humbja është e vogël dhe kalimtare; e kapërcyer "
             "fare, nuk është as njëra as tjetra."),
            ("A punoni mbi çka të bërë nga një studio tjetër?",
             "Po, dhe pjesa më e madhe e punës këtu është pikërisht ajo. "
             "Nëse platforma i bën të pamundura riparimet e nevojshme e "
             "themi që në fillim, në vend që të faturojmë çdo muaj për punë "
             "që ajo nuk e lejon."),
            ("Çfarë përfshin zakonisht një riparim?",
             "Të lexosh çfarë ka, të rregullosh atë që pengon të gjendet, të "
             "shkruash faqet që u përgjigjen pyetjeve që askush nuk i "
             "përgjigji, dhe të mbarosh skedën. Gati asgjë nuk duket, dhe "
             "prandaj shitet lirë."),
        ],
        "related": [("/web-design/", "Faqe interneti"),
                    ("/seo/", "SEO dhe kërkimi lokal")],
    },

    {
        "slug": "why-my-website-gets-no-visitors",
        "src": "3a830b1c",
        "date": "2026-08-22",
        "updated": "2026-08-22",
        "topic": "Kërkim lokal",
        "work": None,
        "service": ("/seo/", "SEO dhe kërkimi lokal"),

        "title": "Pse faqja ime nuk ka vizitorë",
        "h1": "Një faqe për të cilën nuk i është thënë askujt është dyqan pa "
              "derë.",
        "summary": "Pesë shkaqet e zakonshme, në radhën që ia vlen të "
                   "kontrollohen, duke nisur nga ai që nuk kushton asgjë ta "
                   "përjashtosh.",
        "standfirst": "Të kesh një faqe dhe të jesh i gjendshëm janë dy "
                      "blerje të ndryshme, dhe shumë veta kanë bërë vetëm të "
                      "parën.",
        "description": "Pse një faqe nuk merr vizitorë: pesë shkaqet e "
                       "zakonshme në radhën që ia vlen të kontrollohen, duke "
                       "nisur nga ai që nuk kushton asgjë ta përjashtosh.",
        "og_desc": "Të kesh një faqe dhe të jesh i gjendshëm janë dy blerje "
                   "të ndryshme. Shumica bënë vetëm të parën.",

        "body": [
            ("Kontrollo së pari nëse mund të indeksohet fare", [
                "<p>Një numër befasues faqesh po u thonë motorëve të "
                "kërkimit të rrinë larg, zakonisht nga një cilësim i lënë "
                "ndezur që kur faqja ishte në ndërtim dhe kurrë i fikur.</p>",
                "<p>Ta përjashtosh nuk kushton asgjë dhe shpjegon rastet më "
                "ekstreme, ato ku faqen nuk e gjen as emri i biznesit.</p>",
            ]),
            ("Askush nuk ka shkruar kurrë çfarë shet", [
                "<p>Faqe plot mirëseardhje e filozofi dhe pa asgjë që "
                "emërton gjënë që dikush do të shkruante. Nëse fjalët nuk "
                "janë në faqe, nuk ka çfarë të përputhet.</p>",
                "<p>Ky është shkaku më i zakonshëm me diferencë, dhe më i "
                "liri për t'u rregulluar sepse është shkrim dhe jo "
                "ndërtim.</p>",
            ]),
            ("Je i ri, dhe kjo nuk është faj", [
                "<p>Një faqe e botuar rishtazi nuk është peshuar ende kundër "
                "askujt. Diapazoni i ndershëm para se rezultatet e zakonshme "
                "të lëvizin është gjashtë deri në dymbëdhjetë muaj, dhe "
                "asgjë nuk e shkurton.</p>",
                "<p>Ajo që mund ta fitosh më herët është harta, sepse as "
                "konkurrentët nuk e kanë mbaruar të tyren.</p>",
            ]),
            ("Është shumë e ngadaltë në lidhjen që përdor bota", [
                "<p>Jo lidhja e zyrës tënde. Një telefon me internet "
                "celular, në autobus. Nëse faqja nuk ka dalë kur dikush ngre "
                "sytë, ai ka ikur, dhe asnjë sasi shkrimi nuk e kthen.</p>",
            ]),
            ("Po garon për fjalët e gabuara", [
                "<p>Të ndjekësh frazën më të gjerë të mundshme kundër gjithë "
                "vendit është bast i humbur për një biznes të vogël. Fjalët që sjellin punë janë më të gjata, më të ngushta dhe më afër.</p>",
                "<p>Dikush që shkruan saktësisht atë që do, në qytetin ku je "
                "ti, vlen më shumë se njëqind që shkruajnë diçka të "
                "paqartë.</p>",
            ]),
        ],
        "payoff": "Na dërgo adresën dhe të themi cila nga të pesta po të "
                  "ndodh vërtet.",
        "faq": [
            ("Si kontrolloj nëse Google e di fare që faqja ime ekziston?",
             "Kërko emrin e saktë të biznesit tënd plus qytetin. Nëse nuk "
             "del asgjë e jotja, problemi është indeksimi ose skeda dhe jo "
             "konkurrenca, dhe ai është riparim tjetër, zakonisht më i "
             "shpejtë."),
            ("Kam vizitorë por asnjë kërkesë. I njëjti problem?",
             "Jo, problem i kundërt, dhe lajm më i mirë. Trafik që vjen dhe "
             "ikën do të thotë se të gjejnë dhe nuk i bind, gjë që ka të "
             "bëjë me çfarë thotë faqja dhe sa lehtë kontaktohesh."),
            ("A e ndihmon faqen postimi në rrjete sociale?",
             "Pak, tërthorazi, dhe më pak nga sa shpresohet. Ato lidhje janë "
             "kryesisht nofollow. Ia vlen të bëhet sepse njerëzit i lexojnë, "
             "jo sepse motorët i peshojnë shumë."),
            ("A duhet të paguaj reklama derisa të ecë?",
             "Është urë e arsyeshme nëse marzhet e mbajnë, dhe është gjëja "
             "për të cilën reklamat janë vërtet të mira. Vetëm mos e "
             "ngatërro me punën e ngadaltë: ditën që ndalon së paguari, ai "
             "trafik mbaron."),
            ("A është faqja ime shumë e vogël për t'u renditur?",
             "Matësi nuk është madhësia, është të përgjigjesh për diçka. Një "
             "faqe me pesë faqe që u përgjigjet pesë pyetjeve të vërteta ia "
             "kalon një me dyzet që nuk i përgjigjet asnjërës, dhe është "
             "shumë më e lehtë për t'u ndërtuar."),
        ],
        "related": [("/seo/", "SEO dhe kërkimi lokal"),
                    ("/web-design/", "Faqe interneti")],
    },

    {
        "slug": "seo-for-a-new-business",
        "src": "cd64cfd2",
        "date": "2026-08-22",
        "updated": "2026-11-19",
        "topic": "Kërkim lokal",
        "work": "iglisi-watch",
        "service": ("/seo/", "SEO dhe kërkimi lokal"),

        "title": "SEO për një biznes të porsahapur",
        "h1": "Të nisësh nga hiçi është pozicion, jo disavantazh.",
        "summary": "Çfarë të bësh në tre muajt e parë, me radhë, kur askush "
                   "nuk ka dëgjuar për ty dhe faqja u botua javën e kaluar.",
        "standfirst": "Gjithçka këtu u bë për një dyqan që në maj nuk kishte "
                      "faqe, ndaj radha është ajo që u përdor vërtet.",
        "description": "SEO për një biznes të porsahapur në Shqipëri: çfarë "
                       "të bësh në tre muajt e parë, me radhë, me numrat e "
                       "vërtetë që nxori një dyqan nga hiçi.",
        "og_desc": "Një dyqan shkoi nga asnjë faqe në 900 klikime nga qershori "
                   "në gusht 2026. Kjo është radha në të cilën u bë.",

        "body": [
            ("Java e parë është skeda, jo faqja", [
                "<p>Profili në hartë është falas, është gjëja që lëviz më "
                "shpejt, dhe shumica e konkurrentëve të tu kanë plotësuar "
                "rreth një të tretën e tij. Ai hendek është avantazhi më i "
                "lirë që gjendet për këdo që nis sot.</p>",
                "<p>Kategoritë, çdo shërbim i emërtuar, orare të vërteta, "
                "foto të vendit të vërtetë, dhe pyetjet që të bëjnë në "
                "telefon, të përgjigjura aty.</p>",
            ]),
            ("Pastaj shkruaj faqet që askush tjetër nuk i bëri", [
                "<p>Jo një faqe kryesore që thotë mirë se vini. Një faqe për "
                "çdo gjë që shet, e emërtuar si do ta emërtonte një klient, "
                "në gjuhën që do të përdorte.</p>",
                "<p>Të qenit i ri këtu ndihmon: nuk ka gjë për të zhbërë, "
                "asnjë strukturë të vjetër për t'i ranë përqark, dhe asnjë "
                "debat se cila faqe duhet të ndryshojë.</p>",
            ]),
            ("Kërko vlerësime nga klientët e parë që të vijnë", [
                "<p>Grushti i parë ka më shumë rëndësi se çdo grusht i "
                "mëvonshëm, sepse nga zero në pesë është kërcim më i madh se "
                "nga njëzet në njëzet e pesë. Kërkoji në çastin kur dikush "
                "është ende aty duke e thënë.</p>",
            ]),
            ("Prit formën, jo një vijë të drejtë", [
                "<p>Një dyqan orësh këtu në maj nuk kishte faqe. Në "
                "tremujorin që pasoi, nga 2 qershori deri më 30 gusht 2026, kërkimi i solli 900 klikime me pozicion "
                "mesatar 8,8, që është fundi i faqes së parë dhe jo "
                "maja.</p>",
                "<p>Javët e fundit të atij tremujori sollën më shumë se të "
                "parat. Rrafsh, rrafsh, pastaj një ngjitje, dhe ta dish "
                "paraprakisht është ajo që i ndal njerëzit të dorëzohen në "
                "javën e gjashtë.</p>",
            ]),
            ("Çfarë të mos blesh në muajt e parë", [
                "<p>Lidhje nga kush i shet, një tarifë mujore për një faqe "
                "me katër faqe, ose një garanci vendi të parë. Asnjëra nga "
                "të tria nuk i mbijeton kontaktit me mënyrën si punon "
                "vërtet.</p>",
            ]),
        ],
        "payoff": "Na thuaj çfarë sapo ke hapur dhe të themi gjënë e parë që "
                  "ia vlen të bëhet, që zakonisht është falas.",
        "faq": [
            ("A është një domen i ri disavantazh?",
             "Lehtë, dhe më pak nga sa frikësohesh. Ajo që ka rëndësi është "
             "se asgjë prej tij nuk është ende e ngulitur, dhe kjo vlen për "
             "çdo biznes të ri. Është nisje më e ngadaltë, jo ndëshkim."),
            ("A të blej më mirë një domen të vjetër?",
             "Jo. Një domen i vjetër mbart atë që bëri më parë, dhe shpesh "
             "është barrë aq sa pasuri. Do të bleje historinë e dikujt "
             "tjetër pa mundur ta lexosh si duhet."),
            ("Sa duhet të shpenzojë për këtë një biznes i ri?",
             "Nis nga gjysma falas dhe shih çfarë bën. Kush i kërkon një "
             "biznesi të ri një shifër mujore të madhe para se skeda të jetë "
             "mbaruar po shet para se të ketë diagnostikuar."),
            ("Po nëse nuk kam klientë për t'u kërkuar vlerësime?",
             "Atëherë ajo është puna e parë, dhe nuk është problem kërkimi. "
             "Kërkimi sjell njerëz që tashmë po kërkojnë; nuk mund të "
             "krijojë një kërkesë që ende nuk ekziston."),
            ("A mund t'i bëj vetë hapat e parë?",
             "Po, dhe duhet. Skeda është një pasdite dhe nuk ka nevojë të "
             "paguhet askush. Fut dikë kur shkrimi dhe struktura fillojnë të "
             "të kushtojnë më shumë kohë se sa vlejnë për ty."),
        ],
        "related": [("/seo/", "SEO dhe kërkimi lokal"),
                    ("/geo/", "Kërkimi me AI")],
    },

    {
        "slug": "how-to-get-google-reviews",
        "src": "196161ea",
        "date": "2026-08-22",
        "updated": "2026-08-22",
        "topic": "Kërkim lokal",
        "work": None,
        "service": ("/seo/", "SEO dhe kërkimi lokal"),

        "title": "Si të marrësh vlerësime në Google",
        "h1": "Gati të gjithë do të linin një. Gati askush nuk ftohet.",
        "summary": "Mekanika: kur të kërkosh, çfarë fjalësh të përdorësh, "
                   "çfarë nuk lejohet të bësh, dhe si ta zvogëlosh gjithçka "
                   "në një prekje.",
        "standfirst": "Është pjesa që çdo biznes e di se duhet ta bëjë dhe "
                      "për të cilën gati asnjëri nuk ka metodë.",
        "description": "Si të marrësh vlerësime në Google: kur të kërkosh, "
                       "çfarë të thuash, çfarë është e ndaluar, dhe si ta "
                       "bësh lënien e një vlerësimi punë e një prekjeje.",
        "og_desc": "Gati të gjithë do të linin një. Gati askujt nuk i kërkohet.",

        "body": [
            ("Zvogëloje në një prekje para se t'i kërkosh kujtdo", [
                "<p>Profili yt ka një lidhje të shkurtër bërë pikërisht për "
                "këtë. Gjeje, ruaje, dhe vëre aty ku tashmë flet me "
                "klientët: te firma e mesazheve, te fatura, një kartë e "
                "vogël pranë arkës.</p>",
                "<p>T'i kërkosh dikujt të të kërkojë, të gjejë skedën e "
                "duhur dhe të zbresë deri te butoni i humbet gati të gjithë. "
                "Lidhja heq katër hapa.</p>",
            ]),
            ("Çasti ka më shumë rëndësi se fjalët", [
                "<p>Dritarja është e ngushtë dhe duket qartë kur je brenda "
                "saj: puna mbaroi, gjëja funksionon, dhe personi është "
                "dukshëm i lehtësuar ose i gëzuar. Aty kërkohet.</p>",
                "<p>Një mesazh dy javë më vonë i arrin dikujt që ka shkuar "
                "përpara dhe që tani ndërpritet për një nder.</p>",
            ]),
            ("Çfarë të thuash konkretisht", [
                "<p>Shkurt, saktë dhe ndershëm për arsyen pse të duhet. "
                "Diçka si: jemi dyqan i vogël dhe vlerësimet janë mënyra si "
                "na gjen bota këtu, a do të të vinte keq të lije një, është "
                "një minutë.</p>",
                "<p>Të përmendësh çfarë bëre i ndihmon ta shkruajnë. "
                "Përballë një kutie bosh njerëzit ngrijnë, dhe shkrijnë kur "
                "u kujtohet çfarë ndodhi.</p>",
            ]),
            ("Çfarë nuk të lejohet të bësh", [
                "<p>Nuk mund t'i paguash, të bësh zbritje në këmbim, as t'i "
                "vësh në short. Dhe nuk mund t'ua kërkosh vetëm klientëve që "
                "i mendon të kënaqur, gjë që quhet filtrim dhe është kundër "
                "rregullave.</p>",
                "<p>Nuk janë hollësi teknike. Vlerësimet e blera ose të "
                "filtruara hiqen me grupe, dhe të humbasësh njëzet "
                "përnjëherë duket shumë më keq se të mos i kesh pasur "
                "kurrë.</p>",
            ]),
            ("Një i keq nuk është katastrofë", [
                "<p>Një profil vetëm me pesë yje duket i organizuar. Një "
                "ankesë e ndershme mes atyre të mirave i bën të besueshme të "
                "mirat.</p>",
                "<p>Përgjigju shkurt, pa u zënë, dhe thuaj çfarë ndryshoi. "
                "Kush lexon pas po vendos nëse je lloji i biznesit që e "
                "trajton mirë një problem.</p>",
            ]),
        ],
        "payoff": "Nëse nuk e gjen lidhjen tënde për vlerësime, na dërgo "
                  "emrin e biznesit dhe ta gjejmë ne.",
        "faq": [
            ("Sa më duhen?",
             "Aq sa të dukesh biznes i gjallë, që janë më pak nga sa "
             "frikësohesh. Të kalosh nga zeroja në një grusht ndryshon më "
             "shumë se çdo hop i mëvonshëm, dhe freskia ka rëndësi, ndaj një "
             "zakon i ngadaltë ia kalon një rrëmuje."),
            ("A mund t'ua kërkoj miqve dhe familjes?",
             "Vetëm nëse kanë qenë vërtet klientë. Një vlerësim nga dikush "
             "që nuk ka blerë kurrë asgjë është i rremë, dhe profile pa "
             "veprimtari tjetër dhe të gjithë nga i njëjti qytet janë "
             "pikërisht modeli që bie në sy."),
            ("Më lanë një vlerësim që nuk është i vërtetë. Tani?",
             "Mund ta raportosh, dhe ndonjëherë ikën. Merre si të mirëqenë "
             "që mbetet, dhe përgjigju publikisht me qetësi dhe me faktet. "
             "Një përgjigje e matur nën një vlerësim të padrejtë bind më "
             "shumë se heqja e tij."),
            ("A duhet t'u përgjigjem edhe atyre të mirave?",
             "Shkurt, po. Tregon se aty ka dikë, dhe kushton një fjali. "
             "Shmang ngjitjen e të njëjtit faleminderit nën secilin: duket i "
             "automatizuar dhe e prish qëllimin."),
            ("A shërbejnë vlerësimet vetëm për hartën?",
             "Shërbejnë për vendimin, që është pjesa që paguan. Kush "
             "krahason dy dyqane po lexon vlerësime më shumë se faqe, dhe "
             "ato ushqejnë edhe atë që thonë asistentët për ty kur dikush "
             "pyet."),
        ],
        "related": [("/seo/", "SEO dhe kërkimi lokal"),
                    ("/geo/", "Kërkimi me AI")],
    },

    {
        "slug": "what-is-ai-search",
        "src": "e014a702",
        "date": "2026-08-22",
        "updated": "2026-08-22",
        "topic": "Kërkimi me AI",
        "work": None,
        "service": ("/geo/", "Kërkimi me AI"),

        "title": "Çfarë është vërtet kërkimi me AI",
        "h1": "Dikush bën një pyetje dhe merr tre emra, jo dhjetë lidhje.",
        "summary": "Çfarë ndryshoi, çfarë do të thotë për një biznes të "
                   "vogël, dhe kufijtë e ndershëm të asaj që mund të bëjë "
                   "kushdo.",
        "standfirst": "Shkruar për dikë që e ka dëgjuar shprehjen dhe dyshon "
                      "me të drejtë se është kryesisht zhurmë.",
        "description": "Çfarë do të thotë kërkimi me AI për një biznes të "
                       "vogël: si i zgjedhin asistentët bizneset që "
                       "përmendin, çfarë mund të ndikosh, dhe çfarë nuk "
                       "premton dot askush.",
        "og_desc": "Dhjetë lidhje blu u bënë tre emra. Të jesh një nga të "
                   "tre është gjithë loja.",

        "body": [
            ("Ndryshimi me një fjali", [
                "<p>Një motor kërkimi të jep një listë dhe të lë të "
                "zgjedhësh. Një asistent e lexon listën për ty dhe "
                "përgjigjet me dy a tre emra.</p>",
                "<p>Gjithçka tjetër rrjedh prej andej. Pozicioni "
                "njëmbëdhjetë dikur do të thoshte një rrëke vizitorësh; "
                "brenda një përgjigjeje që përmend tre biznese nuk do të "
                "thotë fare asgjë.</p>",
            ]),
            ("Nga vijnë përgjigjet", [
                "<p>Nga tekst që mund të lexohet e të verifikohet. Faqe që "
                "thonë qartë çfarë është një biznes, ku ndodhet dhe çfarë "
                "shet, plus ajo që kanë shkruar të tjerët për të diku "
                "gjetiu.</p>",
                "<p>Dhe prandaj një biznes që jeton vetëm brenda një "
                "llogarie sociale këtu është i padukshëm: nuk ka çfarë të "
                "lexojë një asistent dhe as çfarë të vërtetojë.</p>",
            ]),
            ("Pse gjërat e mërzitshme kanë më shumë rëndësi se ato të zgjuarat", [
                "<p>Të dhëna të njëtrajtshme në gjithë internetin, një "
                "adresë e shkruar njësoj kudo, përgjigje të vërteta për "
                "pyetje të vërteta, dhe vlerësime të shkruara nga të tjerët. "
                "Asnjëra nuk është marifet dhe të gjitha verifikohen.</p>",
                "<p>Kjo është pjesa e sikletshme për zanatin: ajo që punon "
                "është gati e gjitha e njëjta punë pa shkëlqim që ka punuar "
                "përherë.</p>",
            ]),
            ("Çfarë nuk premton dot askush", [
                "<p>Që një asistent të të përmendë. Nuk ka formular për të "
                "plotësuar, nuk ka listë ku të regjistrohesh, dhe përgjigjet "
                "ndryshojnë nga një pyetje te tjetra.</p>",
                "<p>Kush garanton një përmendje po shet një siguri që nuk "
                "ekziston, dhe versioni i ndershëm i ofertës është të të "
                "bëjë gjënë e vetkuptueshme për t'u përmendur dhe të pranojë "
                "se pjesa tjetër nuk vendoset nga ne.</p>",
            ]),
            ("Nëse ka rëndësi tashmë për ty", [
                "<p>Varet kush blen prej teje. Zanatet ku bota pyet rreth e "
                "rrotull preken më herët; një dyqan para të cilit kalohet në "
                "këmbë preket më vonë.</p>",
                "<p>Gjëja e dobishme është se puna përputhet gati krejt me "
                "kërkimin e zakonshëm, ndaj askush nuk ka nevojë të vërë "
                "bast mbi një datë për ta justifikuar.</p>",
            ]),
        ],
        "payoff": "Na dërgo adresën dhe pyesim disa asistentë çfarë thonë "
                  "për zanatin tënd në qytetin tënd, dhe të dërgojmë "
                  "përgjigjet.",
        "faq": [
            ("A është SEO i zakonshëm i riemërtuar?",
             "Themelet janë gati të njëjtat, dhe dallimi është i vërtetë por "
             "i ngushtë: të jesh një nga tre të përmendurit në vend të një "
             "nga dhjetë të renditurit e ngre çmimin e të qenit thuajse "
             "mjaftueshëm i mirë."),
            ("A duhet të bëj diçka ndryshe?",
             "Shumë pak, dhe kjo është përgjigjja e ndershme edhe pse nuk "
             "shet asgjë. Shkruaj thjesht, mbaji të dhënat e tua të njëjta "
             "kudo, përgjigju pyetjeve të vërteta, dhe mblidh vlerësime."),
            ("A mund t'i ndal asistentët të përdorin përmbajtjen time?",
             "Mund t'ua kërkosh, dhe disa e respektojnë. Për një biznes të "
             "vogël që do klientë zakonisht është instinkti i gabuar: të "
             "jesh i palexueshëm është e njëjta gjë me të mos u përmendur "
             "kurrë."),
            ("Si do ta di nëse po funksionon?",
             "Duke pyetur, disa herë, dhe duke shënuar çfarë kthehet. Nuk ka "
             "panel. I ngjan më shumë kontrollit të një rafti se leximit të "
             "një raporti, dhe kush të tregon një pikëzim të saktë e ka "
             "shpikur."),
            ("A ia vlen të paguhet tashmë?",
             "Si shërbim më vete, për shumicën e bizneseve të vogla, jo "
             "ende. Si arsye për ta bërë si duhet punën e zakonshme, po, "
             "sepse ajo punë paguan gjithsesi dhe kjo është një arsye më "
             "shumë."),
        ],
        "related": [("/geo/", "Kërkimi me AI"),
                    ("/seo/", "SEO dhe kërkimi lokal")],
    },

    {
        "slug": "website-mistakes-albanian-businesses-make",
        "src": "da8cdf34",
        "date": "2026-08-22",
        "updated": "2026-08-22",
        "topic": "Faqe interneti",
        "work": None,
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Gabimet në faqe që i shohim më shpesh",
        "h1": "Tetë gjëra, dhe shtatë prej tyre nuk kushtojnë asgjë për t'u "
              "ndrequr.",
        "summary": "Çfarë del vërtet kur hap faqet e bizneseve të vogla "
                   "këtu, njërën pas tjetrës, dhe i lexon ashtu si do t'i "
                   "lexonte një klient.",
        "standfirst": "Asnjëra prej tyre nuk është ekzotike. Gabimet e zakonshme janë të zakonshme, dhe shumica "
                      "janë një pasdite shkrimi.",
        "description": "Gabimet më të shpeshta në faqet e bizneseve të vogla "
                       "në Shqipëri, sa kushton secili, dhe cilat mund t'i "
                       "ndreqësh vetë këtë pasdite.",
        "og_desc": "Tetë gabime që dalin vazhdimisht. Shtatë kushtojnë vetëm "
                   "një pasdite.",

        "body": [
            ("Çmime dhe orare që pushuan së qeni të vërteta", [
                "<p>Gabimi më i zakonshëm dhe më i shtrenjti, sepse është ai "
                "që e çon dikë para një dere të mbyllur. Gjithçka që nuk "
                "përditësohet dot nga telefoni herët a vonë do të jetë e "
                "gabuar.</p>",
            ]),
            ("Tekst që jeton brenda fotove", [
                "<p>Menu, lista çmimesh dhe lista shërbimesh të ruajtura si "
                "figura. Të bukura, të pakërkueshme, dhe të palexueshme për "
                "këdo që përdor lexues ekrani ose pyet një asistent.</p>",
                "<p>T'i shkruash si tekst është kthimi më i lartë për orë "
                "pune në gjithë këtë listë.</p>",
            ]),
            ("Një gjuhë, tre publikë", [
                "<p>Në këtë bregdet një pjesë serioze e tregtisë bëhet "
                "italisht dhe anglisht përveç shqipes. Një faqe në një gjuhë "
                "është e padukshme për ata që kërkojnë në dy të tjerat.</p>",
            ]),
            ("Fotografi të blera në vend që të bëra", [
                "<p>Imazhe të gatshme të dyqanit të dikujt tjetër, të stafit "
                "të dikujt tjetër dhe të ushqimit të dikujt tjetër. Klientët "
                "e dallojnë menjëherë dhe kushton pikërisht besimin që faqja "
                "duhej të krijonte.</p>",
            ]),
            ("Pa adresë, ose me një që bie ndesh me vetveten", [
                "<p>Shkruar në një mënyrë në faqe, në një tjetër te skeda, "
                "në një të tretë në Facebook. Çdo version e ndan sinjalin, "
                "dhe biznesi përfundon duke dukur si disa të tillë gjysmë të "
                "njohur.</p>",
            ]),
            ("Një formular kontakti që nuk e ka provuar kurrë njeri", [
                "<p>Prishen në heshtje. Asgjë nuk kthehet mbrapsht, asgjë "
                "nuk jep gabim, dhe kërkesat pushojnë së ardhuri pa u vënë "
                "re nga askush me muaj. Dërgoji vetes një sot.</p>",
            ]),
            ("Faqe që përshkruajnë biznesin në vend të klientit", [
                "<p>Vite themelimi, deklarata misioni dhe një mirëseardhje. "
                "Ndërkohë gjëja që dikush shkroi nuk del gjëkundi, ndaj nuk "
                "ka çfarë të përputhet dhe as çfarë të njihet.</p>",
            ]),
            ("Ai që kushton vërtet", [
                "<p>Të jesh i ngadaltë. Zakonisht imazhe të mëdha të "
                "ngarkuara drejt e nga aparati. Është i vetmi gabim këtu që "
                "zakonisht do dikë teknik, dhe është ai që Google e publikon "
                "si faktor renditjeje.</p>",
            ]),
        ],
        "payoff": "Na dërgo adresën dhe të themi cilat nga të tetat i ke, "
                  "dhe cilat i ndreq vetë para se të flasim.",
        "faq": [
            ("Cilin ta bëj të parin?",
             "Oraret dhe çmimet, pastaj dërgoji vetes një mesazh nga "
             "formulari yt. Të dy bashkë janë njëzet minuta dhe janë të dyja "
             "që të humbasin klientë që tashmë po përpiqeshin të të arrinin."),
            ("Si e kuptoj nëse imazhet e mia janë të rënda?",
             "Hap faqen nga telefoni larg wifi-t tënd dhe shihe duke u "
             "hapur. Nëse fotot dalin copa-copa ose faqja kërcen ndërsa "
             "lexon, janë të rënda."),
            ("A është vërtet gabim një gjuhë e vetme?",
             "Jo nëse klientët e tu përdorin vërtet një. Bëhet gabim kur një "
             "dyqan që u shet vizitorëve dhe atyre që flasin italisht është "
             "shkruar vetëm shqip, gjë që përshkruan shumë dyqane në këtë "
             "bregdet."),
            ("A më duhen foto profesionale?",
             "Jo. Të duhen foto të vërteta. Një telefon i këtyre viteve, me "
             "dritë dite, drejtuar nga vendi yt i vërtetë ia kalon çdo gjëje "
             "të blerë, sepse dallimi duket menjëherë."),
            ("Faqja ime i ka të tetat. T'ia nis nga e para?",
             "Gati me siguri jo. Shtatë nga të tetat janë përmbajtje dhe "
             "cilësime e jo ndërtim, që do të thotë se janë riparime të asaj "
             "që ke tashmë dhe jo arsye për ta hedhur."),
        ],
        "related": [("/web-design/", "Faqe interneti"),
                    ("/seo/", "SEO dhe kërkimi lokal")],
    },

    {
        "slug": "what-seo-costs-in-albania",
        "src": "ac8a560c",
        "date": "2026-08-22",
        "updated": "2026-12-03",
        "topic": "Kërkim lokal",
        "work": None,
        "service": ("/seo/", "SEO dhe kërkim lokal"),

        "title": "Sa kushton SEO në Shqipëri",
        "h1": "E jona është 700 €, një herë. Ja si ndërtohet çdo çmim SEO.",
        "summary": "Çfarë blejnë vërtet ato para, pse e njëjta punë kuotohet "
                   "në tri mënyra, dhe pyetja që të tregon nëse një ofertë "
                   "është serioze.",
        "standfirst": "Shkruar për dikë që ka pyetur dy agjenci dhe ka marrë "
                      "dy shifra pa asgjë në mes për t'i krahasuar.",
        "description": "Sa kushton SEO në Shqipëri: nga ne 700 €, një herë. Si "
                       "ndërtohen ofertat e tjera, çfarë paguan një tarifë "
                       "mujore, dhe si duket një shifër e shpikur.",
        "og_desc": "Dy oferta, asnjë mënyrë për t'i krahasuar. Ja çfarë "
                   "qëndron pas secilës shifër.",

        "body": [
            ("Pse pak veta publikojnë një çmim", [
                "<p>Sepse puna nuk është një gjë e vetme. Të rregullosh një "
                "dyqan që pozicionohet tashmë dhe të nisësh një biznes që "
                "nuk është indeksuar kurrë kanë të njëjtin emër dhe "
                "pothuajse asgjë tjetër.</p>",
                "<p>Pjesa e parë është gati e njëjta për të gjithë, ndaj ajo "
                "mund të ketë një çmim. <a href=\"/prices/\">I yni është 700 €, "
                "vetëm një herë</a>. Ajo që vjen më pas varet nga biznesi, "
                "prandaj pjesa më e madhe e sektorit nuk publikon asgjë dhe të "
                "gjithë mendojnë më të keqen.</p>",
            ]),
            ("Tri format e një oferte", [
                "<p>Një projekt i vetëm, një tarifë mujore, ose një tarifë "
                "në orë. E njëjta punë mund të shitet ndershmërisht në të "
                "tria mënyrat, dhe pikërisht prandaj dy oferta për të duken "
                "pa lidhje.</p>",
                "<p>Projekti i shkon një faqeje që duhet rregulluar një "
                "herë. Tarifa mujore i shkon një pune që jep fryte vetëm "
                "nëse dikush vazhdon ta bëjë. Tarifa në orë nuk i shkon "
                "asnjërit prej jush, sepse paguan kohën në vend të diçkaje "
                "që mund ta tregosh me gisht.</p>",
            ]),
            ("Çfarë paguan vërtet një tarifë mujore", [
                "<p>Afërsisht: gjëra të shkruara, gjëra të rregulluara, "
                "gjëra të vëzhguara. Faqe të reja që u përgjigjen pyetjeve "
                "që shkruan bota. Difekte teknike të korrigjuara sapo "
                "shfaqen. Pozicionet, skeda dhe kërkesat e kontrolluara që "
                "dikush ta vërë re kur një numër kthehet.</p>",
                "<p>Nëse një propozim nuk i ndan këto tri, pyet cilën po "
                "blen paraja këtë muaj. Një tarifë e paqartë bëhet një "
                "raport që nuk e lexon askush deri te fatura e katërt.</p>",
            ]),
            ("Skaji i lirë, dhe çfarë është vërtet", [
                "<p>Tarifat shumë të ulëta ekzistojnë edhe këtu dhe blejnë "
                "raporte automatike, ca regjistrime në direktori dhe lidhje "
                "nga faqe të ndërtuara posaçërisht. Nuk është një version më "
                "i vogël i punës.</p>",
                "<p>Direktoritë nuk të kushtojnë asgjë veç një ore shkrimi. "
                "Lidhjet janë pjesa që mund të dëmtojë, dhe t'i zhbësh "
                "kërkon më shumë kohë se sa do të duhej për të fituar të "
                "mira.</p>",
            ]),
            ("Pyetja që ndan serioz nga jo", [
                "<p>Pyet çfarë ndodh nëse nuk funksionon. Një përgjigje "
                "serioze thotë çfarë do të rishikohej, kur, dhe çfarë do të "
                "ndryshonte si pasojë.</p>",
                "<p>Një përgjigje që premton një pozicion, një afat ose një "
                "numër fjalësh kyçe shet një siguri që nuk e zotëron kush e "
                "shet, sepse pozicionin e vendos një sistem që nuk e "
                "kontrollon asnjëri prej jush.</p>",
            ]),
            ("Çfarë do të thoshim për rastin tënd", [
                "<p>Nëse ato para bëjnë më mirë të shkojnë te kërkimi fare. "
                "Për disa biznese përgjigjja e ndershme është një ofertë më "
                "e mirë, ose reklama ndërsa kërkimi e arrin hapin, dhe "
                "preferojmë ta shkruajmë se sa të faturojmë përreth saj.</p>",
            ]),
        ],
        "payoff": "Na dërgo adresën dhe të themi cila nga tri format i "
                  "shkon, dhe afërsisht çfarë do të përfshinte puna.",
        "faq": [
            ("A është gjithmonë e keqe një tarifë e ulët?",
             "Jo gjithmonë, por pyet çfarë vjen për të. Një tarifë e vogël "
             "që blen vëmendje të vërtetë, sado pak, është punë e ndershme "
             "në shkallë të vogël. E njëjta tarifë që blen raporte "
             "automatike dhe lidhje të blera është produkt tjetër me të "
             "njëjtën fjalë sipër."),
            ("A duhet të paguajmë për fjalë kyçe?",
             "Jo. Tingëllon e matshme dhe është e kundërta: paguan një fjalë "
             "që ngjitet në vend të një klienti që vjen, dhe fjalët më të "
             "lehta për t'i lëvizur zakonisht nuk i kërkon askush."),
            ("Pas sa kohe duhet ta gjykojmë?",
             "Pas aq sa përgjigjja të bëhet e pakëndshme. Një skedë në hartë "
             "mund të lëvizë brenda javësh, por rezultatet e zakonshme "
             "lëvizin në shkallë muajsh, dhe gjykimi në javën e gjashtë mat "
             "kryesisht sa i duruar ishe."),
            ("A mund të bëjmë një pjesë vetë?",
             "Po, dhe pjesët që mund të bësh janë ato që japin fryte të "
             "parat. Oraret, fotot, përgjigjet me shkrim, kërkimi i "
             "vlerësimeve nga klientët. Asgjë prej tyre nuk kërkon agjenci "
             "dhe e gjitha kërkon dikë që i intereson."),
            ("Po nëse paguajmë tashmë dikë?",
             "Atëherë shpenzimi i dobishëm është një mendim i dytë, jo një "
             "agjenci e dytë. Përfundon ose me provën që paratë punojnë ose "
             "me një listë mbi të cilën mund të veprojë ai që është, dhe të "
             "dyja janë më lirë se ndërrimi."),
        ],
        "related": [("/seo/", "SEO dhe kërkim lokal"),
                    ("/audit/", "Një auditim falas")],
    },

    {
        "slug": "google-ads-or-seo",
        "src": "448c45ab",
        "date": "2026-08-22",
        "updated": "2026-08-22",
        "topic": "Meta ads",
        "work": None,
        "service": ("/meta-ads/", "Meta ads"),

        "title": "Google Ads apo SEO?",
        "h1": "Njëra të blen sot. Tjetra të blen vitin tjetër.",
        "summary": "Në çfarë është e mirë secila, në çfarë nuk është e mirë "
                   "asnjëra, dhe si të vendosësh pa bërë sikur përgjigjja "
                   "është e njëjtë për të gjithë.",
        "standfirst": "Krahasimi që bën çdo pronar para se të shpenzojë, "
                      "zakonisht me dikë që shet njërën nga të dyja duke u "
                      "përgjigjur.",
        "description": "Google Ads apo SEO për një biznes të vogël: çfarë "
                       "blen secila, kur pagesa është zgjedhja e duhur, dhe "
                       "rasti kur bërja e të dyjave është e gabuara.",
        "og_desc": "Njëra ndalet ditën që ndalon pagesa. Tjetra do muaj që "
                   "të nisë. Të dyja faktet kanë rëndësi.",

        "body": [
            ("Ndryshimi me një rresht", [
                "<p>Reklama të vë në krye të një faqeje që nuk e ke fituar, "
                "për aq kohë sa vazhdon të paguash. Kërkimi e fiton "
                "pozicionin dhe e mban edhe pasi shpenzimi ndalet.</p>",
                "<p>Gjithçka tjetër është detaj, dhe shumica e debateve për "
                "të dyja janë në të vërtetë debate se cilin nga dy problemet "
                "ke këtë tremujor.</p>",
              "<div class=\"cmp-wrap\"><table class=\"cmp\"><caption>Të dyja "
              "në të njëjtat boshte</caption><thead><tr><th></th><th>Google "
              "Ads</th><th>Kërkimi</th></tr></thead><tbody><tr><th>Nis të "
              "japë</th><td>menjëherë</td><td>pas "
              "muajsh</td></tr><tr><th>Ndalet kur</th><td>ndalon "
              "pagesa</td><td>nuk ndalet</td></tr><tr><th>Kostoja për "
              "vizitë</th><td>rritet me konkurrencën</td><td>bie me "
              "kohën</td></tr><tr><th>I shkon</th><td>urgjencave, sezoneve, "
              "nisjeve</td><td>gjithçkaje që përsëritet</td></tr><tr><th>Të "
              "tregon</th><td>cilat fjalë shesin</td><td>asgjë "
              "shpejt</td></tr></tbody></table></div>",
            ]),
            ("Kur pagesa është qartë e drejtë", [
                "<p>Kur të duhen klientë para se kërkimi të mund t'i sjellë. "
                "Një biznes i ri, një dritare sezonale, një pikë që hapet "
                "muajin tjetër.</p>",
                "<p>Edhe kur ajo që shet është urgjente. Dikush me një tub "
                "të plasur nuk krahason pesë rezultate, dhe të jesh i pari "
                "për atë minutë vlen më shumë se të jesh i respektuar për "
                "një vit.</p>",
            ]),
            ("Kur është qartë e gabuar", [
                "<p>Kur faqja ku ata zbresin nuk i kthen në klientë. Të "
                "paguash për të dërguar të panjohur në një faqe pa çmime, pa "
                "adresë dhe me një formular që nuk e ka provuar askush është "
                "të blesh vizita për të provuar diçka.</p>",
                "<p>Edhe kur buxheti është aq i vogël sa paratë mbarojnë "
                "para se dikush të mësojë gjë. Një buxhet që nuk i mbijeton "
                "dy javëve provash nuk të mëson asgjë.</p>",
            ]),
            ("Pjesa që nuk e përmend askush", [
                "<p>Nuk janë vërtet alternativa. Reklama zbulon, brenda "
                "javësh, cilat fjalë sjellin vërtet njerëz që blejnë, dhe "
                "kjo është gjëja më e shtrenjtë për ta mësuar në çdo mënyrë "
                "tjetër.</p>",
                "<p>Një muaj fushatë, i lexuar ndershmërisht, të thotë ku "
                "duhet të synojë puna e ngadaltë. I vlejnë paratë edhe nëse "
                "nuk reklamon më kurrë.</p>",
            ]),
            ("Çfarë do të bënim me një buxhet të vogël", [
                "<p>Së pari rregullo faqen, sepse të dyja rrugët mbarojnë "
                "atje. Pastaj reklamo ngushtë, mbi pak fjalët më afër një "
                "blerjeje, dhe lexo çfarë kthehet.</p>",
                "<p>Pastaj shpenzo punën e ngadaltë mbi atë që reklama "
                "provoi se njerëzit e duan. Radha ka më shumë rëndësi se "
                "ndarja.</p>",
            ]),
        ],
        "payoff": "Na thuaj çfarë shet dhe ku, dhe të themi me cilën nga të "
                  "dyja do të nisnim dhe pse.",
        "faq": [
            ("A mund t'i bëjmë të dyja njëherësh?",
             "Po, dhe shpesh është përgjigjja e duhur, por vetëm pasi faqja "
             "ku mbërrijnë ta vlejë mbërritjen. T'i bësh të dyja keq kushton "
             "dyfish dhe të mëson gjysmën."),
            ("A ndihmon reklama pozicionin e zakonshëm?",
             "Jo. Pagesa nuk i lëviz rezultatet e papaguara, dhe Google e ka "
             "thënë disa herë. Ajo që bën reklama është të të tregojë cilat "
             "fjalë e vlejnë punën e ngadaltë, që është ndihmë tjetër dhe e "
             "vërtetë."),
            ("Po Meta ads në vend të tyre?",
             "Punë tjetër. Kërkimi kap dikë që po të kërkon tashmë. Meta të "
             "vë përpara dikujt që nuk kërkonte gjë, gjë që i shkon asaj që "
             "blihet me sy dhe i shkon shumë keq një urgjence hidraulike."),
            ("Sa i vogël është shumë i vogël një buxhet?",
             "Kur një klikim i vetëm kushton një pjesë të dukshme të "
             "shpenzimit ditor, nuk po bën fushatë, po blen ca vizita. Në "
             "atë pikë paratë japin më shumë mbi vetë faqen."),
            ("Nëse ndalojmë reklamën, humbim gjithçka?",
             "Humb vizitat menjëherë, dhe ky është kostoja e ndershme e "
             "marrjes me qira të pozicionit. Ajo që mbetet është çfarë "
             "mësove dhe çfarë ndërtoi puna e ngadaltë ndërkohë, që është "
             "arsyeja për t'i bërë të dyja."),
        ],
        "related": [("/meta-ads/", "Meta ads"),
                    ("/seo/", "SEO dhe kërkim lokal")],
    },

    {
        "slug": "why-is-my-competitor-above-me",
        "src": "d7bf6ab0",
        "date": "2026-08-22",
        "updated": "2026-08-22",
        "topic": "Kërkim lokal",
        "work": None,
        "service": ("/seo/", "SEO dhe kërkim lokal"),

        "title": "Pse konkurrenti është mbi mua?",
        "h1": "Zakonisht një nga pesë arsye, dhe katër rregullohen.",
        "summary": "Si ta kuptosh çfarë po bën dyqani mbi ty, brenda një "
                   "pasditeje, pa blerë një mjet që të ta thotë.",
        "standfirst": "Pyetja që na bëjnë më shpesh, dhe ajo me përgjigjen "
                      "më të verifikueshme.",
        "description": "Pse një konkurrent pozicionohet mbi ty në Google: "
                       "pesë arsyet e zakonshme, si t'i kontrollosh vetë, "
                       "dhe cilat mund t'i rregullosh këtë javë.",
        "og_desc": "Pesë arsye të zakonshme. Mund t'i kontrollosh të gjitha "
                   "vetë këtë pasdite.",

        "body": [
            ("Ata kanë vlerësime dhe ti jo", [
                "<p>Hap të dyja skedat krah për krah dhe numëro. Kjo është "
                "përgjigjja më e zakonshme dhe më pak teknikja, dhe e "
                "vendosin klientët në vend të diçkaje mbi faqen tënde.</p>",
                "<p>Është edhe hendeku që mbyllet më shpejt, sepse shumica e "
                "klientëve të tu do të linin një dhe nuk u ka kërkuar kurrë "
                "njeri.</p>",
            ]),
            ("Skeda e tyre është e plotësuar dhe jotja jo", [
                "<p>Oraret, kategoritë, shërbimet, fotot, përshkrimi. "
                "Krahaso fushë për fushë. Një skedë bosh është një biznes që "
                "duket i mbyllur për një sistem që po vendos cilin të "
                "tregojë.</p>",
            ]),
            ("Kanë faqe për atë që shkruan bota", [
                "<p>Kërko gjënë për të cilën do të gjendesh dhe lexo çfarë "
                "pozicionohet vërtet. Nëse faqja mbi ty flet pikërisht për "
                "atë gjë dhe jotja është një kryefaqe që e përmend njëherë, "
                "rezultati nuk është mister.</p>",
                "<p>Kjo është arsyeja mbi të cilën ia vlen më shumë të "
                "veprosh, sepse një faqe që nuk e ke është një faqe që mund "
                "ta shkruash.</p>",
            ]),
            ("Dikush tjetër i lidh", [
                "<p>Një furnitor, një gazetë lokale, një shoqatë e sektorit, "
                "një partner. Secili është një votë nga këndvështrimi i një "
                "makine, janë të vështira për t'u falsifikuar dhe të "
                "ngadalta për t'u grumbulluar.</p>",
                "<p>Pothuajse me siguri ke tri prej tyre në dispozicion dhe "
                "të pakërkuara: kush të furnizon, kush ka punuar me ty, dhe "
                "direktoria lokale që përdor sektori yt.</p>",
            ]),
            ("Thjesht janë aty prej më shumë kohe", [
                "<p>Kjo është ajo që nuk rregullohet, dhe është arsyeja për "
                "të qenë i ndershëm me afatet. Një domen me vite pas vetes "
                "niset përpara.</p>",
                "<p>Është edhe më pak vendimtarja e të pestave. Mosha vetëm "
                "humbet përballë një dyqani me vlerësime, një skedë të plotë "
                "dhe faqe që i përgjigjen pyetjes.</p>",
            ]),
            ("Ta bësh krahasimin si duhet", [
                "<p>Kërko nga telefoni, jo nga kompjuteri ku ndërtove faqen. "
                "Dil nga llogaria. Rezultatet i formëson vendi ku je dhe "
                "çfarë ke klikuar më parë, dhe ekrani yt është më pak i "
                "besueshmi që ke.</p>",
            ]),
        ],
        "payoff": "Na dërgo të dyja adresat, tënden dhe të tyren, dhe të "
                  "themi cila nga të pestat po bën punën.",
        "faq": [
            ("Janë mbi mua por faqja e tyre duket më keq. Si?",
             "Sepse faqja nuk është i vetmi element. Vlerësimet, skeda, sa "
             "kohë ekzistojnë dhe kush i lidh numërojnë të gjitha, dhe një "
             "faqe e thjeshtë me ato katër në rregull e mund një të bukur pa "
             "to."),
            ("A i ndihmon nëse klikoj rezultatin e tyre?",
             "Jo në mënyrë të dobishme, dhe të klikosh tëndin nuk të ndihmon "
             "ty. Të kërkosh veten vazhdimisht i mëson kryesisht shfletuesit "
             "tënd të të tregojë atë që do të shohësh, dhe kështu bindet "
             "njeriu se pozicionohet."),
            ("A mund t'i raportoj për diçka?",
             "Vetëm për një skedë vërtet të rreme: një adresë të shpikur, "
             "një emër plot fjalë kyçe, një biznes që nuk vepron aty. Ndodh "
             "dhe raportimi funksionon, por është më i rrallë se sa mendojnë "
             "ata që po humbin."),
            ("Sa shpesh duhet të kontrolloj?",
             "Një herë në muaj mjafton. Kontrolli i përditshëm mat zhurmë, "
             "dhe rezultatet lëvizin mjaftueshëm nga një kërkim te tjetri sa "
             "një ditë e keqe duket si shembje kur nuk ka ndryshuar asgjë."),
            ("Po nëse janë një zinxhir kombëtar?",
             "Atëherë konkurro aty ku madhësia nuk ndihmon. Një zinxhir nuk "
             "mund të jetë lokal në rrugën tënde, nuk mund t'i përgjigjet "
             "një pyetjeje për qytetin tënd, dhe zakonisht ka një faqe për "
             "gjithë vendin ku ti mund të kesh një për qytetin."),
        ],
        "related": [("/seo/", "SEO dhe kërkim lokal"),
                    ("/audit/", "Një auditim falas")],
    },

    {
        "slug": "how-to-appear-in-chatgpt",
        "src": "c263bdce",
        "date": "2026-08-22",
        "updated": "2026-08-22",
        "topic": "Kërkimi me AI",
        "work": None,
        "service": ("/geo/", "Kërkimi me AI"),

        "title": "Si të shfaqesh në ChatGPT",
        "h1": "Nuk ka formular për të plotësuar. Ka një formë për të pasur.",
        "summary": "Versioni praktik: çfarë arrijnë të lexojnë asistentët, "
                   "çfarë jo, dhe në çfarë radhe ta rregullosh.",
        "standfirst": "Për dikë që ka pyetur tashmë njërin prej tyre dhe ka "
                      "gjetur të përmendur konkurrentin.",
        "description": "Si të përmendesh nga ChatGPT dhe asistentët e tjerë: "
                       "çfarë lexojnë, çfarë i ndalon, dhe në çfarë radhe të "
                       "punosh.",
        "og_desc": "Nuk ekziston asnjë formular regjistrimi. Ekziston një "
                   "formë që të bën të përmendesh.",

        "body": [
            ("Së pari, shih çfarë thonë tani", [
                "<p>Pyet tre prej tyre çfarë rekomandojnë në sektorin dhe "
                "qytetin tënd. Shkruaj përgjigjet me datë. Ajo është pozita "
                "jote e nisjes dhe të merr dhjetë minuta.</p>",
                "<p>Shumica e kapërcejnë këtë dhe pastaj nuk dinë të thonë "
                "nëse ndryshoi gjë. Një shënim në një skedar mund një ndjesi "
                "gjashtë muaj më vonë.</p>",
            ]),
            ("Të jesh i lexueshëm fare", [
                "<p>Një asistent lexon tekst. Një biznes që jeton brenda një "
                "llogarie sociale, ose që i ka çmimet dhe shërbimet si "
                "figura fjalësh, për atë që lexon nuk është aty.</p>",
                "<p>Kjo është shkaku më i madh i mungesës që shohim, dhe "
                "është shkrim më shumë se teknologji.</p>",
            ]),
            ("Thuaji gjërat e thjeshta thjesht", [
                "<p>Çfarë bën, ku je, sa kushton, kur je hapur, kë shërben. "
                "Me fjali, mbi një faqe, në gjuhën që përdorin klientët e "
                "tu.</p>",
                "<p>Asistentët u përgjigjen pyetjeve, prandaj faqet e bëra "
                "që i përgjigjen një pyetjeje merren. Një faqe atmosfere kapërcehet "
                "edhe kur atmosfera është e bukur.</p>",
            ]),
            ("Të konfirmohesh diku tjetër", [
                "<p>Faqja jote thotë se je i mirë. Kjo pritet dhe numëron "
                "pak. Një skedë me vlerësime, një regjistrim në një "
                "direktori, një përmendje në diçka që publikon dikush tjetër "
                "janë të gjitha jashtë kontrollit tënd dhe vlejnë më shumë "
                "pikërisht për këtë.</p>",
            ]),
            ("Mos lejo një cilësim t'i refuzojë", [
                "<p>Disa strehime dhe produkte sigurie i bllokojnë "
                "crawler-at e AI si parazgjedhje, ndonjëherë pa e thënë, dhe "
                "skedari që i refuzon nuk është në projektin tënd. Kontrollo "
                "çfarë i shërbehet vërtet një asistenti në vend të asaj që "
                "shkrove.</p>",
                "<p>Gjetëm pikërisht këtë mbi këtë faqe, dhe mbi 3 të tjera "
                "që mbajmë, brenda një pasditeje të vetme.</p>",
            ]),
            ("Pastaj pyet sërish, më vonë", [
                "<p>Asistentët nuk përditësohen sipas orarit tënd dhe nuk ka "
                "asnjë panel që të konfirmojë gjë. Përsërit pyetjet e hapit "
                "të parë çdo muaj dhe mbaji shënimet.</p>",
            ]),
        ],
        "payoff": "Na dërgo adresën dhe sektorin dhe pyesim ca asistentë për "
                  "ty, pastaj të dërgojmë çfarë thanë.",
        "faq": [
            ("A mund të paguaj për t'u përfshirë?",
             "Jo, dhe kush ta ofron po të shet diçka tjetër. Brenda "
             "përgjigjes së një asistenti nuk ka asnjë hapësirë reklame dhe "
             "asnjë procedurë regjistrimi, prandaj askush nuk mund ta blejë vendin që fiton aty."),
            ("A ndihmon të përmend ChatGPT në faqen time?",
             "Jo. Të shkruash emrin e një asistenti nëpër faqet e tua nuk "
             "bën gjë veç e bën tekstin të çuditshëm. Ajo që të bën të "
             "përmendesh është t'i përgjigjesh pyetjes që i është bërë."),
            ("Sa kohë do?",
             "Nuk parashikohet, dhe është më e shkurtër se kërkimi kur lëviz "
             "fare, sepse asistentët që marrin faqe të drejtpërdrejta mund "
             "të të kapin sapo faqja ekziston. Ata që punojnë me të dhëna "
             "trajnimi ndjekin një kalendar që nuk e publikon askush jashtë."),
            ("A më duhet një blog për këtë?",
             "Të duhen përgjigje, dhe blogu është thjesht vendi i zakonshëm "
             "ku i vë. Pesë faqe të ndershme për atë që të pyesin vërtet i "
             "mundin pesëdhjetë të shkruara për të mbushur një kalendar."),
            ("Po nëse përmendin konkurrentin dhe jo mua?",
             "Lexo çfarë thotë asistenti për ta dhe zakonisht e gjen arsyen "
             "në fjalinë e parë: vlerësime, një përshkrim të qartë të "
             "shërbimit, ose një faqe që i përgjigjet pyetjes së saktë. "
             "Është hendek i verifikueshëm, jo mister."),
        ],
        "related": [("/geo/", "Kërkimi me AI"),
                    ("/seo/", "SEO dhe kërkim lokal")],
    },

    {
        "slug": "will-ai-replace-google",
        "src": "e27309fe",
        "date": "2026-08-22",
        "updated": "2026-08-22",
        "topic": "Kërkimi me AI",
        "work": None,
        "service": ("/geo/", "Kërkimi me AI"),

        "title": "A do ta zëvendësojë AI Google?",
        "h1": "Pyetje e gabuar për një biznes të vogël. Ja e drejta.",
        "summary": "Çfarë po ndryshon vërtet, çfarë do të thotë për punën, "
                   "dhe pse përgjigjja ndryshon fare pak nga ajo që duhet të "
                   "bësh.",
        "standfirst": "Bëhet vazhdimisht, zakonisht nga njerëz që nuk kanë "
                      "para në lojë mbi përgjigjen.",
        "description": "A do ta zëvendësojë AI kërkimin në Google? Çfarë "
                       "ndryshon vërtet për bizneset e vogla, dhe pse "
                       "përgjigjja praktike është e njëjtë në të dyja "
                       "rastet.",
        "og_desc": "Përgjigjja e ndershme nuk ndryshon pothuajse asgjë nga "
                   "ajo që duhet të bësh këtë muaj.",

        "body": [
            ("Çfarë po ndodh vërtet", [
                "<p>Google nuk po zëvendësohet, po i përgjigjen sipër. "
                "Rezultatet janë ende aty, me një përmbledhje lart, dhe "
                "gjithnjë e më shumë njerëz ndalen te përmbledhja.</p>",
                "<p>Ndërkohë asistentë që nuk janë Google fare u përgjigjen "
                "të njëjtave pyetje për një grup tjetër njerëzish. Të dyja "
                "janë të vërteta dhe asnjëra nuk është zëvendësim.</p>",
            ]),
            ("Pse pyetja të çon gabim", [
                "<p>Të fton të vësh bast mbi një fitues dhe pastaj të "
                "presësh. Një biznes i vogël nuk ka nevojë të dijë kush "
                "fiton, sepse puna që të fut në përgjigjen e një asistenti "
                "është puna që të fut në një rezultat kërkimi.</p>",
                "<p>Faqe të qarta, të dhëna të njëjta kudo, vlerësime të "
                "vërteta, të jesh i lexueshëm. Nuk ka version të së ardhmes "
                "ku këto pushojnë së pasuri rëndësi.</p>",
            ]),
            ("Çfarë ndryshon vërtet", [
                "<p>Kostoja e të qenit i dyti. Dhjetë lidhje u jepnin mjaft "
                "bizneseve një pjesë të vëmendjes. Një përgjigje që përmend "
                "tre jo, dhe hendeku mes të tretit dhe të katërtit bëhet "
                "gjithçka.</p>",
                "<p>Kjo është arsye për ta bërë mirë punën e zakonshme, jo "
                "arsye për të blerë diçka të re.</p>",
            ]),
            ("Kush preket më parë", [
                "<p>Sektorët ku njerëzit kërkojnë një rekomandim në vend që "
                "të shfletojnë. Shërbime, riparime, profesionistë. Çdo gjë "
                "për të cilën më parë pyetej një mik.</p>",
                "<p>Dyqanet para të cilave kalohet, ose që gjenden në hartë, "
                "preken më vonë dhe më pak.</p>",
            ]),
            ("Çfarë nuk do të bënim për këtë", [
                "<p>Të rindërtojmë gjë, të blejmë një mjet, ose të paguajmë "
                "një shërbim më vete me AI në emër. Askush nuk ka prova të "
                "mjaftueshme për ta justifikuar, dhe ky studio preferon ta "
                "thotë se sa të ta shesë.</p>",
            ]),
        ],
        "payoff": "Nëse do të dish ku qëndron sot, na pyet dhe kontrollojmë "
                  "çfarë thonë ca asistentë për sektorin tënd.",
        "faq": [
            ("A duhet të pushoj së marri me Google?",
             "Jo. Është ende vendi nga ku niset shumica, me diferencë të "
             "madhe, dhe ushqen edhe përmbledhjet. Ta konsiderosh të mbaruar "
             "është gabimi më i shtrenjtë në dispozicion në këtë bisedë."),
            ("A do të pushojnë njerëzit së vizituari faqet?",
             "Disa po, për disa pyetje, dhe kjo është humbje e vërtetë për "
             "këdo që kishte vizita të bëra nga kërkime faktesh të shpejta. "
             "Të përmendesh në përgjigje është kompensimi, dhe u shkon "
             "bizneseve që lexohen."),
            ("A do të preket sektori im?",
             "Bëj një asistenti një pyetje që do të bënte një klient dhe "
             "shih nëse përmend biznese fare. Nëse po, je tashmë në treg. "
             "Nëse përgjigjet përgjithësisht, ke më shumë kohë."),
            ("A duhet të bëj diçka ndryshe këtë vit?",
             "Pothuajse me siguri asgjë ndryshe. Diçka më herët, ndoshta. "
             "Lista nuk ka ndryshuar, thjesht është bërë më pak falëse me "
             "gjërat e bëra përgjysmë."),
            ("Po nëse e gjitha del një flluskë?",
             "Atëherë do ta kesh kaluar vitin duke shkruar faqe të qarta, "
             "duke mbledhur vlerësime dhe duke rregulluar skedën, që është "
             "ajo që duhej bërë gjithsesi. Kjo është arsyeja për të punuar "
             "kështu: asgjë këtu nuk humbet nëse parashikimi del i gabuar."),
        ],
        "related": [("/geo/", "Kërkimi me AI"),
                    ("/seo/", "SEO dhe kërkim lokal")],
    },

    {
        "slug": "how-to-sell-online-in-albania",
        "src": "277591d0",
        "date": "2026-08-22",
        "updated": "2026-08-22",
        "topic": "Faqe interneti",
        "work": None,
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Si të shesësh online në Shqipëri",
        "h1": "Pjesa e vështirë nuk është dyqani. Është të paguhesh.",
        "summary": "Çfarë i ndal vërtet bizneset e vogla këtu, në radhën që "
                   "i ndal, dhe versioni që funksionon para se të zgjidhet "
                   "asnjë prej tyre.",
        "standfirst": "Shkruar pasi ndërtuam dyqane për klientë që u "
                      "përplasën të gjithë me të njëjtin mur në të njëjtën "
                      "radhë.",
        "description": "Të shesësh online nga Shqipëria: pagesat, dërgesat, "
                       "kthimet dhe versioni i thjeshtë që funksionon para "
                       "se t'i zgjidhësh.",
        "og_desc": "Ndërtimi i dyqanit është pjesa e lehtë. Gjithçka pas tij "
                   "është puna.",

        "body": [
            ("Nis nga pjesa që e kapërcejnë të gjithë", [
                "<p>Si të vijnë paratë. Pagesa me kartë online është pyetja "
                "që vendos formën e gjithçkaje tjetër, dhe ia vlen t'i "
                "përgjigjesh para se të ekzistojë një faqe e vetme "
                "produkti.</p>",
                "<p>Bizneset ndërtojnë fillimisht dyqanin, zbulojnë "
                "përgjigjen, dhe rindërtojnë. Kjo radhë është më e "
                "zakonshmja dhe më e shtrenjta.</p>",
            ]),
            ("Versioni që funksionon menjëherë", [
                "<p>Faqe produkti me foto të vërteta, çmime të ndershme, dhe "
                "një buton WhatsApp. Pa shportë, pa arkë, pa përpunim "
                "kartash.</p>",
                "<p>Nuk është kompromis, është mënyra si ndodh një pjesë e "
                "mirë e tregtisë këtu. Njerëzit duan të bëjnë një pyetje "
                "para se të blejnë, dhe një bisedë kthen më mirë se një "
                "formular.</p>",
            ]),
            ("Dërgesa i vendos çmimet e tua", [
                "<p>Llogarit sa kushton të dërgosh një artikull, në qytet "
                "dhe në fshat, para se të publikosh një çmim. Dërgesa falas "
                "që nuk e ke llogaritur është një zbritje që nuk zgjodhe ta "
                "bësh.</p>",
                "<p>Shkruaje koston mbi faqe. Dërgesa e zbuluar në hapin e "
                "fundit është arsyeja më e zakonshme pse një shportë e plotë "
                "braktiset.</p>",
            ]),
            ("Kthimet, thënë me zë", [
                "<p>Shkruaj çfarë ndodh nëse nuk i vjen ose nuk punon, në "
                "një paragraf të shkurtër, dhe vëre ku shihet para "
                "blerjes.</p>",
                "<p>Askujt nuk i pëlqen ta shkruajë. Të mos e kesh lexohet "
                "gjithsesi si përgjigje, dhe jo e mirë.</p>",
            ]),
            ("Pastaj gjërat e mërzitshme që vendosin", [
                "<p>Foto të artikullit të vërtetë. Masat dhe materialet të "
                "shkruara. Gjendje e vërtetë sot. Një numër telefoni ku "
                "përgjigjet dikush.</p>",
                "<p>Asgjë prej tyre nuk është vendim platforme, dhe e gjitha "
                "i ndan dyqanet që shesin nga dyqanet që ekzistojnë.</p>",
            ]),
        ],
        "payoff": "Na thuaj çfarë do të shesësh dhe të themi cilën prej tyre "
                  "duhet ta zgjidhësh e para.",
        "faq": [
            ("A më duhet një platformë e vërtetë e-commerce?",
             "Jo për të nisur. Nëse shet më pak se disa dhjetëra artikuj dhe "
             "flet me klientët gjithsesi, faqet e produkteve dhe një buton "
             "WhatsApp të çojnë larg, dhe mëson çfarë të ndërtosh nga "
             "porositë e vërteta."),
            ("A mund të shes vetëm në Instagram?",
             "Mundesh, dhe shumë e bëjnë, por atje nuk të gjen kush po "
             "kërkon produktin. Është kanal i dytë i mirë dhe kanal i vetëm "
             "i keq, sepse asgjë nga ajo që poston nuk lexohet nga një motor "
             "kërkimi."),
            ("Po të shes jashtë vendit?",
             "Atëherë pagesat dhe transporti ndryshojnë krejt dhe përgjigjja "
             "pushon së qeni lokale. Ia vlen ta bësh si duhet në vend që ta "
             "ngjitësh mbi një dyqan vendas, dhe zakonisht kërkon një bisedë "
             "para një ndërtimi."),
            ("Sa produkte para se të vlejë një dyqan i vërtetë?",
             "Kur nuk arrin më ta mbash gjendjen të saktë me dorë, ose kur "
             "t'i shkruash çdo blerësi kushton më shumë se sa vlen porosia. "
             "Të dyja janë sinjale nga puna dhe jo nga një numër i shpikur."),
            ("A është ende normale pagesa në dorëzim këtu?",
             "Po, dhe të projektosh sikur nuk është është mënyra për të "
             "përfunduar me shporta të braktisura që nuk i kupton. Ofroje, "
             "vendosi çmim të ndershëm, dhe thuaje mbi faqe."),
        ],
        "related": [("/web-design/", "Faqe interneti"),
                    ("/systems/", "Software me porosi")],
    },

    {
        "slug": "what-to-write-on-your-website",
        "src": "a65d1a67",
        "date": "2026-08-22",
        "updated": "2026-08-22",
        "topic": "Faqe interneti",
        "work": None,
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Çfarë të shkruash në faqen tënde",
        "h1": "Fjalët i di tashmë. I thua gjithë ditën.",
        "summary": "Një mënyrë për ta nxjerrë tekstin nga koka jote dhe për "
                   "ta vënë mbi faqe, pa një kopjeshkrues dhe pa ekran bosh.",
        "standfirst": "Faza ku ngec pothuajse çdo faqe biznesi i vogël, "
                      "shpesh me muaj, me dizajnin tashmë të mbaruar.",
        "description": "Çfarë të shkruash në faqen e një biznesi të vogël: "
                       "një metodë praktike për t'i hedhur fjalët, dhe pesë "
                       "faqet që bëjnë pjesën më të madhe të punës.",
        "og_desc": "Faqja bosh është arsyeja e vërtetë pse gjysma e faqeve "
                   "gjysmake nuk niset kurrë.",

        "body": [
            ("Së pari shkruaj pyetjet", [
                "<p>Për një javë shëno çdo pyetje që të bën një klient. Në "
                "telefon, në dyqan, në mesazhe. Mos i korrigjo dhe mos i "
                "rregullo fjalët.</p>",
                "<p>Në fund të javës e ke faqen tënde. Ato pyetje janë ajo "
                "që shkruan bota, me fjalët me të cilat i shkruan, dhe kjo "
                "nuk është rastësi.</p>",
            ]),
            ("Përgjigju si do të përgjigjeshe me zë", [
                "<p>Thuaje përgjigjen me zë, pastaj shkruaje atë. Nëse një "
                "fjali do të tingëllonte çuditshëm thënë një klienti para "
                "teje, është e gabuar edhe mbi faqe.</p>",
                "<p>Teknika është e gjitha këtu. Zëri formal që të vjen ndër "
                "mend kur hap një dokument bosh është ajo që i bën faqet e "
                "bizneseve të vogla t'i ngjajnë njëra-tjetrës.</p>",
            ]),
            ("Pesë faqet që e mbajnë", [
                "<p>Çfarë bën, me çmime ose një interval. Ku je dhe kur je "
                "hapur. Kush je. Si të të gjejnë. Dhe një faqe për çdo gjë "
                "që shet vërtet, sepse ajo është çfarë kërkon bota.</p>",
                "<p>Gjithçka tjetër është opsionale për një kohë të "
                "gjatë.</p>",
            ]),
            ("Fjalët për t'u hequr", [
                "<p>Cilësi, profesional, zgjidhje, pasion, dhe çdo fjali që "
                "nis me një mirëseardhje. I ka shkruar çdo konkurrent, "
                "prandaj nuk dallojnë asgjë dhe zënë vendin ku mund të "
                "rrinte një fakt.</p>",
                "<p>Zëvendëso secilën me diçka të verifikueshme. Jo riparime "
                "cilësore por 6 muaj garanci. Jo dërgesë e shpejtë por "
                "korrieri i emëruar dhe kostoja e shkruar.</p>",
            ]),
            ("Shkruaj çmimin, ose intervalin", [
                "<p>Pyetja më e zakonshme është sa kushton dhe përgjigjja më "
                "e zakonshme është heshtja. Një interval me arsyen pse "
                "ndryshon e mund asgjënë, dhe të heq nga mesi kërkesat që "
                "nuk i doje.</p>",
            ]),
            ("Pastaj lëre të qetë një javë", [
                "<p>Kthehu dhe prit çdo fjali që nuk po punon. Pothuajse "
                "askush nuk shton në kalimin e dytë, gjë që të tregon për "
                "çfarë shërben vërtet i pari.</p>",
            ]),
        ],
        "payoff": "Na dërgo atë që ke shkruar, edhe nëse është një listë "
                  "shënimesh, dhe të themi çfarë mungon.",
        "faq": [
            ("Sa e gjatë duhet të jetë çdo faqe?",
             "Sa i duhet përgjigjes dhe jo më shumë. Një faqe shërbimi që "
             "përgjigjet me 200 fjalë ka mbaruar, dhe ta zgjatësh që të "
             "duket e madhe e keqëson për të dy lexuesit."),
            ("Të shkruaj shqip, italisht apo anglisht?",
             "Në atë gjuhë ku kërkojnë klientët e tu, që në këtë bregdet "
             "shpesh është më shumë se një. Nëse shërben edhe vizitorë "
             "përveç vendasve, një gjuhë e vetme është zgjedhja për të qenë "
             "i padukshëm për të tjerat."),
            ("A mund ta shkruaj me AI?",
             "Për një draft të parë që pastaj e rishkruan me fjalët e tua, "
             "ndonjëherë. I publikuar ashtu siç del, lexohet si çdo faqe "
             "tjetër që bëri të njëjtën gjë, që është e kundërta e qëllimit."),
            ("Po nëse nuk di të shkruaj?",
             "Të shkruash mirë këtu do të thotë qartë, jo letrarisht. Nëse "
             "di t'ia shpjegosh punën një klienti në telefon di ta shkruash "
             "faqen, dhe versioni i telefonit zakonisht është më i mirë se "
             "ai që del kur provohet."),
            ("A duhet të shtoj faqe përgjithmonë?",
             "Jo. Të duhen pyetjet me përgjigje, dhe faqe të reja vetëm kur "
             "vijnë pyetje të reja. Një faqe që pushon së rrituri sepse "
             "është e plotë është në rregull, mjaft që oraret dhe çmimet të "
             "mbeten të vërteta."),
        ],
        "related": [("/web-design/", "Faqe interneti"),
                    ("/seo/", "SEO dhe kërkim lokal")],
    },

    {
        "slug": "lawyers-and-notaries",
        "src": "f31cffbc",
        "ask": ("avokat", "Durrës"),
        "date": "2026-08-22",
        "updated": "2026-12-04",
        "topic": "Kërkim lokal",
        "work": None,
        "service": ("/seo/", "SEO dhe kërkim lokal"),

        "title": "Avokatë dhe noterë",
        "h1": "Askush nuk kërkon një avokat. Kërkojnë një dokument.",
        "summary": "Pse këshillat e zakonshme i rrinë keq këtij sektori, dhe "
                   "çfarë të bësh kur të kërkosh vlerësime nuk është e "
                   "thjeshtë.",
        "standfirst": "Një nga të paktët sektorë ku manuali i kërkimit lokal "
                      "duhet rishkruar në vend që të zbatohet.",
        "description": "Kërkimi lokal për avokatë dhe noterë në Shqipëri: "
                       "pse bota kërkon dokumentin dhe jo profesionin, dhe "
                       "çfarë të bësh kur vlerësimet janë të vështira.",
        "og_desc": "Bota shkruan dokumentin që i duhet, jo profesionin. Kjo "
                   "ndryshon çfarë duhet të jetë faqja.",

        "body": [
            ("Çfarë shkruan vërtet bota", [
                "<p>Jo profesionin. Gjënë që i duhet: një kontratë "
                "shitblerjeje, një prokurë, një trashëgimi, regjistrimin e "
                "një shoqërie, një përkthim të noterizuar.</p>",
                "<p>Një faqe e organizuar sipas fushave të praktikës i "
                "përgjigjet një pyetjeje që nuk e bëri askush. Një faqe për "
                "çdo dokument, e emërtuar si do ta emërtonte një klient, i "
                "përgjigjet pyetjes që shkroi.</p>",
            ]),
            ("Dy pyetjet para çdo telefonate", [
                "<p>Sa kushton, dhe sa kohë do. Zakonisht nuk janë mbi faqe, "
                "dhe të dyja bëhen në çdo telefonatë të parë, që janë mjaft "
                "telefonata që mund të ishin kërkesa nga njerëz tashmë të "
                "vendosur.</p>",
                "<p>Një interval me arsyen pse ndryshon mjafton. Heshtja "
                "lexohet si e shtrenjtë.</p>",
            ]),
            ("Vlerësimet, në një sektor ku të kërkosh është delikate", [
                "<p>Disa klientë nuk do të përmenden kurrë dhe disa çështje "
                "nuk diskutohen. Kjo është e vërtetë, dhe nuk është arsye "
                "për të mos pasur asnjë.</p>",
                "<p>Kërko për çështjet e zakonshme. Regjistrimi i një "
                "shoqërie, një kalim prone, një kopje e noterizuar. Ata "
                "klientë zakonisht janë të kënaqur dhe nuk kanë gjë delikate "
                "për të mbrojtur.</p>",
            ]),
            ("Të gjendesh në tri gjuhë", [
                "<p>Këtu pronat i blejnë njerëz që nuk lexojnë shqip. Një "
                "zyrë që publikon të njëjtin shpjegim në italisht dhe "
                "anglisht arrihet nga blerësit që kanë më shumë nevojë për "
                "noter dhe më pak gjasa të kenë një rekomandim.</p>",
            ]),
            ("Skeda bën më shumë këtu se zakonisht", [
                "<p>Bota zgjedh një zyrë afër pronës ose afër gjykatës, "
                "prandaj afërsia vendos më shumë këtu se në shumicën e "
                "sektorëve. Oraret, adresa e saktë, dhe një telefon ku "
                "përgjigjet dikush janë e gjithë skeda.</p>",
                "<p>Vendosi shërbimet si zëra të veçantë në vend të një "
                "rreshti. Secili është një gjë që dikush e kërkon me "
                "emër.</p>",
            ]),
            ("Çfarë tjetër i duhet një zyre ligjore", [
                "<p><a href=\"/geo/\">Kërkimi me AI</a>: disa njerëz tani ia "
                "bëjnë pyetjen ligjore fillimisht ChatGPT, dhe zyra që i ka "
                "përgjigjet me shkrim është ajo që ai mund të tregojë. <a "
                "href=\"/seo/\">SEO çdo muaj</a>, që çdo faqe për një dokument "
                "të mbetet e saktë kur ndryshon një tarifë ose një "
                "procedurë.</p>",
                "<p>Një <a href=\"/prices/\">automatizim</a> që e fut çdo "
                "kërkesë nga faqja në një listë të vetme me ditën kur erdhi, që "
                "asgjë të mos presë e palexuar në email. Një <a "
                "href=\"/prices/\">logo</a> aq serioze sa për letrën me kokë "
                "dhe tabelën te dera.</p>",
            ]),
        ],
        "payoff": "Na dërgo adresën dhe të themi për cilat dokumente je i "
                  "gjetshëm dhe për cilat jo.",
        "faq": [
            ("A është e pranueshme të publikohen çmimet?",
             "Për punën standarde dhe me tarifë fikse është normale dhe të "
             "filtron telefonatat. Për gjithçka që ndryshon me çështjen, "
             "publiko intervalin dhe çfarë e lëviz. Alternativa është që "
             "bota të hamendësojë, dhe zakonisht hamendëson lart."),
            ("A duhet të ketë secili profesionist faqen e vet?",
             "Po, nëse punojnë më shumë se një. Bota kërkon një person me "
             "emër më shpesh se sa mendojnë zyrat, dhe faqja me një foto, "
             "gjuhët e folura dhe fushat e mbuluara është ajo që gjendet."),
            ("Po konfidencialiteti i klientit mbi faqe?",
             "Asgjë nga ajo që duhet për t'u gjetur nuk kërkon të përmendësh "
             "një klient ose një çështje. Përshkruaje punën në përgjithësi, "
             "publiko se në çfarë konsiston një procedurë, dhe lëri rastet "
             "konkrete ku duhet të rrinë."),
            ("A na duhet një blog?",
             "Ju duhen shpjegime të asaj që bota po nënshkruan. Çfarë "
             "kontrollon vërtet një noter, çfarë mund dhe nuk mund të bëjë "
             "një prokurë, çfarë ndodh nëse mungon një dokument. Nuk është "
             "blog, është shërbimi i shpjeguar."),
            ("Klientët na vijnë nga goja në gojë. Pse të merremi?",
             "Sepse goja në gojë gjithnjë e më shpesh mbaron me dikë që "
             "kërkon emrin për të parë nëse ekziston. Nëse nuk kthehet gjë e "
             "arsyeshme, rekomandimi punon më pak se sa donte ai që e bëri."),
        ],
        "related": [("/seo/", "SEO dhe kërkim lokal"),
                    ("/web-design/", "Faqe interneti")],
    },

    {
        "slug": "gyms-and-fitness-studios",
        "src": "02fae36c",
        "ask": ("palestër", "Durrës"),
        "date": "2026-08-22",
        "updated": "2026-12-04",
        "topic": "Kërkim lokal",
        "work": None,
        "service": ("/seo/", "SEO dhe kërkim lokal"),

        "title": "Palestra dhe studio fitnesi në Durrës",
        "h1": "Vendimi merret para se të hyjë njeri brenda.",
        "summary": "Dy fakte vendosin gjithçka, zakonisht mungojnë të dyja, "
                   "dhe një gjë e tretë që këtu peshon më shumë se në çdo "
                   "sektor tjetër.",
        "standfirst": "Shkruar pasi pamë çfarë kontrollon vërtet bota para "
                      "se të zgjedhë ku të stërvitet.",
        "description": "Kërkimi lokal për palestra dhe studio fitnesi: dy "
                       "faktet që vendosin, pse fotot këtu peshojnë më "
                       "shumë, dhe çfarë të bësh me problemin e janarit.",
        "og_desc": "Çmimi dhe orari. Mungojnë pothuajse gjithmonë, dhe "
                   "vendosin para një vizite.",

        "body": [
            ("Çmimi dhe orari, ose asgjë", [
                "<p>Këto janë dy gjërat që kontrollon çdo person i vetëm, "
                "dhe dy gjërat që shumica e faqeve këtu i lënë jashtë. Një "
                "çmim që duhet ta kërkosh lexohet si një çmim që nuk do të "
                "të pëlqejë.</p>",
                "<p>Orari është më keq ta harrosh, sepse kush ka punë me "
                "orar fiks nuk vendos dot asgjë pa të. Kalon te një palestër "
                "që të vetin e ka publikuar.</p>",
            ]),
            ("Foto të sallës së vërtetë", [
                "<p>Askush nuk regjistrohet në një vend që nuk e ka parë. "
                "Fotot e gatshme me pajisje që shkëlqejnë në godinën e "
                "dikujt tjetër janë më keq se asnjë foto, sepse zhgënjimi "
                "vjen pas vizitës në vend që para saj.</p>",
                "<p>Fotografoje sallën ndërsa përdoret, nga dera, me dritë "
                "dite. Madhësia e hapësirës është ajo që bota po përpiqet të "
                "gjykojë.</p>",
            ]),
            ("Prova, dhe ku duhet të jetë", [
                "<p>Nëse seanca e parë është falas, i takon kreu i çdo "
                "faqeje, jo një faqe më vete. Është e vetmja ofertë që heq "
                "kundërshtimin e vërtetë, që nuk është çmimi por siklet.</p>",
            ]),
            ("Çfarë kërkon bota që mund ta marrësh", [
                "<p>Jo fjalën palestër. Emrin e një kursi, një orë të ditës, "
                "një synim, një lagje. Kush kërkon një kurs mëngjesi afër "
                "shtëpisë bën kërkim tjetër nga kush kërkon një "
                "palestër.</p>",
                "<p>Secila prej tyre është një faqe që mund ta kesh dhe që "
                "pothuajse asnjë konkurrent nuk do të mundohet ta "
                "shkruajë.</p>",
            ]),
            ("Pjesa sezonale, e planifikuar në vend që e duruar", [
                "<p>Kërkesat shpërthejnë në janar dhe shtator dhe bien në "
                "verë. Kjo parashikohet, prandaj faqet që u përgjigjen "
                "pyetjeve të janarit duhen shkruar në nëntor dhe jo gjatë "
                "vrullit.</p>",
                "<p>Kërkimi do muaj që të lëvizë. Ta publikosh një faqe "
                "javën që të duhet është ta publikosh një sezon vonë.</p>",
            ]),
            ("Çfarë tjetër i duhet një palestre", [
                "<p>Një <a href=\"/web-design/\">faqe interneti</a> me çmimin, "
                "orarin dhe fotot e sallës, gjërat që sipas këtij artikulli "
                "njerëzit i kontrollojnë të parat. Një <a href=\"/prices/\">CRM "
                "i thjeshtë</a> me ata që erdhën për provë, me një kujtesë për "
                "t'i marrë në telefon brenda javës.</p>",
                "<p><a href=\"/seo/\">SEO çdo muaj</a> që nga tetori, që faqet "
                "e janarit të gjenden kur vjen janari. Një <a "
                "href=\"/prices/\">logo</a> që shkon mbi një bluzë, një shishe "
                "uji dhe vitrinën.</p>",
            ]),
        ],
        "payoff": "Na dërgo adresën dhe të themi çfarë nuk arrin të zbulojë "
                  "ai që po zgjedh mes teje dhe vendit ngjitur.",
        "faq": [
            ("A duhet vërtet t'i publikojmë çmimet?",
             "Po, dhe kundërshtimi është gjithmonë se do t'i shohin "
             "konkurrentët. I dinë tashmë. Ai që nuk i di është ai që po "
             "vendos, dhe vendos kundër heshtjes më shpesh se kundër një "
             "numri."),
            ("A na duhet një aplikacion apo sistem rezervimi?",
             "Vetëm kur orari nuk hyn më në një faqe ose kur kthehet bota "
             "mbrapsht nga kurset e mbushura. Para asaj është kosto që "
             "zgjidh një problem që nuk e ke ende."),
            ("Si të konkurrojmë me një zinxhir aty pranë?",
             "Mbi atë që madhësia e pengon. Një instruktor me emër, një kurs "
             "me tetë veta në vend të dyzet, orare që u shkojnë atyre me "
             "turne. Një zinxhir nuk mund ta përshkruajë lagjen tënde dhe "
             "nuk do të provojë."),
            ("A janë ide e mirë fotot para dhe pas?",
             "Vetëm me leje, vetëm të vërteta, dhe më mirë me një fjali nga "
             "personi që është aty. Ato të blera ose të zmadhuara njihen "
             "menjëherë dhe kushtojnë besimin që faqja donte të ndërtonte."),
            ("Anëtarët na vijnë nga goja në gojë. A vlen kërkimi?",
             "Goja në gojë mbaron gjithsesi në një kërkim. Dikujt i flasin "
             "për ty, të kërkon, dhe nuk gjen as orar as çmim. Rekomandimi "
             "po e bënte punën e vet deri në atë çast."),
        ],
        "related": [("/seo/", "SEO dhe kërkim lokal"),
                    ("/meta-ads/", "Meta ads")],
    },

    {
        "slug": "builders-and-contractors",
        "src": "d8792fe7",
        "ask": ("kompani ndërtimi", "Durrës"),
        "date": "2026-08-22",
        "updated": "2026-12-04",
        "topic": "Kërkim lokal",
        "work": None,
        "service": ("/seo/", "SEO dhe kërkim lokal"),

        "title": "Ndërtues dhe kontraktorë në Durrës",
        "h1": "Të marrin në punë me prova. Shumica e faqeve s'kanë asnjë.",
        "summary": "Çfarë kërkon dikush që po shpenzon një shumë serioze, "
                   "dhe pse telefoni peshon më shumë se faqja.",
        "standfirst": "Sektori ku hendeku mes atyre të mirëve dhe atyre të "
                      "gjetshëmve është më i gjerë.",
        "description": "Kërkimi lokal për ndërtues dhe kontraktorë: si duhet "
                       "të duken provat e punës së kryer, pse përgjigjja në "
                       "telefon vendos më shumë se faqja, dhe çfarë kërkon "
                       "bota.",
        "og_desc": "Askush nuk dorëzon aq para mbi një premtim. Do të shohë "
                   "punë të përfunduara.",

        "body": [
            ("Punë të përfunduara, ose asgjë", [
                "<p>Ky është i gjithë sektori. Kush po vendos nëse të japë "
                "një shumë të madhe do të shohë dhoma që i ke mbaruar, me aq "
                "detaj sa të besojë se ke qenë atje.</p>",
                "<p>Dhjetë punë, nga ca foto secila, çfarë ishte dhe "
                "afërsisht sa zgjati. Ajo faqe i mund të gjitha faqet e "
                "tjera që mund të ndërtoje, dhe pothuajse askush në këtë "
                "sektor nuk e ka.</p>",
            ]),
            ("Para dhe pas, me para-në brenda", [
                "<p>Kuzhina e mbaruar vetëm nuk provon gjë, sepse një "
                "kuzhinë mund ta fotografojë kushdo. E njëjta dhomë më parë "
                "është ajo që e bën tënden dhe e bën punën të lexueshme.</p>",
                "<p>Që sot bëj foton e para-s në çdo kantier. Nuk kushton "
                "asgjë dhe është i vetmi version i kësaj që bind.</p>",
            ]),
            ("Kërkojnë punën, jo ty", [
                "<p>Rikonstruksion banjoje, riparim çatie, një shtesë, "
                "ngrohje nën dysheme. Secila është kërkim më vete dhe "
                "meriton faqen e vet që thotë në çfarë konsiston, çfarë e "
                "ndryshon çmimin, dhe sa zgjat.</p>",
                "<p>Një faqe e vetme që rendit çdo shërbim nuk konkurron për "
                "asnjërën prej tyre.</p>",
            ]),
            ("Pjesa që mund çdo faqe interneti", [
                "<p>Të përgjigjesh në telefon. Në këtë sektor ankesa më e "
                "zakonshme nuk është çmimi ose cilësia, është të mos të "
                "kthejnë përgjigje, dhe pjesën më të madhe të punës e merr "
                "kush u përgjigj i pari.</p>",
                "<p>Nëse je mbi një çati dhe nuk përgjigjesh dot, shkruaj "
                "mbi faqe kur e kthen telefonatën, dhe pastaj ktheje. Kthen "
                "më mirë se çdo gjë që mund të rregullojë një dizajner.</p>",
            ]),
            ("Gjërat e sikletshme", [
                "<p>Nëse je i licencuar dhe i siguruar. Nëse ka garanci dhe "
                "për sa. Çfarë ndodh nëse kantieri zgjatet. E pyesin të "
                "gjithë dhe nuk e publikon pothuajse askush.</p>",
                "<p>Të përgjigjesh me shkrim është mënyra më e lirë për t'u "
                "ndarë nga ata që e bëjnë të vështirë të besosh këtë "
                "sektor.</p>",
            ]),
            ("Çfarë tjetër i duhet një ndërtuesi", [
                "<p><a href=\"/meta-ads/\">Meta ads</a> që u tregojnë një "
                "kuzhinë ose një banjë të përfunduar pronarëve të rrugëve "
                "përreth, sa kohë fqinjët e kujtojnë ende skelën. Një <a "
                "href=\"/prices/\">logo</a> për furgonin, tabelën jashtë "
                "punimeve dhe ofertën.</p>",
                "<p>Ofertat, materialet dhe pagesat e çdo pune në <a "
                "href=\"/systems/\">një vend të vetëm në telefon</a>, në vend "
                "të 3 fletoreve. Një <a href=\"/prices/\">katalog</a> i "
                "përfundimeve që ofron, nga pllakat te dyert, për klientin që "
                "zgjedh në shtëpi.</p>",
            ]),
        ],
        "payoff": "Na dërgo adresën dhe të themi për cilat punë mund të "
                  "gjendeshe dhe nuk gjendesh.",
        "faq": [
            ("Nuk kemi foto nga punët e vjetra. Tani?",
             "Nis sot me kantierin në vazhdim dhe pyet dy klientë të kaluar "
             "nëse mund ta fotografosh dhomën e mbaruar. Shumica thonë po. "
             "Brenda një sezoni ke një faqe që nuk ekzistonte dhe që nuk "
             "blihej."),
            ("A duhet t'i publikojmë çmimet?",
             "Jo një çmim fiks, sepse askush nuk kuoton dot një kantier nga "
             "një faqe. Publiko çfarë e përcakton: sipërfaqja, gjendja e "
             "asaj që është, materialet. Është më e dobishme se një numër "
             "dhe është e ndershme."),
            ("A më duhet fare një faqe interneti?",
             "Është i vetmi vend ku një i panjohur mund të verifikojë se "
             "ekziston para se të dorëzojë para. Një skedë me foto dhe "
             "vlerësime bën një pjesë të punës, dhe pjesa që nuk e bën dot "
             "është të shpjegojë një punë me fjalët e tua."),
            ("Po vlerësimet e këqija nga kantieret e vështira?",
             "Në këtë sektor ndodhin më shpesh se gjetkë dhe një përgjigje "
             "publike e qetë vlen më shumë se sa kushton vlerësimi. Kush e "
             "lexon po vendos nëse je lloji i firmës që e trajton një "
             "problem apo që zhduket."),
            ("A duhet të jemi në çdo direktori sektori?",
             "Jo. Dy ose tri që bota këtu i përdor vërtet, të plotësuara si "
             "duhet dhe në përputhje me faqen, i mundin njëzet të mbushura "
             "përgjysmë. Përputhja është pjesa që numëron."),
        ],
        "related": [("/seo/", "SEO dhe kërkim lokal"),
                    ("/web-design/", "Faqe interneti")],
    },

    {
        "slug": "construction-company-websites",
        "src": "b3d4c60f",
        "ask": ("kompani ndërtimi", "Durrës"),
        "date": "2026-12-04",
        "updated": "2026-12-04",
        "topic": "Faqe interneti",
        "work": "toni-konstruksion",
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Faqe interneti për një kompani ndërtimi",
        "h1": "Një kompani ndërtimi zgjidhet nga ndërtesat që mund të tregojë.",
        "summary": "Çfarë duhet të tregojë faqja e një kompanie ndërtimi para "
                   "telefonatës së parë: projektet e mbaruara me shifrat e "
                   "tyre, punishtja dhe dokumentet.",
        "standfirst": "Një kontratë ndërtimi firmoset pasi klienti ka parë "
                      "çfarë ke ndërtuar më parë. Faqja është vendi i parë ku "
                      "shikon.",
        "description": "Çfarë i duhet faqes së një kompanie ndërtimi: një "
                       "nënfaqe për çdo projekt me sipërfaqen dhe çelikun, "
                       "punishtja dhe makineritë, certifikatat, dhe çdo gjuhë "
                       "që lexojnë klientët.",
        "og_desc": "Një nënfaqe për çdo projekt, me shifrat e saj, shet më "
                   "shumë se çdo slogan.",

        "body": [
            ("Çdo projekt ka nënfaqen e vet", [
                "<p>Një galeri me 50 foto thotë që ndërton. Një nënfaqe për "
                "çdo projekt thotë çfarë: çfarë ishte, ku, sa e madhe dhe me "
                "çfarë u ndërtua. Është faqja që klienti ia dërgon ortakut "
                "para se të të telefonojë.</p>",
                "<p>Për <a href=\"/work/toni-konstruksion/\">Toni "
                "Konstruksion</a> kjo do të thoshte 8 nënfaqe projektesh, të "
                "ndërtuara nga portofoli i vet, secila me sipërfaqen dhe, aty "
                "ku portofoli e jep, çelikun në ton.</p>",
            ]),
            ("Trego punishten dhe makineritë", [
                "<p>Një kompani që prodhon çelikun e vet, pret llamarinën e "
                "vet ose ka vinçat e vet duhet t'i tregojë. Kush krahason 3 "
                "oferta e lexon punishten si shenjë që kompania e kontrollon "
                "punën e vet.</p>",
                "<p>Lazeri i Toni Konstruksion ka nënfaqen e vet, të bërë me "
                "videot e pronarit: 4 klipe, 5 foto dhe përmasat e makinës. "
                "Më parë ishte një rresht në një listë.</p>",
            ]),
            ("Vendos dokumentet aty ku shikon klienti", [
                "<p>Certifikatat, sigurimi, standardet që plotësojnë saldimet "
                "ose betoni yt. Një klient i madh i kërkon gjithsesi, dhe një "
                "faqe që i rendit me institucionin që i lëshoi dhe datën i "
                "përgjigjet pyetjes para se të bëhet.</p>",
                "<p>Lidh skanimin e çdo certifikate. Një rresht logosh ku nuk "
                "klikon dot askush provon shumë më pak.</p>",
            ]),
            ("Shkruaje në gjuhën e klientëve të tu", [
                "<p>Një magazinë në Durrës mund të paguhet nga një kompani në "
                "Itali, menaxheri i së cilës lexon dhe kërkon në italisht. "
                "Nënfaqet e projekteve duhet të ekzistojnë në italisht, të "
                "shkruara e jo të kaluara në përkthyes automatik.</p>",
                "<p>Profili i kompanisë ka rëndësi edhe këtu. Faqja e Toni "
                "Konstruksion ka një të tillë në PDF në secilën nga 3 gjuhët e "
                "saj, gati për t'u dërguar pas telefonatës së parë.</p>",
            ]),
            ("Bëje të lehtë mesazhin e parë", [
                "<p>Një formular që pyet për përdorimin e ndërtesës, madhësinë "
                "e përafërt dhe qytetin të jep mjaftueshëm për të telefonuar "
                "me një përgjigje të vërtetë. Një buton WhatsApp bën të "
                "njëjtën gjë për klientin që preferon të shkruajë sesa të "
                "flasë.</p>",
                "<p>Një faqe kontakti vetëm me një adresë email humbet ndaj "
                "kompanisë që e bëri më të lehtë shkrimin.</p>",
            ]),
            ("Çfarë tjetër i duhet një kompanie ndërtimi", [
                "<p>Një <a href=\"/prices/\">katalog</a> i asaj që ndërton dhe "
                "furnizon, i faqosur me fotot e tua. <a "
                "href=\"/meta-ads/\">Meta ads</a> drejt qyteteve ku do punën e "
                "radhës. <a href=\"/seo/\">SEO</a>, që çdo nënfaqe projekti "
                "të gjendet nga kush kërkon atë lloj ndërtese.</p>",
                "<p>Dhe kur punët, materialet dhe pagesat e kalojnë tabelën "
                "Excel, një <a href=\"/systems/\">software i bërë për to</a> "
                "që e hap në kantier nga telefoni.</p>",
            ]),
        ],
        "payoff": "Na dërgo faqen tënde, ose 3 projektet e fundit, dhe të "
                  "themi çfarë mund të verifikojë sot një klient dhe çfarë "
                  "jo.",
        "faq": [
            ("Sa nënfaqe projektesh na duhen?",
             "Nis me 5 projektet për të cilat je më krenar, secili me shifrat "
             "e veta, dhe shto një sa herë dorëzon një ndërtesë. Pak nënfaqe "
             "të vërteta mundin një galeri me çdo punë."),
            ("Na duhet faqja në italisht?",
             "Po, nëse ndonjë nga klientët, ortakët ose furnitorët e tu punon "
             "nga Italia. Kërkojnë në italisht, dhe një faqe që mund t'ia "
             "dërgojnë një kolegu në gjuhën e tyre të kursen një takim."),
            ("Sa kushton një faqe e tillë?",
             "Qëndron te shkalla për më shumë faqe ose gjuhë, nga 800 €. <a "
             "href=\"/prices/\">Lista e çmimeve</a> thotë çfarë shton çdo "
             "shkallë."),
        ],
        "related": [("/web-design/", "Faqe interneti"),
                    ("/seo/", "SEO dhe kërkim lokal")],
    },
    {
        "slug": "solar-panel-installers",
        "src": "c022b357",
        "ask": ("instalues panelesh diellore", "Durrës"),
        "date": "2026-12-04",
        "updated": "2026-12-04",
        "topic": "Faqe interneti",
        "work": None,
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Faqe interneti për instaluesit e paneleve diellore",
        "h1": "Panelet diellore blihen me shifra. Trego të tuat, me datë.",
        "summary": "Çfarë i duhet faqes së një instaluesi panelesh: instalime "
                   "të vërteta me fuqinë e tyre, kursime me datë, dhe një "
                   "kërkesë oferte që pyet për faturën.",
        "standfirst": "Një ofertë për panele diellore është një premtim për "
                      "vite faturash drite. Faqja është vendi ku klienti "
                      "vendos nëse i beson.",
        "description": "Faqe për instalues panelesh diellore në Shqipëri dhe "
                       "Itali: instalime me kilovatët, kursime me datë, "
                       "formular që kërkon faturën, dhe manuale në shqip.",
        "og_desc": "Çdo shifër në faqen e një instaluesi panelesh do datë dhe "
                   "burim, përndryshe duket si premtim shitësi.",

        "body": [
            ("Trego instalimet, jo panelet", [
                "<p>Fotot e gatshme të paneleve mbi një çati nuk bindin "
                "askënd, sepse çdo instalues ka të njëjtat. Një nënfaqe për "
                "çdo instalim bind: ndërtesa, qyteti, fuqia në kilovat, "
                "invertori dhe muaji kur u ndez.</p>",
                "<p>Pyet çdo pronar nëse mund ta përmendësh qytetin dhe ta "
                "fotografosh çatinë. Shumica thonë po, dhe një hartë me "
                "instalime të vërteta pranë klientit është provë që një "
                "konkurrent nuk e kopjon dot.</p>",
            ]),
            ("Vendos një datë mbi çdo shifër", [
                "<p>Kursimi varet nga tarifa, dhe tarifat ndryshojnë. Një "
                "kursim pa datë kthehet në premtim shitësi ditën që lëviz "
                "tarifa. Shkruaj tarifën që përdore, dhe muajin kur e "
                "kontrollove, pranë çdo shifre që publikon.</p>",
                "<p>Kemi ndërtuar kalkulatorë me këtë rregull për <a "
                "href=\"/work/census-properties/\">Census Properties</a>, ku "
                "çdo shifër ka datën e vet ose thotë që nuk është e "
                "konfirmuar. Një vlerësim për panele fiton besim në të "
                "njëjtën mënyrë.</p>",
            ]),
            ("Kërko faturën, jo vetëm një numër telefoni", [
                "<p>Një kërkesë oferte e dobishme pyet për faturën e fundit të "
                "dritave, llojin e çatisë, dhe nëse ndërtesa është shtëpi apo "
                "biznes. Me to, telefonata e parë flet për një sistem të "
                "vërtetë e jo për një broshurë.</p>",
                "<p>Në WhatsApp të njëjtat pyetje mund të shkruhen në mesazhin "
                "e parë, ashtu si kërkesa për rezervim e <a "
                "href=\"/work/vila-flamuri/\">Vila Flamuri</a> shkruan datat "
                "dhe mysafirët për vizitorët e saj.</p>",
            ]),
            ("Jepu çative të bizneseve nënfaqe më vete", [
                "<p>Pronari i një fabrike dhe pronari i një shtëpie bëjnë "
                "pyetje të ndryshme. Biznesi do kthimin e investimit në vite, "
                "sipërfaqen e çatisë që i duhet sistemit dhe kush e "
                "mirëmban. Ato përgjigje meritojnë nënfaqe të veta, larg "
                "shtëpive.</p>",
            ]),
            ("Dorëzo manualet në shqip", [
                "<p>Invertorët dhe bateritë vijnë me manuale në anglisht ose "
                "në një gjuhë tjetër, rrallë në shqip. Klienti që lexon "
                "garancinë dhe kodet e gabimeve në gjuhën e vet e mban mend "
                "kush ia dha.</p>",
                "<p>I kthejmë manualet në shqip duke ruajtur faqosjen, me <a "
                "href=\"/prices/\">8 € faqja</a>, dhe e kemi bërë për më "
                "shumë se 100 manuale teknike deri tani.</p>",
            ]),
            ("Nga vjen pjesa tjetër e punës", [
                "<p>Një katalog i paneleve, invertorëve dhe baterive që "
                "instalon, i faqosur nga fletët teknike të prodhuesve dhe "
                "fotot e tua. <a href=\"/meta-ads/\">Meta ads</a> në muajt kur "
                "faturat janë më të larta. <a href=\"/seo/\">SEO çdo "
                "muaj</a>, sepse çdo qytet ku punon meriton nënfaqen e "
                "vet.</p>",
                "<p>Kur instalimet e kalojnë fletoren, një <a "
                "href=\"/systems/\">software që ndjek çdo punë</a> nga oferta "
                "deri ditën kur ndizet sistemi.</p>",
            ]),
        ],
        "payoff": "Na dërgo faqen tënde dhe qytetet ku instalon, dhe të themi "
                  "në cilat prej tyre të gjen sot një klient.",
        "faq": [
            ("A duhet të publikojë çmime një instalues?",
             "Publiko një interval për çdo madhësi sistemi, me datën dhe "
             "çfarë përfshin: panelet, invertorin, strukturën, instalimin. Një "
             "interval me datë ndihmon më shumë se një numër i vetëm, dhe "
             "mbetet i ndershëm kur lëvizin çmimet e pajisjeve."),
            ("Na duhet një nënfaqe për çdo qytet?",
             "Vetëm për qytetet ku ke instaluar ose do të instalosh. Çdo "
             "nënfaqe do diçka të vërtetë për atë qytet: një instalim atje, "
             "sa larg udhëton, kush përgjigjet."),
            ("Sa kushton faqja e një instaluesi?",
             "Nënfaqe instalimesh në dy ose tri gjuhë e vendosin te shkalla "
             "nga 800 €. <a href=\"/prices/\">Lista e çmimeve</a> ka çdo "
             "shkallë dhe çfarë shton."),
        ],
        "related": [("/web-design/", "Faqe interneti"),
                    ("/seo/", "SEO dhe kërkim lokal")],
    },
    {
        "slug": "seo-durres",
        "src": "4bece568",
        "date": "2026-08-22",
        "updated": "2026-08-22",
        "topic": "Kërkim lokal",
        "work": "iglisi-watch",
        "service": ("/seo/", "SEO dhe kërkim lokal"),

        "title": "SEO në Durrës",
        "h1": "Në Durrës harta nuk është pjesë e rezultatit. Është rezultati.",
        "summary": "Çfarë vendos vërtet cilat tri biznese shfaqen këtu, dhe "
                   "pse puna që i sjell është më e vogël se sa lë të "
                   "kuptohet sektori.",
        "standfirst": "Për një biznes klientët e të cilit janë pak kilometra "
                      "nga dera.",
        "description": "SEO në Durrës: çfarë vendos tri bizneset që Google "
                       "tregon në hartë këtu, sa pak prej tyre e kanë "
                       "fituar, dhe në çfarë konsiston puna.",
        "og_desc": "Vendosin tri vende në një hartë. Pothuajse asnjë "
                   "konkurrent nuk ka provuar seriozisht.",

        "body": [
            ("Çfarë tregon vërtet një kërkim në Durrës", [
                "<p>Shkruaj një zanat dhe Durrësin në një telefon dhe "
                "numëro çfarë del mbi rezultatet e zakonshme. Një hartë, "
                "pastaj tri biznese. Atë që rri poshtë e lexon një pakicë "
                "dhe pothuajse askush me nxitim.</p>",
                "<p>Pra synimi i ndershëm këtu është njëri nga ata tri "
                "vende, dhe gjithçka tjetër ose është rrugë drejt tij ose "
                "është shpërqendrim.</p>",
            ]),
            ("Çfarë vendos cilat tri", [
                "<p>Sa afër je me atë që po kërkon, që nuk e ndryshon dot. "
                "Sa e plotë është skeda jote, që mund ta mbarosh këtë javë. "
                "Dhe çfarë kanë thënë të tjerët për ty, që mund ta nisësh "
                "sot dhe që shumica e rivalëve nuk e kanë bërë kurrë.</p>",
                "<p>Dy nga tri përbërësit janë plotësisht nën kontrollin "
                "tënd dhe asnjëri nuk kërkon të prekësh faqen. Kjo është "
                "pjesa me të cilën nuk nis askush që shet tarifa mujore.</p>",
            ]),
            ("Durrësi është pellg aq i cekët sa i shihet fundi", [
                "<p>Hap skedat e bizneseve që sot rrinë mbi ty. Numëro "
                "fotot, lexo përshkrimin, shih nëse shërbimet janë renditur "
                "një nga një apo aspak.</p>",
                "<p>Në Durrës ai ushtrim përfundon pothuajse gjithmonë "
                "me të njëjtin përfundim: ai që po fiton nuk po bën gjë të "
                "zgjuar, është thjesht i vetmi që e plotësoi formularin.</p>",
            ]),
            ("Si dukej duke nisur nga zeroja", [
                "<p>Një dyqan orësh në Durrës nisi në maj pa faqe dhe pa një "
                "skedë që ta meritojë emrin. Grafiku në kryefaqen tonë është "
                "eksporti i tij nga Search Console, jo një vizatim, dhe "
                "faqja e rastit thotë cilat pjesë ishin skeda dhe cilat "
                "faqja.</p>",
                "<p>Ajo që nuk tregon është një shkurtore, sepse nuk kishte. "
                "Tregon punën e zakonshme të bërë me radhë.</p>",
            ]),
            ("Çfarë nuk do të bëjë", [
                "<p>Nuk do ta mbushë një dyqan brenda javës, dhe nuk do të "
                "ndihmojë fare nëse ajo që gjen bota është një numër ku nuk "
                "përgjigjet askush.</p>",
                "<p>Dhe nuk do të shpëtojë një biznes problemi i të cilit "
                "është oferta. Ua kemi thënë njerëzve që erdhën këtu për të "
                "blerë kërkim, dhe preferojmë ta themi sërish se sa t'i "
                "marrim paratë.</p>",
            ]),
        ],
        "payoff": "Na dërgo zanatin dhe e kërkojmë këtu, nga telefoni, dhe "
                  "të themi kush është në të tria dhe pse.",
        "faq": [
            ("Sa vlerësime më duhen për të qenë në të tria?",
             "Më pak se sa ke frikë, sepse cakun e vendos ai që është tashmë "
             "aty dhe jo një numër. Shih të tria aktualet, numëro të tyret, "
             "dhe e ke objektivin."),
            ("A ka rëndësi faqja nëse vendos harta?",
             "Ka rëndësi për vendimin, jo për pozicionin. Dikush të merr nga "
             "harta dhe pastaj kontrollon nëse dukesh i vërtetë, dhe ai "
             "kontroll ndodh mbi faqen tënde ose mbi asgjë."),
            ("Nuk jam në qendër. A është fatale?",
             "Jo, sepse nuk ka një pikë qendrore nga e cila mat Google. Mat "
             "nga vendi ku rri personi që kërkon, prandaj të jesh afër "
             "klientëve të tu ka më shumë rëndësi se të jesh afër mesit të "
             "qytetit."),
            ("A mund ta bëj pa punësuar askënd?",
             "Skedën dhe vlerësimet po, dhe janë të dyja që lëvizin të "
             "parat. Ajo që është e vështirë vetëm është të dish cilën gjë "
             "të zakonshme të bësh më pas, kur të dukshmet kanë mbaruar."),
            ("Po nëse klientët e mi janë vizitorë dhe jo vendas?",
             "Atëherë kërkimi ndodh në një gjuhë tjetër dhe shpesh para se "
             "të mbërrijnë, gjë që ndryshon çfarë duhet të thonë faqet por "
             "jo si funksionon harta. Duhet thënë që në bisedën e parë."),
        ],
        "related": [("/seo/", "SEO dhe kërkim lokal"),
                    ("/work/iglisi-watch/", "Iglisi Watch")],
    },

    {
        "slug": "seo-tirana",
        "src": "e2f56523",
        "date": "2026-08-22",
        "updated": "2026-08-22",
        "topic": "Kërkim lokal",
        "work": None,
        "service": ("/seo/", "SEO dhe kërkim lokal"),

        "title": "SEO në Tiranë",
        "h1": "Në Tiranë fjalët e gjera janë zënë. Tregu jo.",
        "summary": "Përballë çfarë ndodhet vërtet një studio nga Durrësi në "
                   "kryeqytet, dhe terreni ku ende fiton.",
        "standfirst": "Një lexim i ndershëm i një tregu ku disa konkurrentë "
                      "kanë dhjetë vjet avantazh.",
        "description": "SEO në Tiranë: përballë çfarë konkurron, pse termi i "
                       "gjerë zakonisht është kurth, dhe ku një biznes i "
                       "vogël ende fiton kërkimet që paguajnë.",
        "og_desc": "Të humbësh fjalën më të gjerë kushton më pak se sa do të "
                   "donte të besoje ai që ta shet.",

        "body": [
            ("Çfarë të vë përpara vërtet Tirana", [
                "<p>Biznese që publikojnë që para se ti të regjistroje një "
                "domen, agjenci me buxhet për këtë, dhe ca marka kombëtare "
                "që pozicionohen në Tiranë pa u munduar sepse pozicionohen "
                "kudo.</p>",
                "<p>Asgjë prej tyre nuk rregullohet me mund këtë vit, dhe "
                "çdo propozim që nuk nis me këtë të kërkon të financosh një "
                "shkollim.</p>",
            ]),
            ("Fjala më e gjerë e Tiranës zakonisht është objektivi i gabuar", [
                "<p>Termi i vetëm i gjerë që e duan të gjithë është i "
                "shtrenjtë, i ngadaltë dhe plot njerëz që ende po "
                "krahasojnë. Poshtë tij rrinë frazat që shkruan dikush kur "
                "ka vendosur tashmë, dhe ato janë më të qeta, më të lira dhe "
                "vlejnë më shumë për vizitë.</p>",
                "<p>Të fitosh një term për të cilin nuk flet askush, që "
                "pesëmbëdhjetë veta në javë e shkruajnë me kuletën hapur, i "
                "mund humbjen e atij për të cilin flasin të gjithë.</p>",
            ]),
            ("Ku e kemi vërtet avantazhin", [
                "<p>Shpejtësia dhe të qenit i gjetshëm. Një faqe rishkruhet "
                "ditën që e kërkon, sepse nuk ka radhë, nuk ka menaxher "
                "llogarie dhe nuk ka biletë. Duket pak derisa ke pritur tri "
                "javë për një ndryshim çmimi.</p>",
                "<p>Sa më e madhe agjencia me të cilën të krahasojnë, aq më "
                "shumë kjo është gjëja që nuk e kopjojnë dot.</p>",
            ]),
            ("Vlerësimet vendosin sapo je në garë", [
                "<p>Në këtë madhësi disa biznese janë mjaftueshëm afër në "
                "gjithçka tjetër sa zgjedhjen e bën ajo që shkruan të "
                "tjerët. Vlen si kur je i treti ashtu edhe kur je i "
                "teti.</p>",
                "<p>Është edhe e vetmja levë që nuk kushton asgjë dhe mbi të "
                "cilën pothuajse askush nuk punon me metodë.</p>",
            ]),
            ("Kur do të të thoshim mos u mundo", [
                "<p>Nëse ajo që shet vendoset vetëm nga çmimi dhe dikush më "
                "i madh kushton më pak, kërkimi do të të sjellë vizitorë që "
                "ikin. Reklama do të ta thoshte brenda dy javësh me më pak "
                "para se një vit durim.</p>",
                "<p>Ua kemi thënë kërkesave nga Tirana. Është përgjigjja "
                "që na kushton punën dhe është prapëseprapë e drejta.</p>",
            ]),
        ],
        "payoff": "Na thuaj termin që do dhe lexojmë kush e mban tani dhe "
                  "nëse ia vlen t'i shkosh pas.",
        "faq": [
            ("A është më e vështirë këtu se në bregdet?",
             "Për termat e gjerë, mjaft. Për një shërbim specifik në një "
             "lagje specifike, shpesh jo, sepse ata që mbajnë termat e gjerë "
             "rrallë mundohen të shkruajnë faqet specifike."),
            ("A më duhet zyrë në kryeqytet për t'u pozicionuar atje?",
             "Për rezultatet e zakonshme jo, ato nuk i drejtohen një vendi. "
             "Për hartën vlen një adresë e vërtetë në qytet, dhe një e marrë "
             "me qira ku nuk punon askush zakonisht zbulohet."),
            ("Pas sa kohe ka kuptim ta gjykosh?",
             "Më shumë se në bregdet, sepse konkurrenca është më e thellë "
             "dhe gjithçka që po provon të kalosh ka më shumë histori. "
             "Llogarit muaj dhe gëzohu nëse skeda lëviz më herët."),
            ("A nuk ia vlen më mirë të paguaj reklamën?",
             "Shpesh po, në fillim, dhe ta themi. Reklama të tregon brenda "
             "javësh cilat fjalë sjellin blerës, dhe ajo përgjigje e bën "
             "punën e ngadaltë të synojë diçka në vend që të hamendësojë."),
            ("Çfarë mund të kontrollojmë para se të vendosim?",
             "Faqet e klientëve këtu, dhe faqja që po lexon. Janë ndërtuar në "
             "të njëjtën mënyrë, prandaj nëse shpejtësia dhe struktura mbajnë "
             "nën një mjet, ajo është puna dhe jo një përshkrim."),
        ],
        "related": [("/seo/", "SEO dhe kërkim lokal"),
                    ("/audit/", "Një auditim falas")],
    },

    {
        "slug": "seo-pavia",
        "src": "931ae232",
        "date": "2026-08-22",
        "updated": "2026-08-22",
        "topic": "Kërkim lokal",
        "work": None,
        "service": ("/seo/", "SEO dhe kërkim lokal"),

        "title": "SEO në Pavia",
        "h1": "Pavia i humbet kërkimet e veta te Milano, 35 kilometra në veri.",
        "summary": "Ku ikën kërkesa vendase, pse agjencitë e qytetit të madh "
                   "kushtojnë sa ai qytet, dhe ku ndalet rrjedhja.",
        "standfirst": "Për një biznes në Pavia që i sheh klientët të "
                      "kërkojnë këtu dhe pastaj të blejnë diku tjetër.",
        "description": "SEO në Pavia: pse kërkesa vendase rrëshqet drejt "
                       "Milanos, ku ndalet, dhe çfarë mund të bëjë një "
                       "biznes i qytetit pa paguar çmimet e kryeqendrës.",
        "og_desc": "Njerëzit kërkojnë këtu dhe blejnë në Milano. Kërkimi "
                   "lokal është aty ku ndalet ajo rrjedhje.",

        "body": [
            ("Kërkesa rrëshqet drejt veriut", [
                "<p>Dikush në Pavia kërkon një gjë, nuk gjen asgjë bindëse "
                "afër, dhe gjysmë ore më vonë e blen në Milano. Kjo nuk "
                "është përtaci. Rezultati vendas nuk i dha asnjë arsye për "
                "të mbetur.</p>",
                "<p>Ndërkohë agjencitë e qytetit të madh bëjnë oferta për "
                "një treg të kësaj madhësie me çmimet e një tregu disa herë "
                "më të madh, prandaj biznesi i këtushëm shtrëngohet nga të "
                "dyja anët njëherësh.</p>",
            ]),
            ("Ku ndalet vërtet rrjedhja", [
                "<p>Dikujt që kërkon duke qëndruar në Pavia i shfaqet Pavia. "
                "Ky është avantazh strukturor dhe jo taktikë, dhe të takon "
                "ty e jo agjencisë në Milano që po provon të ta shesë.</p>",
                "<p>Qëllimi nuk është të dalësh i pari për një fjalë të "
                "gjerë. Është të kapësh dikë brenda njëzet minutave kur ende "
                "po vendos nëse të udhëtojë, dhe ajo dritare fitohet me "
                "gjëra të mërzitshme: orare të vërteta, një çmim, dhe një "
                "numër ku përgjigjet dikush.</p>",
            ]),
            ("Popullsia e Pavias ndryshon gjatë vitit", [
                "<p>Ky është qytet universitar, dhe kjo do të thotë më shumë "
                "se sa që ka studentë. Do të thotë se një pjesë e klientelës "
                "së shumë bizneseve mbërrin në vjeshtë, zhduket në korrik, "
                "dhe rinis nga e para me njerëz të tjerë.</p>",
                "<p>Kush i shet asaj pjese ka një publik që nuk e njeh dhe "
                "që i kërkon të gjitha nga e para. Për ata ti ekziston vetëm "
                "nëse gjendesh, sepse nuk kanë kë të pyesin.</p>",
            ]),
            ("Me çfarë konkurron vërtet në Pavia", [
                "<p>Hap faqet e konkurrentëve të tu në Pavia. Një pjesë e "
                "mirë janë ndërtuar vite më parë dhe nuk janë prekur që "
                "atëherë, dhe faqja e tyre në Facebook është më e "
                "përditësuar se faqja e internetit.</p>",
                "<p>Kjo do të thotë se hendeku nuk mbyllet me diçka të "
                "sofistikuar. Mbyllet me një faqe për çdo gjë që shet "
                "vërtet, e shkruar ashtu si do ta shpjegoje me zë.</p>",
            ]),
            ("Si të na gjykosh para se të angazhohesh", [
                "<p>Çdo agjenci që konkurron për këtë faqe do të shkruajë për "
                "dekada përvoje, dhe ti nuk ke asnjë mënyrë të verifikosh qoftë "
                "edhe një prej tyre. Gjyko më mirë gjërat e verifikueshme.</p>",
                "<p>Ajo që kemi janë katër klientë me emër, secili me një "
                "faqe këtu që thotë çfarë ndryshoi dhe çfarë jo, puna e "
                "dorëzuar në italisht, dhe një numër ku përgjigjet dikush. "
                "Nëse do të takohemi në Pavia, kërkoje dhe e "
                "organizojmë.</p>",
            ]),
        ],
        "payoff": "Na dërgo adresën e faqes dhe e lexojmë në italisht, "
                  "pastaj të themi çfarë do të ndryshonim dhe në çfarë "
                  "radhe.",
        "faq": [
            ("A e keni selinë në Pavia?",
             "Studioja është në Durrës, në Shqipëri, dhe puna për Italinë "
             "bëhet në italisht. Nëse të duhet të takohemi personalisht në "
             "Pavia, kërkoje dhe e organizojmë."),
            ("Si e dimë se puna është e mirë?",
             "Hap faqet e klientëve mbi këtë sajt. Secila thotë çfarë u ndërtua, "
             "çfarë ndryshoi dhe çfarë jo, dhe njëra mban një eksport nga Search "
             "Console në vend të një mbiemri."),
            ("Pse të mos marrim dikë nga Milano?",
             "Mundesh, dhe për disa gjëra ka kuptim. Ajo që paguan është një "
             "strukturë e përmasuar për klientë shumë më të mëdhenj se ti, "
             "dhe puna jote shkon në fund të një radhe të ndërtuar për ata."),
            ("Puna shkruhet në italisht apo përkthehet?",
             "Shkruhet në italisht. Një faqe e përkthyer tradhtohet që në "
             "rreshtin e dytë dhe klientët e tu e vënë re para Google."),
            ("Nga nis?",
             "Nga një auditim falas i faqes që ke, që thotë çfarë do të "
             "ndryshonim dhe në çfarë radhe. Nuk të duhet të vendosësh gjë "
             "më parë dhe nuk të detyron në asgjë."),
        ],
        "related": [("/seo/", "SEO dhe kërkim lokal"),
                    ("/audit/", "Një auditim falas")],
    },

    {
        "slug": "seo-milano",
        "src": "de18f8c6",
        "date": "2026-08-22",
        "updated": "2026-08-22",
        "topic": "Kërkim lokal",
        "work": None,
        "service": ("/seo/", "SEO dhe kërkim lokal"),

        "title": "SEO në Milano",
        "h1": "Milano nuk është një treg. Janë dyzet.",
        "summary": "Pse një biznes lagjeje paguan për një qytet të tërë, dhe "
                   "çfarë ndryshon kur pushon së bëri këtë.",
        "standfirst": "Për dikë që shërben tetë rrugë dhe vazhdon t'i "
                      "ofrojnë një plan për dy milionë veta.",
        "description": "SEO në Milano për një biznes lagjeje: pse qyteti "
                       "ndahet në zona, cili gabim kushton më shumë, dhe kur "
                       "jemi zgjedhja e gabuar.",
        "og_desc": "Shërben tetë rrugë. Dikush të shiti një plan për dy "
                   "milionë veta.",

        "body": [
            ("Qyteti thyhet në zona", [
                "<p>Kërko nga Isola dhe merr Isolën. Kërko nga Citta Studi "
                "dhe merr Citta Studin. Për shumë biznese konkurrenca e "
                "vërtetë nuk është gjithë Milano, janë gjashtë a shtatë "
                "vendet brenda të njëjtës ecje.</p>",
                "<p>Kjo e ndryshon llogarinë brutalisht. Përballë gjithë "
                "qytetit problemi yt është i stërmadh. Përballë rrezes sate "
                "është një listë emrash që mund t'i hapësh një nga një "
                "brenda një pasditeje.</p>",
            ]),
            ("Gabimi që kushton më shumë", [
                "<p>Të blesh ambicie mbarëqytetëse për një biznes lagjeje. "
                "Shitet lehtë, sepse numri i madh duket si numri i duhur, "
                "dhe raportet që vijnë pas janë plot njerëz që nuk do të "
                "vijnë kurrë te ti.</p>",
                "<p>Shenja është gjithmonë e njëjta: shifrat ngjiten dhe "
                "telefoni jo. Kur ndodh kjo, problemi pothuajse kurrë nuk "
                "është sa punë u bë, është kundër cilës rreze u bë.</p>",
            ]),
            ("Çfarë e fiton vërtet një lagje", [
                "<p>Të njëjtat gjëra të mërzitshme, por të matura kundër "
                "atyre gjashtë a shtatë emrave në vend të dy mijëve. Orare "
                "të vërteta, foto të vendit të vërtetë, një çmim ose një "
                "interval, dhe vlerësime të freskëta.</p>",
                "<p>Ndryshimi është se këtu e di saktësisht kë duhet të "
                "kalosh, dhe janë aq pak sa mund t'i shohësh të gjithë para "
                "se të vendosësh çfarë të bësh të parën.</p>",
            ]),
            ("Kur jemi zgjedhja e gabuar", [
                "<p>Nëse të duhet një fushatë kombëtare, një strukturë që "
                "mban disa furnitorë, ose dikush që rri në mbledhje të "
                "brendshme çdo javë. Nuk jemi ajo dhe nuk bëjmë sikur "
                "jemi.</p>",
                "<p>Dhe nëse klientët e tu nuk janë të këtushëm. Kush shet "
                "në gjithë Italinë, ose rron me turistë kalimtarë, po shikon "
                "levën e gabuar, dhe preferojmë ta themi tani se pas tre "
                "muajsh pune.</p>",
            ]),
            ("Puna bëhet nga larg", [
                "<p>Studioja është në Durrës dhe Milano arrihet me WhatsApp, "
                "email dhe një ekran të përbashkët. Çdo faqe që kemi ndërtuar "
                "del në italisht përveç shqipes dhe anglishtes, prandaj të "
                "shkruash për një lexues italian këtu është gjëja e zakonshme "
                "dhe jo një nder.</p>",
                "<p>Klientët që kemi janë mbi këtë faqe me emër, secili me një "
                "faqe që thotë çfarë ndryshoi dhe çfarë jo. Kjo është e "
                "verifikueshme, që është më shumë se sa është ndonjëherë një "
                "mbiemër për përvojën.</p>",
            ]),
        ],
        "payoff": "Na thuaj zonën tënde dhe kë e quan konkurrent, dhe të "
                  "themi sa janë vërtet dhe çfarë i mban mbi ty.",
        "faq": [
            ("A mund të pozicionohet një biznes i vogël në Milano?",
             "Brenda rrezes së vet po, dhe shpesh më lehtë se në një qytet "
             "të vogël, sepse fqinjët janë pak dhe pothuajse asnjëri nuk e "
             "ka plotësuar skedën si duhet. Përgjatë gjithë qytetit është "
             "pyetje tjetër dhe përgjigjja zakonisht është jo."),
            ("Si ta kuptoj cila është rrezja ime?",
             "Shih nga vijnë klientët që ke tashmë. Nëse pothuajse të gjithë "
             "vijnë në këmbë ose dy stacione metroje larg, ajo është rrezja, "
             "dhe pjesa tjetër e qytetit është publik që po e paguan dhe nuk "
             "e shërben dot."),
            ("A nuk jeni shumë të vegjël për këtë qytet?",
             "Për disa punë po, dhe e themi që në fillim. Për një dyqan, një "
             "studio ose një lokal që do të gjendet në zonën e vet, madhësia "
             "nuk është ajo që duhet: duhet dikush që e bën punën dhe "
             "përgjigjet."),
            ("A mund të takohemi para se të vendosim?",
             "Po, dhe kjo është arsyeja pse ekziston kjo faqe. Një kafe nuk "
             "na detyron asnjërin dhe sqaron brenda njëzet minutash atë që "
             "një propozim me shkrim nuk e sqaron në dhjetë faqe."),
            ("Si krahasohet kostoja me një agjenci të këtushme?",
             "Më e ulët, por nuk është arsyeja për të zgjedhur. Arsyeja "
             "është se flet me atë që e bën punën. Nëse çmimi është e vetmja "
             "gjë që ka rëndësi, ka opsione më të lira se ne dhe do t'i "
             "gjesh."),
        ],
        "related": [("/seo/", "SEO dhe kërkim lokal"),
                    ("/blog/seo-pavia/", "SEO në Pavia")],
    },

    {
        "slug": "when-a-spreadsheet-stops-being-enough",
        "src": "a47261a4",
        "date": "2026-08-27",
        "updated": "2026-08-27",
        "topic": "Software me porosi",
        "work": "iglisi-watch",
        "service": ("/systems/", "Software me porosi"),

        "title": "Kur një fletëllogaritëse nuk mjafton më",
        "h1": "Një fletëllogaritëse dorëzohet ditën që duhet të jetë në dy vende.",
        "summary": "Një fletëllogaritëse mban derisa dikush t'i bëjë një kopje të dytë.",
        "standfirst": "Një skedar, një person, një vend: shkëlqyeshëm. Telashet nisin te dy.",
        "description": "Si ta kuptosh që një fletëllogaritëse nuk i shkon më një biznesi të "
                       "vogël, treguar me një dyqan orësh në Durrës që mbajti një bllok sa "
                       "mundi.",
        "og_desc": "Një skedar, një person, një vend. Telashet nisin te dy.",

        "body": [
            ("Në ç'është vërtet e mirë një fletëllogaritëse", [
                "<p>Është mënyra më e shpejtë e shpikur ndonjëherë për t'iu përgjigjur një "
                "pyetjeje që e bën një herë të vetme. Pa projekt, pa hyrje, pa licencë. Për "
                "shumicën e asaj që numëron një biznes i vogël, ky është mjeti i duhur dhe e "
                "themi.</p>",
                "<p>Kemi hequr më shumë se një njeri nga ideja për të ndërtuar software, dhe "
                "arsyeja është thuajse gjithmonë e njëjta: kishin një pyetje, jo një "
                "proces.</p>",
            ]),
            ("Dita kur nuk mjafton më", [
                "<p>Shiko kopjen e dytë. Dikush mban një version në telefon sepse ai i "
                "tavolinës nuk është me të. Tani ka dy përgjigje për të njëjtën pyetje dhe "
                "askush nuk di të thotë cila është më e vjetër.</p>",
                "<p>Iglisi Watch mbërriti aty me një bllok. Riparimet shkruheshin te banaku i "
                "punës, shitjet ndodhnin te arka, dhe blloku mund të ishte vetëm në njërin "
                "prej të dyve.</p>",
                "<p>Shenja është një vend i dytë ku mbahet e vërteta, pavarësisht sasisë.</p>",
            ]),
            ("Çfarë e zëvendësoi", [
                "<p>Jo një fletëllogaritëse më të madhe. Një sistem që mban riparimet, stokun "
                "dhe paratë në 5 rreshta të ndarë, plus një bibliotekë reference që vazhdon "
                "të punojë në një dhomë pas pa sinjal, sepse aty pas bëhet puna.</p>",
                "<p>Kjo e fundit ka më shumë rëndësi nga sa duket. Një software që ka nevojë "
                "për lidhje për të dhënë përgjigje nuk është i disponueshëm pikërisht kur "
                "dikush është para teje dhe pret.</p>",
            ]),
            ("Kur u themi njerëzve ta mbajnë fletëllogaritësen", [
                "<p>Nëse skedarin e mban një person i vetëm dhe puna bëhet në një vend të "
                "vetëm, mbaje. Nëse procesi ndryshon çdo muaj, mbaje, sepse një software "
                "ndryshohet më ngadalë se një kolonë.</p>",
                "<p>Më mirë ta themi tani sesa të të ndërtojmë diçka që pas një viti do ta "
                "urresh.</p>",
            ]),
        ],
        "payoff": "Na thuaj ç'mban në dy vende dhe cilës kopje i beson. Zakonisht ajo pyetje "
                  "e mbyll bisedën me një mesazh.",
        "related": [("/systems/", "Software me porosi"), ("/web-design/", "Faqe interneti")],
    },
    {
        "slug": "sold-in-the-shop-gone-from-the-site",
        "src": "f0e41580",
        "date": "2026-08-27",
        "updated": "2026-08-27",
        "topic": "Software me porosi",
        "work": "iglisi-watch",
        "service": ("/systems/", "Software me porosi"),

        "title": "Arka dhe faqja duhet të jenë e njëjta gjë",
        "h1": "Shitur te arka, dhe jashtë faqes rreth një minutë më pas.",
        "summary": "Distanca mes dyqanit dhe faqes së dyqanit matet me kliente të zhgënjyer.",
        "standfirst": "Askush nuk do të reklamojë diçka që e ka shitur tashmë. Ndodh sepse të "
                      "dyja jetojnë ndaras.",
        "description": "Pse një faqe dhe arka e një dyqani largohen nga njëra tjetra, sa "
                       "kushton kur ndodh, dhe si një dyqan orësh në Durrës i mban bashkë pa "
                       "i prekur njeri kompjuterin.",
        "og_desc": "Askush nuk do të reklamojë diçka që e ka shitur tashmë.",

        "body": [
            ("Difekti që askush nuk e vë re derisa e vë re një klient", [
                "<p>Faqja thotë se diçka ka. Dyqani e shiti të shtunën. I pari që e merr vesh "
                "është dikush që bëri rrugë, ose që priti përgjigje, dhe kjo është mënyra më "
                "e keqe e mundshme që të dalë në shesh.</p>",
                "<p>Askush nuk është i pakujdesshëm. Dy sistemet nuk u njohën kurrë me njëri tjetrin.</p>",
            ]),
            ("Si funksionon te Iglisi Watch", [
                "<p>Një orë e shitur te arka pushon së ofruari në faqe rreth një minutë më "
                "pas, dhe askush nuk hap laptop që kjo të ndodhë. Shitja regjistrohet aty ku "
                "ndodh shitja, dhe faqja ndjek.</p>",
                "<p>Të shtosh një të re e vë të njëjtën makinë në drejtimin tjetër: faqja e "
                "produktit, lista e dyqanit, sitemap dhe çdo shifër e shkruar në tekstin "
                "përreth lëvizin bashkë, në të 3 gjuhët.</p>",
            ]),
            ("Pse rreth një minutë dhe jo menjëherë", [
                "<p>Menjëherë kushton më shumë nga sa vlen këtu. Një minutë i kalon të gjithë "
                "që ecin deri te një laptop, dhe të ndërtosh për një minutë do të thotë që "
                "gjëja vazhdon të punojë kur interneti në dyqan nuk punon.</p>",
                "<p>Të zgjedhësh me qëllim numrin më të gjerë është thuajse gjithmonë ajo që "
                "e bën të besueshëm një software të vogël.</p>",
            ]),
            ("Çfarë duhet për ta pasur", [
                "<p>Një vend i vetëm ku regjistrohet një shitje, dhe një rregull për kë fiton "
                "kur të dyja nuk pajtohen. Pjesa më e madhe e punës është ta vendosësh, jo ta "
                "shkruash.</p>",
            ]),
        ],
        "payoff": "Nëse faqja dhe dyqani yt tashmë nuk pajtohen, na thuaj ku. Shpesh "
                  "përgjigjja është një rregull, jo një rindërtim.",
        "related": [("/systems/", "Software me porosi"), ("/work/iglisi-watch/", "Iglisi Watch")],
    },
    {
        "slug": "what-custom-software-costs-to-run",
        "src": "c4b73d1e",
        "date": "2026-08-27",
        "updated": "2026-08-27",
        "topic": "Software me porosi",
        "work": "iglisi-watch",
        "service": ("/systems/", "Software me porosi"),

        "title": "Sa kushton mbajtja e një software me porosi",
        "h1": "Fatura që nuk vjen çdo muaj.",
        "summary": "Një software i ndërtuar nuk ka licencë. Ka gjithsesi kosto, dhe ia vlen "
                   "të thuhen para se të blesh.",
        "standfirst": "Askush nuk të dërgon faturë në mars. Njerëzit nuk e besojnë deri në marsin tjetër.",
        "description": "Sa kushton vërtet të mbash në këmbë një software me porosi për një "
                       "biznes të vogël, ç'zotëron në fund, dhe kur qiraja e një software tjetër është përgjigjja më e mirë.",
        "og_desc": "Askush nuk të dërgon faturë në mars. Sa kushton ta mbash në këmbë një software me porosi, dhe çfarë është e jotja.",

        "body": [
            ("Kostoja që mungon", [
                "<p>Nuk ka pagesë për përdorues dhe nuk ka rinovim vjetor, sepse nuk ka kë të "
                "paguash. Zotërimi dhe qiraja ndahen aty, dhe përgjatë 5 vitesh zakonisht është shifra më e madhe në "
                "krahasim.</p>",
            ]),
            ("Çfarë kushton vërtet", [
                "<p>Strehimi, që në këtë madhësi është pak. Një domen. Dhe ndryshimi: ditën "
                "që biznesi nis të bëjë diçka të re, dikush duhet ta bëjë software-in të "
                "pajtohet. Ajo është kostoja e vërtetë e mbajtjes dhe më mirë ta kuotojmë "
                "sesa të bëjmë sikur nuk ekziston.</p>",
                "<p>Asgjë tjetër nuk mbërrin. Asnjë vend pune që harrove se po e paguaje, "
                "asnjë nivel që e kishe kaluar pa e vënë re.</p>",
            ]),
            ("Çfarë do të thotë ta zotërosh ditën që ikën", [
                "<p>Kodi dhe të dhënat janë tëtë, në llogarinë tënde, dhe një zhvillues "
                "tjetër mund t'i marrë në dorë. Kjo fjali shkruhet lehtë, prandaj verifikoje "
                "me këdo që ta thotë, ne përfshirë: pyet ku rri dhe në emër të kujt "
                "është.</p>",
                "<p>Një software që nuk e merr dot me vete është me qira, sido që ta quajë "
                "fatura.</p>",
            ]),
            ("Kur marrja me qira është përgjigjja e duhur", [
                "<p>Nëse një mjet e bën tashmë punën për çmimin e një kafeje në muaj, blije "
                "mjetin. Të ndërtosh diçka për t'i shpëtuar një abonimi të vogël është "
                "marrëveshje e keqe dhe do ta themi.</p>",
                "<p>Ndërtimi fiton kur procesi është yti dhe asnjë produkt nuk i përshtatet, "
                "gjë që është më e rrallë nga sa do të donin ata që shesin zhvillim.</p>",
            ]),
        ],
        "payoff": "Na thuaj sa paguan çdo muaj dhe ç'bën me të. Nëse një mjet e mbulon "
                  "tashmë, të tregojmë mjetin.",
        "related": [("/systems/", "Software me porosi"), ("/audit/", "Një auditim falas")],
    },
    {
        "slug": "seo-bergamo",
        "src": "7045c4a3",
        "date": "2026-08-30",
        "updated": "2026-08-30",
        "topic": "Kërkim lokal",
        "work": None,
        "service": ("/seo/", "SEO dhe kërkim lokal"),

        "title": "SEO në Bergamo",
        "h1": "Bergamo nuk ia dorëzon kërkimet e veta Milanos.",
        "summary": "50 kilometra nga qyteti që thith gjithçka, dhe kërkesa rri këtu. "
                   "Kjo ndryshon kundër kujt po luan.",
        "standfirst": "Një aeroport, një spital, një universitet dhe një popullsi që e quan veten "
                      "bergamaske para se lombarde.",
        "description": "Pse Bergamo e mban kërkesën lokale që qytetet më afër Milanos e humbin, "
                       "kundër kujt konkurron vërtet, dhe ku shkon më larg një buxhet i vogël.",
        "og_desc": "50 kilometra nga Milano, dhe kërkesa rri këtu.",

        "body": [
            ("Kërkimet mbeten brenda qytetit", [
                "<p>Kush në Bergamo ka kaldajën e prishur shkruan zanatin dhe qytetin, ose "
                "shkruan zanatin dhe e lë telefonin ta vërë qytetin. T'ua zgjerojë kërkimin "
                "deri në Milano nuk i shkon ndër mend, sepse asgjë në javën e tij nuk shkon "
                "nga ajo anë.</p>",
                "<p>Krahasoje me një qytet të së njëjtës madhësi brenda rrethit të Milanos, "
                "ku e njëjta pyetje rrëshqet drejt veriut dhe biznesi dy rrugë më tutje nuk "
                "del kurrë brenda saj.</p>",
            ]),
            ("Do të thotë që rivalin e ke në qytet", [
                "<p>Nuk po luan kundër agjencive të kryeqytetit. Po luan kundër firmave të "
                "tjera të zanatit tënd këtu, dhe ato numërohen. Ajo është një ndeshje që "
                "një buxhet i vogël e fiton vërtet, gjë që 50 kilometra më në jug nuk ndodh "
                "gati kurrë.</p>",
                "<p>Hap një dritare anonime, kërko zanatin tënd plus Bergamo dhe shëno kush "
                "del. Ajo listë është konkurrenca jote e vërtetë dhe zakonisht të habit se "
                "sa e shkurtër është.</p>",
            ]),
            ("Këtu profili në Google bën pjesën më të madhe", [
                "<p>Në një qytet të kësaj madhësie blloku i hartës rri mbi gjithçka dhe e "
                "mbyll pyetjen para se lidhjet blu të marrin radhën. Një profil i plotë, me "
                "foto të vërteta, orare të sakta dhe vlerësime të freskëta, e mund një faqe "
                "më të mirë të lidhur me një profil bosh.</p>",
                "<p>Dhe pastaj rregullimi nuk kushton asgjë, prandaj nisim nga aty dhe e "
                "themi para se dikush të firmosë ndonjë gjë.</p>",
            ]),
            ("Ku e gabon çmimin një agjenci nga Milano", [
                "<p>Mendon me volumet e Milanos dhe preventivon me volumet e Milanos. "
                "Tarifa mujore që ka kuptim kundër 40 firmave të grumbulluara në një lagje "
                "është forma e gabuar për një qytet ku gjithë fusha hyn në një ekran.</p>",
            ]),
            ("Si të na gjykosh para se të angazhohesh", [
                "<p>Kërko auditimin, lexoje, dhe shih nëse gjëja e parë për të rregulluar "
                "kushton para. Nëse kushton, pyet pse. Në shumicën e faqeve bergamaske tri "
                "ndërhyrjet e para janë falas dhe duam ta dish që në javën e parë.</p>",
            ]),
        ],
        "faq": [
            ("A keni seli në Bergamo?",
             "Jo. Punojmë nga Durrësi, në Shqipëri, dhe gjithçka bëhet nga larg, në "
             "italisht. Të qenit fizikisht afër ka pushuar së vendosuri për këtë zanat "
             "prej disa vitesh. Vendos nëse puna është e mirë dhe nëse në fund është e "
             "jotja."),
            ("A keni klientë italianë tashmë?",
             "Jo ende. Rezultatet e botuara në këtë faqe vijnë nga biznese shqiptare, "
             "dhe preferojmë ta shkruajmë atë fjali sesa të lëmë të kuptohet një "
             "portofol që nuk e kemi fituar. Ajo që zhvendoset është metoda, dhe numrat "
             "që botojmë mund t'i kontrollosh."),
            ("Pse të mos marr dikë nga Bergamo?",
             "Nëse është më i zoti ose kushton më pak për atë që të duhet, merre. Pyete "
             "çfarë do të rregullonte të parën dhe nëse kushton gjë. Përgjigja thotë për "
             "një studio më shumë se çdo faqe portofoli."),
            ("Sa kalon para se të lëvizë diçka?",
             "Profili në Google mund të lëvizë brenda pak javësh, sepse gati të gjithë "
             "janë plotësuar përgjysmë. Rezultatet poshtë duan më shumë, zakonisht midis "
             "6 dhe 12 muajve, dhe kush premton më shpejt po të shet diçka tjetër."),
            ("Nga nis kjo punë?",
             "Nga një auditim falas i faqes që ke tashmë. Merr një PDF që thotë çfarë "
             "punon, çfarë jo, dhe çfarë do të rregullonim të parën, me radhë. Mbetet i "
             "yti nëse na punëson ose jo."),
        ],
        "payoff": "Kërko zanatin tënd plus Bergamo dhe numëro kush del. Na dërgo atë listë "
                  "dhe të themi çfarë të ndan nga ajo.",
        "related": [("/blog/seo-milano/", "SEO në Milano"),
                    ("/glossary/map-listing/", "Ç'është profili në Google?")],
    },
    {
        "slug": "seo-brescia",
        "src": "ed8cab81",
        "date": "2026-08-30",
        "updated": "2026-08-30",
        "topic": "Kërkim lokal",
        "work": None,
        "service": ("/seo/", "SEO dhe kërkim lokal"),

        "title": "SEO në Brescia",
        "h1": "30 kërkime në muaj mund të jenë numri i duhur.",
        "summary": "Një qytet industrial ku pothuajse gjithçka u shitet bizneseve të tjera, "
                   "dhe trafiku është gjëja e gabuar për t'u numëruar.",
        "standfirst": "Brescia u shet më shumë ndërmarrjeve se sa kalimtarëve. Kur ndodh kjo, "
                      "kërkimi punon ndryshe.",
        "description": "Pse ndjekja e trafikut e lexon keq një qytet prodhues, sa vlen vërtet një "
                       "kërkim me pak volum në Brescia, dhe si të dallosh një muaj të mirë nga një "
                       "i ngarkuar.",
        "og_desc": "Një qytet industrial ku trafiku është gjëja e gabuar për t'u numëruar.",

        "body": [
            ("Këtu paratë lëvizin mes ndërmarrjeve", [
                "<p>Brescia rron me metalpunues, përpunime, valvola dhe firmat që i "
                "furnizojnë. Kush kërkon një nënkontraktor nuk po shikon vitrinat. Ka një "
                "vizatim, një tolerancë dhe një afat, dhe shkruan diçka të ngushtë e "
                "teknike.</p>",
                "<p>Atë kërkim ndoshta e bëjnë 30 veta në një muaj në gjithë provincën. Të "
                "tridhjetët kanë një buxhet dhe një arsye.</p>",
            ]),
            ("Një raport trafiku do ta quajë muaj të dobët", [
                "<p>Çdo panel i rendit faqet sipas vizitave, prandaj faqja që sjell 30 "
                "blerës të kualifikuar bie poshtë artikullit që sjell 3.000 veta që nuk do "
                "të blejnë kurrë asgjë. Studiot gjykohen mbi grafikun, prandaj ndjekin "
                "grafikun.</p>",
                "<p>Preferojmë të gjykohemi mbi cilat kërkesa mbërritën dhe sa vlenin, dhe "
                "të themi kur një numër shkoi nga ana e gabuar dhe pse.</p>",
            ]),
            ("Shkruaj për vizatimin, jo për kategorinë", [
                "<p>Një faqe me titull Përpunime mekanike konkurron me të gjithë. Një faqe "
                "që thotë materialin, procesin, tolerancën që mban dhe masat që merr nuk "
                "konkurron gati me askënd, dhe i përgjigjet pyetjes që blerësi shkroi "
                "vërtet.</p>",
                "<p>Ato faqe janë të mërzitshme për këdo jashtë zanatit. Brenda tij, janë "
                "furnizuesi i parë që e kuptoi punën.</p>",
            ]),
            ("Çfarë të masësh në vend të vizitave", [
                "<p>Numëro kërkesat që përmendin një pjesë ose një përpunim. Numëro ato që "
                "erdhën me një vizatim bashkangjitur. Numëro sa u kthyen në ofertë. Tri të "
                "tilla në një muaj janë faqe që punon, çfarëdo të thotë grafiku.</p>",
            ]),
            ("Kur nuk jemi studioja e duhur", [
                "<p>Nëse i shet publikut me volum, gati gjithçka e shkruar më sipër pushon "
                "së vlejturi dhe duhet një qasje tjetër. Thuaje në mesazhin e parë dhe të "
                "themi me ndershmëri nëse jemi apo jo.</p>",
            ]),
        ],
        "faq": [
            ("A ka volum të mjaftueshëm sa t'ia vlejë?",
             "Për një dyqan publiku jo, dhe do ta thoshim. Për një furnizues pyetja "
             "është e gabuar: të duhen blerësit që ekzistojnë, jo më shumë blerës. Në "
             "këtë zanat një klient i vetëm i ri mund të vlejë më shumë se një vit "
             "trafik."),
            ("Klientët tanë vijnë nga panairet dhe goja më gojë.",
             "Gati të gjithë, dhe kjo nuk do të ndryshojë. Ndryshon çfarë ndodh pasi "
             "dikush dëgjon emrin tënd dhe të kërkon, gjë që tani e bëjnë të gjithë. Një "
             "faqe e hollë humb në heshtje rekomandime të fituara tashmë."),
            ("A na duhet faqja edhe në anglisht?",
             "Nëse eksporton po, dhe vlen më shumë se sa vlen për shumë faqe italiane. "
             "Një blerës gjerman që kërkon në gjermanisht nuk gjen një faqe vetëm në "
             "italisht, dhe një përkthim i bërë si duhet është punë më e vogël se vetë "
             "faqja."),
            ("Kush i shkruan faqet teknike?",
             "Substancën e jep ti dhe shkrimin e bëjmë ne. Jashtë kapanonit tënd askush "
             "nuk i njeh tolerancat e tua, dhe një faqe që i shpik e zbulon blerësi i "
             "parë që e lexon."),
            ("Sa kushton?",
             "Varet nga sa faqe i duhen vërtet gamës sate, dhe kjo kuptohet vetëm duke "
             "parë. Auditimi është falas dhe nuk sjell me vete asnjë takim."),
        ],
        "payoff": "Na thuaj gjënë më të ngushtë që një blerës mund të shkruajë duke pasur "
                  "prapë nevojë për ty. Nga ajo fjali nis puna.",
        "related": [("/blog/seo-bergamo/", "SEO në Bergamo"),
                    ("/meta-ads/", "Meta ads")],
    },
    {
        "slug": "seo-como",
        "src": "98aa624e",
        "date": "2026-08-30",
        "updated": "2026-08-30",
        "topic": "Kërkim lokal",
        "work": None,
        "service": ("/seo/", "SEO dhe kërkim lokal"),

        "title": "SEO në Como",
        "h1": "Në verë klientët të kërkojnë në një gjuhë që nuk e boton.",
        "summary": "Një qytet liqeni publiku i të cilit ndryshon gjuhë dhe qëllim me stinën, "
                   "dhe një faqe që i shërben vetëm njërit.",
        "standfirst": "Në shkurt kërkimet janë italiane dhe praktike. Në korrik janë angleze e "
                      "gjermane, dhe nisin nga larg.",
        "description": "Si ndryshon gjatë vitit publiku që kërkon në Como, pse një faqe në një "
                       "gjuhë të vetme humbet pjesën më të madhe, dhe çfarë duhet gatuar para se "
                       "të nisë stina.",
        "og_desc": "Në korrik klientët të kërkojnë në një gjuhë që faqja jote nuk e flet.",

        "body": [
            ("Viti në të vërtetë janë dy tregje", [
                "<p>Jashtë stine kërkojnë ata që jetojnë këtu, në italisht, gjëra praktike. "
                "Në stinë mbërrin një publik i dytë nga jashtë kufirit, që kërkon në "
                "anglisht ose gjermanisht, shpesh para se të ketë dalë nga shtëpia.</p>",
                "<p>Duan gjëra të ndryshme dhe i shkruajnë ndryshe. Një faqe e menduar për "
                "publikun e parë është e padukshme për të dytin pikërisht në muajt që "
                "paguajnë vitin.</p>",
            ]),
            ("Të përkthesh dhe të shkruash nuk janë e njëjta punë", [
                "<p>Një faqe angleze e kaluar në një përkthyes ndihet që në rreshtin e "
                "dytë, dhe kush po vendos ku të kalojë një javë e vë re para çdo motori. E "
                "shkruar si duhet, në anglisht, nga dikush që lexoi çfarë ofron vërtet, ajo "
                "faqe konkurron.</p>",
                "<p>Kjo faqe del në tri gjuhë për të njëjtën arsye, dhe asnjëra nga të "
                "trija nuk është kopja automatike e një tjetre.</p>",
            ]),
            ("Kërkojnë para se të nisen për udhëtim", [
                "<p>Kush në Mynih po planifikon një javë në liqen kërkon në mars. Profili "
                "yt, fotot e tua dhe çmimet e tua krahasohen ndërsa qyteti është bosh dhe "
                "ndërsa ty të vjen më pak se kujtdo të mendosh për to.</p>",
                "<p>Puna duhet mbaruar para stinës, që në praktikë do të thotë nisur gjatë "
                "asaj të mëparshme.</p>",
            ]),
            ("Këtu fotot peshojnë më shumë se teksti", [
                "<p>Aty ku njerëzit zgjedhin nëse të vijnë, vendosin pamjet. Fotografi të "
                "vërteta të vendit të vërtetë, bërë me dritë të mirë, lëvizin më shumë "
                "rezervime se çdo rishkrim, dhe nëse auditimi e gjen atë do të të themi të "
                "shpenzosh më parë aty.</p>",
            ]),
            ("Çfarë nuk do të bënim këtu", [
                "<p>Nuk do të të shisnim një gjuhë të katërt vetëm se mundet. Çdo gjuhë që "
                "boton është një gjuhë që dikush duhet ta mbajë të përditësuar, dhe një "
                "faqe gjermane e ngrirë është më keq se asnjë faqe gjermane.</p>",
            ]),
        ],
        "faq": [
            ("Cilat gjuhë sjellin vërtet këtu?",
             "Italishtja për qarkullimin e banorëve, anglishtja si gjuhë e dytë e "
             "përbashkët, gjermanishtja nga vijnë vizitorët. Radha ndryshon nga biznesi "
             "në biznes dhe auditimi thotë cila vlen për tëndin në vend që ta "
             "hamendësojë."),
            ("Nuk mund të përdorim një përkthyes automatik?",
             "Mundesh, dhe për një menu ndoshta mjafton. Për diçka mes së cilës dikush "
             "po zgjedh lexohet si e lënë pas dore, dhe e lënë pas dore është e vetmja "
             "ndjesi që kushton një rezervim."),
            ("Kur duhet bërë puna?",
             "Në vjeshtë dhe në dimër, që të jetë mbaruar dhe indeksuar para se dikush "
             "të nisë të planifikojë. Një punë e porositur në qershor ndihmon vitin "
             "tjetër, jo këtë."),
            ("A punoni me hotele dhe bujtina?",
             "Po, dhe në këtë faqe ka një shkrim më të gjatë se si portalet e zhvendosën "
             "pikën nga ku nis ai kërkim. Shkurt: dera ka lëvizur dhe gati të gjithë po "
             "lyejnë ende atë të vjetrën."),
            ("A ia vlen profili në Google për ne?",
             "Po, më shumë se në zanate të tjera, sepse mban bashkë fotot dhe vlerësimet "
             "pikërisht aty ku njerëzit shohin të parën gjë."),
        ],
        "payoff": "Na thuaj cilët muaj e paguajnë vitin tënd. Të themi çfarë duhet të jetë "
                  "gati para se të nisin.",
        "related": [("/blog/seo-varese/", "SEO në Varese"),
                    ("/glossary/seo/", "Ç'është SEO?")],
    },
    {
        "slug": "seo-varese",
        "src": "1476f870",
        "date": "2026-08-30",
        "updated": "2026-08-30",
        "topic": "Kërkim lokal",
        "work": None,
        "service": ("/seo/", "SEO dhe kërkim lokal"),

        "title": "SEO në Varese",
        "h1": "Klienti yt kërkon nga ku punon, jo nga ku banon.",
        "summary": "Një provincë udhëtarësh ku telefoni që bën pyetjen rri gjetkë gjithë "
                   "ditën, dhe afër meje bie në vendin e gabuar.",
        "standfirst": "Dhjetëra mijëra veta dalin nga Varese çdo mëngjes dhe kërkojnë gjëra "
                      "ndërsa janë larg.",
        "description": "Pse kërkimi i lidhur me vendndodhjen e gabon shenjën në një provincë "
                       "udhëtarësh, çfarë u ndodh kërkimeve afër meje, dhe si të gjendesh "
                       "gjithsesi.",
        "og_desc": "Afër meje përgjigjet nga ku rri telefoni, jo nga ku jeton klienti.",

        "body": [
            ("Afër meje do të thotë afër telefonit", [
                "<p>Një motor i përgjigjet një pyetjeje vendi nga aty ku ndodhet pajisja. "
                "Për dikë që jeton në Varese dhe punon në Milano ose përtej kufirit, ai "
                "vend është i gabuar për gati gjithë ditën, dhe biznesi yt nuk është në "
                "përgjigjen që merr.</p>",
                "<p>Nuk janë klientë të humbur. Janë klientë të cilëve u shfaqet dikush "
                "tjetër ndërsa rrinë në tavolinë.</p>",
            ]),
            ("Prandaj qyteti duhet të jetë në fjalë", [
                "<p>Nëse faqet e tua thonë vetëm zanatin, varesh nga telefoni për vendin, "
                "dhe vendin do të ta vërë gabim. Faqet që përmendin komunën, komunat fqinje "
                "dhe provincën gjenden nga dikush që kërkon 60 kilometra larg me gjithë "
                "ndërmend të kthehet në shtëpi.</p>",
                "<p>Është punë pa lavdi dhe është gati gjithë ndryshimi.</p>",
            ]),
            ("Oraret në profil po punojnë vërtet", [
                "<p>Një udhëtar nuk kalon dot në orën dy të pasdites. Nëse profili thotë se "
                "mbyll në pesë as nuk provon, dhe nëse ai orar është i gabuar sepse askush "
                "nuk e ka prekur që vitin e kaluar, po nis larg pikërisht ata që mund të "
                "mbërrinin.</p>",
                "<p>E shtuna, mbrëmja vonë dhe fakti nëse u përgjigjesh mesazheve jashtë "
                "orarit vendosin këtu më shumë se gjetkë.</p>",
            ]),
            ("Kufiri shton një qëllim të dytë", [
                "<p>Një pjesë e kësaj province punon në Zvicër dhe fiton atje. Sa është e "
                "gatshme të paguajë, dhe sa rrugë bën për të, nuk është ajo që parashikon "
                "një model i ndërtuar mbi mesataret italiane.</p>",
            ]),
            ("Çfarë do të shihnim të parën", [
                "<p>Nëse oraret e tua janë të vërteta, nëse emrat e komunave dalin diku në "
                "tekstin e faqeve, dhe nëse dikush mund të të shkruajë jashtë orarit e të "
                "marrë përgjigje. Asnjëra nga të trija nuk kushton asgjë.</p>",
            ]),
        ],
        "faq": [
            ("Si e marr vesh nëse problemi është ky?",
             "Kërko zanatin tënd plus komunën nga një telefon ndërsa je gjetkë, dhe shih "
             "nëse del. Gati të gjithë kanë kërkuar vetëm nga brenda dyqanit të tyre, ku "
             "rezultati duket gjithmonë në rregull."),
            ("A duhet të synoj edhe Milanon?",
             "Zakonisht jo. Do të konkurroje me të gjithë në një treg shumë më të madh "
             "për njerëz që nuk kanë arsye të vijnë te ti. Të fitosh provincën tënde dhe "
             "udhëtarët e saj është ndeshje më e vogël dhe më e mirë."),
            ("A vlen edhe për Gallarate dhe Busto Arsizio?",
             "Po, dhe në mënyrë më të prerë, sepse aeroporti shton një skemë të tretë "
             "mbi atë të udhëtimit. E njëjta punë, me emra të tjerë komunash brenda."),
            ("Ne renditemi tashmë për komunën. Mjafton?",
             "Është një nisje e mirë dhe nuk është gjithë provinca. Shih nga vijnë "
             "vërtet klientët e tu me makinë, pastaj kontrollo nëse ato vende dalin diku "
             "në faqen tënde."),
            ("Çfarë mbulon auditimi falas?",
             "Çfarë bën mirë faqja, ku janë boshllëqet, dhe çfarë do të rregullonim të "
             "parën, me radhë. Vjen si PDF dhe për ta marrë nuk duhet asnjë takim."),
        ],
        "payoff": "Kërkohu nga zyra jote në një qytet tjetër dhe shih çfarë kthehet. Na dërgo "
                  "pamjen e ekranit.",
        "related": [("/blog/seo-pavia/", "SEO në Pavia"),
                    ("/glossary/ranking/", "Ç'është renditja?")],
    },
    {
        "slug": "what-seo-costs-in-italy",
        "src": "d920db1b",
        "date": "2026-08-30",
        "updated": "2026-12-04",
        "topic": "Kërkim lokal",
        "work": None,
        "service": ("/seo/", "SEO dhe kërkim lokal"),

        "title": "Sa kushton SEO në Itali",
        "h1": "Puna e parë ka një çmim. Për të tjerat duhet parë më parë.",
        "summary": "Çfarë e lëviz vërtet çmimin e punës për kërkimin në Itali, dhe pyetjet që "
                   "tregojnë nëse një ofertë është menduar.",
        "standfirst": "Nga ne kushton 700 €, vetëm një herë. Katër gjëra e "
                      "vendosin çdo shifër më të lartë, dhe një studio që e "
                      "hedh pa i njohur ka hamendësuar.",
        "description": "Sa kushton SEO në Itali: nga ne 700 €, një herë. Çfarë "
                       "e rrit një ofertë, si lexohet ajo, dhe çfarë duhet të "
                       "të pyesë më parë një studio.",
        "og_desc": "SEO nga ne kushton 700 €, vetëm një herë. Katër gjëra "
                   "vendosin çfarë vjen më pas.",

        "body": [
            ("Çfarë e lëviz vërtet shifrën", [
                "<p>Sa faqe i duhen vërtet gamës sate. Sa konkurrencë rri tashmë mbi fjalët "
                "që do. Nëse faqja që ke riparohet apo duhet rindërtuar. Dhe sa gjuhë "
                "boton, sepse secila është shkrim më vete dhe një gjë më shumë për t'u "
                "mbajtur e përditësuar.</p>",
                "<p>Ndrysho njërën nga ato të katra dhe shifra lëviz shumë. Prandaj <a href=\"/prices/\">lista jonë e çmimeve</a> ka një "
                "çmim për punën e parë dhe një për muajt pas saj, por asnjë "
                "për konkurrimin mbi fjalët më të kërkuara.</p>",
            ]),
            ("Çfarë mbulojnë çmimet e shkruara", [
                "<p>Puna e parë është gati e njëjta për të gjithë: difektet e "
                "faqes, çfarë thotë çdo nënfaqe, dhe profili i Google. Ajo "
                "mund të ketë një çmim, dhe i yni është 700 €, vetëm një herë. "
                "Mund ta ketë edhe puna mujore, me ose pa të parën: 300 €. "
                "Të konkurrosh mbi fjalët më të kërkuara jo, sepse varet nga "
                "kush rri tashmë mbi ty.</p>",
                "<p>Një pjesë e punës së parë nuk kushton asgjë, dhe themi "
                "cila është para se të flitet për para.</p>",
            ]),
            ("Si lexohet një ofertë që e ke tashmë në dorë", [
                "<p>Pyet çfarë ndodh muajin e parë dhe çfarë ndodh të gjashtin, dhe shih "
                "nëse përgjigjet ndryshojnë. Pyet çfarë të mbetet në fund. Pyet kush "
                "shkruan. Që një studio të shesë me një të vjetër dhe të dorëzojë me një të "
                "ri ndodh mjaft shpesh sa pyetja të jetë e drejtë.</p>",
                "<p>Pastaj pyet çfarë do të bënin të parën nëse nuk paguaje asgjë. Ajo "
                "është përgjigja që tregon më shumë.</p>",
            ]),
            ("Ku një ofertë italiane ndryshon nga një shqiptare", [
                "<p>Nga konkurrenca, kryesisht. I njëjti zanat në një qytet lombard ka më "
                "shumë rivalë të konsoliduar me faqe më të vjetra se sa ka në Durrës, "
                "prandaj puna zgjat më shumë dhe shifra e thotë. Të bësh sikur jo do të "
                "ishte mënyra më e shpejtë për të zhgënjyer dikë.</p>",
            ]),
            ("Çfarë të thotë auditimi falas para se të shpenzosh", [
                "<p>Çfarë bën mirë faqja, ku janë boshllëqet, dhe çfarë do të riparonim të "
                "parën, me radhë. Vjen si PDF brenda 24 orëve dhe mbetet i yti nëse punëson "
                "dikë ose jo, edhe nëse e çon te një studio tjetër.</p>",
            ]),
        ],
        "faq": [
            ("Kushton më pak sepse nuk jeni në Itali?",
             "Zakonisht po, dhe preferojmë ta themi qartë sesa të bëjmë sikur arsyeja "
             "është diçka më lajkatare. Këtu kostot janë më të ulëta. Ajo që duhet të "
             "krahasosh është puna dhe çfarë të mbetet në fund, jo kodi postar nga i "
             "cili u bë."),
            ("Punoni me tarifë mujore apo me projekt?",
             "Të dyja. Puna e parë kushton 700 €, vetëm një herë. Puna "
             "mujore, me ose pa të parën, kushton 300 € dhe ndalet kur ta thuash ti, dhe "
             "një kontratë për një vit kushton 3.000 €. Konkurrimi mbi fjalët më të kërkuara merr "
             "ofertë pas auditimit."),
            ("Çfarë më mbetet nëse ndalemi?",
             "Domeni, kodi dhe çdo llogari, në emrin tënd që ditën e parë. Është e "
             "vetmja marrëveshje që të lë të lirë të ikësh nga ne pa i kërkuar leje "
             "askujt."),
            ("A mund të nis me diçka të vogël?",
             "Po, dhe zakonisht është radha e arsyeshme. Rregullo profilin, rregullo të "
             "metat e dukshme të faqes, shih çfarë lëviz për ca muaj, pastaj vendos nëse "
             "ia vlen të bësh diçka më të madhe."),
            ("A do të më thoni nëse është më mirë të mos shpenzoj?",
             "Po, dhe ndodh. Nëse këtë tremujor reklama të shërben më shumë se puna për "
             "kërkimin, auditimi do ta thotë atë, edhe pse është përgjigja që na sjell "
             "më pak."),
        ],
        "payoff": "Na dërgo adresën dhe fjalët për të cilat do të doje të dilje. Merr "
                  "auditimin dhe nuk ka asnjë takim në mes.",
        "related": [("/seo/", "SEO dhe kërkim lokal"),
                    ("/glossary/audit/", "Ç'është një auditim?")],
    },
    {
        "slug": "aio-aeo-geo",
        "src": "3f60a6e0",
        "date": "2026-09-03",
        "updated": "2026-09-03",
        "topic": "Kërkimi me AI",
        "work": None,
        "service": ("/geo/", "Kërkimi me AI"),

        "title": "AIO, AEO dhe GEO janë tre emra për një punë",
        "h1": "Tre shkurtesa, një punë e vetme.",
        "summary": "Tre etiketa arritën për të njëjtën gjë brenda një viti, dhe "
                   "dallimi mes tyre është kush po e vë emrin.",
        "standfirst": "Shkronjat vazhdojnë të ndryshojnë. Puna që duhet bërë në faqen "
                      "tënde, jo.",
        "description": "AIO, AEO dhe GEO krah për krah: nga vjen secila etiketë, çfarë "
                       "kanë vërtet të përbashkët, dhe çfarë do të thotë kur një prej "
                       "tyre shfaqet në një ofertë.",
        "og_desc": "Tre etiketa, një punë, dhe një arsye pse emri vazhdon të lëvizë.",

        "body": [
            ("Çfarë do të thotë secila",
             ["<p>AIO është AI optimisation. AEO është answer engine optimisation. GEO "
              "është generative engine optimisation. Të tria përshkruajnë të njëjtën "
              "gjë: të përmendesh kur dikush pyet një asistent për një biznes si i "
              "yti.</p>",
              "<p>Asnjë institucion nuk i ndau këta emra. U shpikën veç e veç, "
              "kryesisht nga njerëz që kishin nevojë për një fjalë për një shërbim që "
              "kishin nisur të shesin, dhe të tria mbetën.</p>"]),
            ("Çfarë kanë të përbashkët",
             ["<p>Gjithçka që ka peshë. Një faqe që i përgjigjet pyetjes nën titullin "
              "që e bën, të dhëna të biznesit që përputhen kudo ku i gjen një makinë, "
              "dhe faqe të tjera që e vërtetojnë atë që pretendon jotja.</p>",
              "<p>Askush nuk ka përshkruar deri tani një teknikë që ndihmon nën një prej "
              "këtyre etiketave dhe nën të tjerat jo, sepse në thelb i drejtohen po "
              "atyre sistemeve të pakta.</p>"]),
            ("Pse emri vazhdon të lëvizë",
             ["<p>Një fjalë e re shitet më lehtë se një e mbushur. SEO mbart njëzet vjet "
              "debate për sa kushton dhe nëse funksionoi. Një shkurtesë e sapoformuar "
              "nuk mbart ende asnjë, dhe kjo i vjen për shtat atij që e shtyp i "
              "pari.</p>",
              "<p>Nuk ka gjë të pazakontë në këtë, dhe as gjë për t'u zemëruar. "
              "Thjesht do të thotë që etiketa në një ofertë tregon kur dikush ka "
              "nisur t'i ofrojë këtë shërbim, jo sa mirë e bën.</p>"]),
            ("Çfarë të pyesësh kur një prej tyre shfaqet në një ofertë",
             ["<p>Pyet çfarë ndryshon në faqe, me çfarë radhe, dhe si duket muaji i "
              "parë. Një përgjigje e vërtetë përmend faqe dhe fjali. Një e zbrazët "
              "përsërit shkurtesën dhe kalon më tej.</p>",
              "<p>Pastaj pyet çfarë thotë sot një asistent për biznesin, para se puna "
              "të nisë. Kush nuk mund ta thotë këtë, nuk po mat atë gjë që etiketa "
              "pretendon.</p>"]),
        ],

        "faq": [
            ("A është AIO punë e ndryshme nga GEO?",
             "Në asnjë mënyrë që dikush ka arritur ta përshkruajë. Një ofertë që i ndan "
             "dhe i çmon veç e veç është një ofertë për të cilën vlen të bëhen pyetje."),
            ("Cilën nga të triat duhet të përdor?",
             "Atë që kuptojnë klientët e tu dhe kontabilisti yt. Ne shkruajmë kërkim "
             "me AI, sepse një dyqanxhi e lexon një herë dhe e kupton, dhe shkurtesat i "
             "mbajmë pranë që të dyja të takohen."),
            ("A do të vijë një shkurtesë e re t'i zëvendësojë?",
             "Ka gjasa, dhe do të përshkruajë sërish të njëjtën punë. Prova që i mbijeton "
             "çdo riemërtimi është e thjeshtë: hap një asistent dhe shih nëse të "
             "përmend."),
        ],

        "payoff": "Dërgona adresën dhe qytetin, dhe të themi për cilën nga të triat "
                  "faqja jote është gati. Zakonisht është e njëjta përgjigje për të "
                  "tria.",
        "related": [("/geo/", "Kërkimi me AI"),
                    ("/glossary/geo/", "Ç'është GEO?")],
    },
    {
        "slug": "ai-search-como",
        "src": "845391f7",
        "date": "2026-09-03",
        "updated": "2026-09-03",
        "topic": "Kërkimi me AI",
        "work": None,
        "service": ("/geo/", "Kërkimi me AI"),

        "title": "Kërkimi me AI në Como",
        "h1": "Një asistent i përgjigjet klientit tënd të verës nga faqja e një tjetri.",
        "summary": "Stina ndryshon gjuhën e pyetjes, dhe një asistent përgjigjet "
                   "sidoqoftë, me atë që ka lexuar për liqenin.",
        "standfirst": "Nuk të thotë kurrë se nuk e di. Përmend tre vende, dhe një prej "
                      "tyre mund të jesh ti.",
        "description": "Kërkimi me AI në Como: pse një pyetje në gjermanisht a "
                       "anglisht zgjidhet me një portal e jo me faqen tënde, dhe "
                       "çfarë e kthen një biznes të liqenit në përgjigje.",
        "og_desc": "Pyet për liqenin në gjermanisht dhe diçka përgjigjet. Zakonisht jo "
                   "faqja jote.",

        "body": [
            ("Pyetja ndryshon gjuhë dhe përgjigja nuk pret",
             ["<p>Jashtë stine këtu pyetet në italisht për gjëra praktike. Në korrik "
              "dikush nga Mynihu a nga Mançesteri pyet një gjë të ngjashme në "
              "gjermanisht a anglisht, javë para se të niset. Të dy marrin një "
              "përgjigje.</p>",
              "<p>Ajo që ndryshon është nga çfarë u ndërtua përgjigja. Kur faqet e tua "
              "nuk thonë asgjë në atë gjuhë, një asistent e mbledh nga çdo gjë tjetër "
              "që flet për liqenin, dhe zakonisht kjo është një platformë "
              "rezervimesh.</p>"]),
            ("Dhjetë rezultate u bënë tre emra",
             ["<p>Një faqe rezultatesh i jepte vizitorit dhjetë opsione dhe e linte të "
              "rrëshqiste. Një asistent jep dy ose tre dhe ndalon. Rreth një liqeni me "
              "qindra vende për të ngrënë dhe për të fjetur, ai filtër është shumë më i "
              "rreptë se çdo renditje.</p>",
              "<p>Dhe nuk lëshon asnjë raport. Askush nuk të njofton që u le jashtë "
              "një përgjigjeje, dhe prandaj shumica e pronarëve këtu nuk e dinë fare që "
              "po ndodh.</p>"]),
            ("Të jesh i listuar në një platformë nuk është të përmendesh",
             ["<p>Kur përgjigja jep qytetin tënd dhe pastaj tregon një portal, "
              "vizitori rezervon nga portali dhe ti paguan komisionin që po "
              "përpiqeshe të shmangje. Shfaqesh brenda faqes së një tjetri e jo si një "
              "biznes me një faqe të vetën.</p>",
              "<p>Zgjidhja është ajo e mërzitshmja. Faqe në gjuhët që stina jote flet "
              "vërtet, që thonë çfarë ofron, me një adresë dhe një numër që i përgjigjet "
              "dikush.</p>"]),
            ("Stina e vë punën në muajin e gabuar",
             ["<p>Kush planifikon një javë në liqen për korrik, po pyet në mars. Ajo që "
              "një makinë arrin të lexojë për ty në mars është ajo që përsërit. Kur ti "
              "je në pikun e punës, përgjigjet janë ngulitur.</p>",
              "<p>Pra shkrimi i takon muajve të zbrazët, që janë saktësisht muajt kur "
              "pagesa për shkrim ndihet më e vështirë për t'u arsyetuar.</p>"]),
            ("Çfarë nuk do të premtonim këtu",
             ["<p>Nuk mund të të vendosim në një përgjigje me kërkesë. Nuk mundet "
              "askush, dhe kush thotë të kundërtën po të shet shkurtesën. Ajo që mundemi "
              "është të lexojmë çfarë thotë sot një asistent për liqenin dhe të tregojmë "
              "nga cilat faqe vijnë fjalitë e tij.</p>"]),
        ],

        "faq": [
            ("A përgjigjet një asistent në gjuhën e pyetjes?",
             "Përgjigjet në gjuhën që përdore, pavarësisht nëse në faqen tënde ka gjë "
             "të shkruar ashtu. Ky është i gjithë shkrimi në një rresht."),
            ("Duhen faqe në gjermanisht përveç atyre në anglisht?",
             "Vetëm nëse vizitorët gjermanë janë pjesë e vërtetë e stinës tënde. Një "
             "gjuhë më shumë është një gjuhë më shumë për të mbajtur, dhe një faqe "
             "e lënë pas dore bën më keq se një që mungon."),
            ("A mund ta kontrollojmë vetë?",
             "Po, brenda pesë minutash. Pyet një asistent në gjermanisht ku të hash a "
             "të flesh në liqen dhe lexo emrat që kthen. Përsërite disa herë, sepse "
             "lëvizin."),
            ("A ka rëndësi profili në Google për këtë?",
             "Po. Të dhënat që mbart janë ndër të paktat fakte për ty që përputhen "
             "kudo, dhe përputhja është pjesa më e madhe e asaj që kontrollojnë këto "
             "sisteme."),
            ("A e zëvendëson punën e zakonshme të kërkimit?",
             "Jo, dhe faqja për Como dhe kërkimin e zakonshëm mbetet pika e nisjes. Kjo "
             "është e njëjta faqe e lexuar nga një lexues tjetër."),
        ],

        "payoff": "Thuajna cilën gjuhë flet vërtet korriku yt. Lexojmë çfarë thotë "
                  "tashmë një asistent për liqenin dhe nga e mori.",
        "related": [("/geo/", "Kërkimi me AI"),
                    ("/blog/seo-como/", "SEO në Como")],
    },
    {
        "slug": "ai-search-pavia",
        "src": "c3ffcc26",
        "date": "2026-09-03",
        "updated": "2026-09-03",
        "topic": "Kërkimi me AI",
        "work": None,
        "service": ("/geo/", "Kërkimi me AI"),

        "title": "Kërkimi me AI në Pavia",
        "h1": "Një asistent nuk e di që ndodhesh në Pavia.",
        "summary": "Përparësia e vetme që një biznes i këtushëm kishte në kërkimin e "
                   "zakonshëm, të ishte më i afërti, është gjëja e parë që një asistent "
                   "e lëshon.",
        "standfirst": "Google të shfaq Pavian sepse e di ku është telefoni. Një asistent "
                      "përgjigjet me atë që ka lexuar.",
        "description": "Kërkimi me AI në Pavia: pse një asistent lëshon përparësinë e "
                       "afërsisë që kërkimi lokal ta fal, si përgjigja rrëshqet në "
                       "veri, dhe çfarë e kthen qytetin brenda.",
        "og_desc": "Google e di ku është telefoni. Një asistent di vetëm atë që ka "
                   "lexuar.",

        "body": [
            ("Afërsia ishte përparësia dhe këtu nuk vlen",
             ["<p>Kush kërkon nga telefoni duke qëndruar këtu, i shfaqet ky qytet, "
              "sepse kërkimi e dinte ku ishte telefoni. Kjo ishte strukturore, dhe "
              "ishte jotja e jo e atij që donte ta shiste.</p>",
              "<p>Një asistent nuk ka kuti me hartë dhe nuk ka rreze. Përgjigjet me atë "
              "që ka lexuar, dhe ajo që është shkruar për Milanon është më e trashë se "
              "ajo që është shkruar për Pavian, me një diferencë të madhe.</p>"]),
            ("Kështu përgjigja rrëshqet tridhjetë e pesë kilometra në veri",
             ["<p>Pyet për një zanat në Pavia dhe mund të nxjerrë emra të Milanos, ose "
              "një përzierje të dyjave, sepse një makinë kap ato biznese që arrin "
              "t'i përshkruajë. Rrjedhja gjen një rrugë të dytë.</p>",
              "<p>Edhe për këtë nuk të dërgon raport askush. E kupton se një klient "
              "përmend që shkoi në veri, po qe se përmend gjë.</p>"]),
            ("E vetmja gjë që e kthen Pavian brenda është fjala Pavia",
             ["<p>Shkruar në fjali, në faqe, pranë gjësë që shet vërtet. Jo në një "
              "titull faqeje të vetëm dhe jo brenda një fotografie. Një lexues që nuk e "
              "shikon kurrë faqosjen tënde, lexon njëlloj tekstin tënd.</p>",
              "<p>Në praktikë kjo është një faqe për çdo gjë që shet, dhe secila "
              "përmend qytetin dhe gjënë në të njëjtin paragraf. Pa shkëlqim, dhe "
              "lirë.</p>"]),
            ("Kush mbërrin në tetor pyet një makinë sepse nuk ka kënd të pyesë",
             ["<p>Një pjesë e klientëve të këtushëm mbërrin në tetor pa njohur "
              "asnjeri. Nuk ka fqinj për t'i pyetur as dyqan që e besojnë tashmë, "
              "kështu që pyetja shkruhet, dhe gjithnjë e më shumë shkruhet te një "
              "asistent.</p>",
              "<p>Për atë publik ekziston vetëm nëse diçka e lexueshme thotë se "
              "ekziston.</p>"]),
            ("Çfarë nuk do të pretendojmë",
             ["<p>Brenda një përgjigjeje nuk ka pozicion për të blerë as radhë për t'u "
              "vënë. Ajo që do të bëjmë është t'i kërkojmë një asistenti zanatin tënd në "
              "këtë qytet ndërsa ti shikon, dhe të të tregojmë nga cilat faqe u ndërtua "
              "përgjigja e tij.</p>"]),
        ],

        "faq": [
            ("A e di një asistent ku ndodhem?",
             "Jo në mënyrë të besueshme, dhe shpesh nuk e di fare. Përgjigjet me atë që "
             "ka lexuar, kështu që një qytet duhet të jetë shkruar para se të mund të "
             "ndodhet në përgjigje."),
            ("Pse do të përmendte biznese të Milanos?",
             "Sepse për ata është shkruar më shumë. Vëllimi i tekstit të lexueshëm po "
             "bën punën që bënte më parë distanca."),
            ("A ia vlen për një treg të kësaj madhësie?",
             "Kushton pak pikërisht sepse pothuajse asnjeri këtu nuk e bën. Të jesh një "
             "nga tre të përmendurit në një qytet të vogël kushton më lirë se të jesh "
             "një nga dhjetë në një të madh."),
            ("A më duhet faqe e re për këtë?",
             "Zakonisht jo. Pjesa më e madhe është tekst në faqen që ke tashmë, plus "
             "të dhëna që përputhen kudo ku i gjen një makinë."),
            ("Si e kontrolloj para se t'i paguaj kujt?",
             "Hap një asistent, pyet për zanatin tënd në këtë qytet si do të pyeste një "
             "klient, dhe lexo emrat. Nëse i yti mungon, mësove diçka pa shpenzuar "
             "asgjë."),
        ],

        "payoff": "Dërgona faqen dhe dhjetë fjalët që do të shkruante një klient. Të "
                  "themi nëse një makinë arrin t'i përgjigjet me emrin tënd brenda.",
        "related": [("/geo/", "Kërkimi me AI"),
                    ("/blog/seo-pavia/", "SEO në Pavia")],
    },
    {
        "slug": "does-my-agency-do-ai-search",
        "src": "7e996b79",
        "date": "2026-08-30",
        "updated": "2026-08-30",
        "topic": "Kërkimi me AI",
        "work": None,
        "service": ("/geo/", "Kërkimi me AI"),

        "title": "A merret agjencia jote me kërkimin me AI?",
        "h1": "Pyet çfarë thotë sot një asistent për biznesin tënd.",
        "summary": "Një pyetje e vetme, dhe përgjigja tregon nëse studioja që paguan e ka vënë "
                   "re ku ka lëvizur një pjesë e kërkimeve.",
        "standfirst": "Nuk të duhet ta kuptosh mekanikën për ta bërë këtë pyetje. Të duhet të "
                      "dëgjosh nëse kanë fare një përgjigje.",
        "description": "Si ta kuptosh nëse agjencia që paguan tashmë po bën diçka për motorët e "
                       "përgjigjeve, si tingëllon një përgjigje e vërtetë, dhe çfarë të bësh nëse "
                       "nuk ka asnjë.",
        "og_desc": "Një pyetje e vetme tregon nëse studioja që paguan e ka vënë re.",

        "body": [
            ("Përgjigja e shkurtër", [
                "<p>Kërkoji agjencisë sate të të tregojë çfarë përgjigjen sot ChatGPT, "
                "Gemini ose Perplexity kur dikush kërkon zanatin tënd në qytetin tënd. Jo "
                "një raport. Përgjigjen e vërtetë, në ekran.</p>",
                "<p>Nëse ta tregojnë, pyet çfarë kanë ndryshuar për ta ndikuar. Nëse nuk ia "
                "dalin, nuk po punojnë për të, dhe ti i paguan çdo muaj ndërsa nuk "
                "ndodh.</p>",
                "<p>Për këtë nuk ka raport renditjeje, nuk ka hapësirë reklame dhe nuk ka "
                "njeri që të garantojë një vend. Kush të ofron një nga ato tri gjëra po "
                "përshkruan diçka që nuk ekziston.</p>",
            ]),
            ("Pse pyetja është e drejtë dhe jo armiqësore", [
                "<p>Një pjesë e kërkimeve që nisnin nga Google tani nis nga një asistent, "
                "dhe përgjigja përmend një grusht biznesesh në vend të dhjetëve. Të jesh "
                "brenda ose jashtë është hendek më i gjerë se sa ka qenë kurrë ai mes "
                "vendit të tretë dhe të katërt.</p>",
                "<p>Një agjenci që nuk ka parë nuk është domosdoshmërisht e keqe. Është "
                "prapa në një pjesë të zanatit, dhe ti ke të drejtë të pyesësh kur "
                "ndryshon.</p>",
            ]),
            ("Si tingëllon një përgjigje e vërtetë", [
                "<p>Do të flasin për t'u përshkruar njësoj kudo ku një makinë mund të "
                "lexojë për ty, për t'iu përgjigjur pyetjeve që klientët bëjnë vërtet me "
                "fjalët e tyre, dhe për burimet mbi të cilat mbështetet një asistent në "
                "gjuhën tënde.</p>",
                "<p>Një përgjigje e hollë përkundrazi premton një pozitë, ose ngjit një "
                "tarifë mujore te një numër që askush nuk ta tregon dot.</p>",
            ]),
            ("Pjesa që askush nuk ta shet dot", [
                "<p>Këtu nuk blihet asgjë. Brenda përgjigjes së një asistenti nuk ka "
                "formular regjistrimi as hapësirë me pagesë, prandaj pozita fitohet ose "
                "mungon. Pret nga të dyja anët: një studio e vogël që është vërtet "
                "përgjigjja e duhur për një pyetje të ngushtë mund të përmendet krah "
                "kompanive shumë herë më të mëdha.</p>",
            ]),
            ("Ku qëndron kjo studio", [
                "<p>Punojmë nga Durrësi, në Shqipëri, dhe botojmë në "
                "shqip, italisht dhe anglisht. Shifrat e Search Console në këtë faqe vijnë "
                "nga klientë shqiptarë, sepse ata janë ata që kemi. Një rast italian nuk e "
                "kemi ende dhe nuk kemi interes ta lëmë të kuptohet.</p>",
            ]),
        ],
        "faq": [
            ("A mund të ma garantojë dikush daljen në ChatGPT?",
             "Jo, dhe kush ofrohet ta bëjë është sinjali më i qartë se po të shesin "
             "diçka tjetër. Nuk ka vend për t'u blerë as radhë për t'u futur."),
            ("A duhet ta heq agjencinë time për këtë?",
             "Jo vetëm për këtë. Bëje pyetjen, dëgjo përgjigjen dhe peshoje bashkë me "
             "gjithçka tjetër që bëjnë. Një boshllëk është bisedë, jo arsye për të nisur "
             "nga e para."),
            ("A e zëvendëson kjo punën e zakonshme për kërkimin?",
             "Jo. Rri mbi të dhe ndan gati të njëjtat themele. Një faqe që një asistent "
             "e lexon qartë zakonisht është faqe që edhe një motor e lexon qartë."),
            ("Si mund ta kontrolloj vetë?",
             "Hap një asistent, kërkoji zanatin tënd në qytetin tënd si do të bënte një "
             "klient, dhe lexo çfarë kthehet. Bëje ca herë, sepse përgjigjet ndryshojnë."),
            ("Po nëse përgjigja përmend një konkurrent?",
             "Atëherë ke mësuar diçka të saktë dhe falas. Shih çfarë boton ai konkurrent "
             "që ti nuk e boton, sepse asistenti e ka lexuar diku."),
        ],
        "payoff": "Kërkoji një asistenti zanatin tënd në qytetin tënd dhe na dërgo çfarë "
                  "përgjigjet. Të themi nga vjen ajo përgjigje.",
        "related": [("/geo/", "Kërkimi me AI"),
                    ("/glossary/ai-search/", "Ç'është kërkimi me AI?")],
    },
    {
        "slug": "ai-search-in-italian",
        "src": "da242d3e",
        "date": "2026-08-30",
        "updated": "2026-08-30",
        "topic": "Kërkimi me AI",
        "work": None,
        "service": ("/geo/", "Kërkimi me AI"),

        "title": "Kërkimi me AI përgjigjet në gjuhën e pyetjes",
        "h1": "Pyet në italisht dhe merr një përgjigje me formë italiane.",
        "summary": "Asistentët përgjigjen me material të shkruar në gjuhën e pyetjes, dhe gati "
                   "të gjitha faqet e vogla botojnë në një.",
        "standfirst": "E njëjta pyetje në dy gjuhë kthen dy grupe biznesesh të ndryshme. Vetëm "
                      "njëri prej tyre mund të të përfshijë.",
        "description": "Pse një asistent që përgjigjet në italisht mbështetet në burime italiane, "
                       "çfarë do të thotë kjo për një biznes që boton në një gjuhë, dhe nga ku ia "
                       "vlen të nisësh.",
        "og_desc": "Boton në një gjuhë të vetme dhe mungon nga çdo përgjigje tjetër.",

        "body": [
            ("Përgjigja e shkurtër", [
                "<p>Një asistent të cilit i kërkon diçka në italisht përgjigjet në pjesën "
                "më të madhe me material të shkruar në italisht. Bëje të njëjtën pyetje në "
                "anglisht dhe kthehet një grup tjetër biznesesh.</p>",
                "<p>Nëse gjithçka që boton është në një gjuhë, ekziston brenda njërës prej "
                "atyre përgjigjeve dhe mungon nga të gjitha të tjerat, sado e mirë të jetë "
                "faqja jote.</p>",
                "<p>Nuk është hile për t'u shfrytëzuar. Është arsye për të shkruar si duhet "
                "në gjuhët që klientët e tu përdorin vërtet, që për shumicën e bizneseve "
                "janë më pak nga sa druajnë dhe më shumë se një.</p>",
            ]),
            ("Të përkthesh dhe të shkruash nuk janë e njëjta punë", [
                "<p>Një faqe e kaluar në një përkthyes e mbart me vete formën e fjalive të "
                "gjuhës nga vjen. Një lexues e vë re që në rreshtin e dytë, dhe një makinë "
                "që përmbledh biznesin tënd trashëgon gjithë ngathtësinë që ka brenda.</p>",
                "<p>E shkruar si duhet në secilën gjuhë, nga dikush që lexoi çfarë ofron, e "
                "njëjta faqe konkurron në të gjitha.</p>",
            ]),
            ("Cilat gjuhë ia vlen vërtet të botohen", [
                "<p>Ajo që flasin klientët e tu, ajo në të cilën kërkojnë kur janë gjetkë, "
                "dhe kaq. Çdo gjuhë e botuar është një gjuhë që dikush duhet ta mbajë të "
                "vërtetë, dhe një faqe që përshkruan çmimet e vitit të kaluar bën më shumë "
                "dëm në gjuhën e dytë se sa bënte në të parën.</p>",
            ]),
            ("Çfarë i duhet një asistenti nga një faqe e vogël", [
                "<p>Përgjigje të thjeshta për pyetjet që bëjnë klientët, me fjalët e tyre, "
                "në faqe që thonë kush je dhe ku. Të dhëna të njëjta kudo ku një makinë "
                "mund t'i lexojë. Asgjë ekzotike, dhe gati e gjitha është punë që një motor "
                "kërkimi e shpërblen gjithsesi.</p>",
            ]),
            ("Ku qëndron kjo studio", [
                "<p>Kjo faqe del në tri gjuhë dhe asnjëra nuk është kopja automatike e një "
                "tjetre, prandaj mund ta këshillojmë pa hile. Klientët numrat e të cilëve "
                "botojmë janë shqiptarë. Puna italiane këtu është më e re dhe e themi në "
                "vend që ta zbukurojmë.</p>",
            ]),
        ],
        "faq": [
            ("A vlen edhe për Google?",
             "Në përgjithësi po, dhe vlen prej vitesh. Ajo që ndryshoi është se një "
             "asistent kthen një grusht emrash në vend të një faqeje me lidhje, prandaj "
             "të mbetesh jashtë kushton më shumë se sa kushtonte faqja e dytë."),
            ("Më mirë një gjuhë e bërë mirë apo tri të bëra keq?",
             "Gati gjithmonë një e bërë mirë. Tri gjuhë të mbajtura përgjysmë janë tri "
             "mënyra për të dukur i braktisur. E dyta shtohet kur arrin ta mbash të "
             "vërtetë."),
            ("Cilën gjuhë duhet të botojë kush rri afër kufirit?",
             "Atë në të cilën kërkojnë klientët që të paguajnë, dhe këtë duhet ta "
             "kontrollosh në vend që ta marrësh të mirëqenë. Nganjëherë nuk është gjuha "
             "që flitet në dyqan."),
            ("A më duhet një faqe më vete për çdo gjuhë?",
             "Jo, dhe nuk duhet. Një faqe e vetme me versione gjuhësore të bëra mirë dhe "
             "etiketat e duhura që i lidhin është më e thjeshtë për t'u mbajtur e "
             "vërtetë dhe lexohet si një biznes i vetëm."),
            ("Si e provoj këtë?",
             "Bëji një asistenti të njëjtën pyetje dy herë, një për çdo gjuhë, dhe "
             "krahaso kush përmendet. Dallimi zakonisht duket menjëherë."),
        ],
        "payoff": "Pyet një asistent për zanatin tënd në dy gjuhë dhe krahaso emrat që "
                  "kthehen. Na i dërgo të dyja.",
        "related": [("/geo/", "Kërkimi me AI"), ("/glossary/geo/", "Ç'është GEO?")],
    },
    {
        "slug": "hiring-a-studio-abroad",
        "src": "534be2cf",
        "date": "2026-08-30",
        "updated": "2026-11-19",
        "topic": "Kërkim lokal",
        "work": None,
        "service": ("/seo/", "SEO dhe kërkim lokal"),

        "title": "Të punësosh një studio në një vend tjetër",
        "h1": "Çfarë lëshon, dhe çfarë të kthehet në këmbim.",
        "summary": "Aritmetika e ndershme e punësimit të dikujt që nuk është pas cepit, "
                   "përfshirë pjesët që luajnë kundër nesh.",
        "standfirst": "Ka gjëra të vërteta që një studio larg nuk i bën dot. Ja ku janë, para se "
                      "t'i zbulosh vetë.",
        "description": "Çfarë humbet vërtet duke punësuar një studio në një vend tjetër, çfarë "
                       "fiton vërtet, dhe pyetjet për t'i bërë kujtdo që punon nga larg.",
        "og_desc": "Shkëmbimet e vërteta të punësimit të një studioje që nuk është pas cepit.",

        "body": [
            ("Çfarë nuk kemi", [
                "<p>Nuk kemi zyrë në Itali dhe nuk kemi ende një rast italian. Nuk hyjmë "
                "dot në dyqanin tënd, nuk fotografojmë dot mallin të martën, as nuk ulemi "
                "dot në tavolinë me kontabilistin tënd. Nëse ndonjëra prej tyre të vlen më "
                "shumë se vetë puna, merr dikë vendas dhe ta themi që në telefonatën e "
                "parë.</p>",
            ]),
            ("Çfarë ka pushuar së kushtuari largësia", [
                "<p>Çdo pjesë e ndërtimit dhe mirëmbajtjes së një faqeje bëhet nga larg "
                "tani, edhe nga agjencitë vendase. Një studio në qytetin tënd të dërgon të "
                "njëjtat skedarë me të njëjtat mjete. Afërsia mbetet rehati e vërtetë dhe "
                "ka pushuar së qeni përparësi teknike prej disa vitesh.</p>",
            ]),
            ("Çfarë t'i pyesësh kujtdo që punon nga larg", [
                "<p>Kush e shkruan italishten, dhe a është gjuha e tij. Sa i duhet një "
                "përgjigjeje të mbërrijë dhe nga kush. Çfarë i ndodh punës nëse marrëdhënia "
                "mbaron. Nëse mund të shohësh diçka që punon para se të angazhohesh për "
                "diçka më të madhe.</p>",
                "<p>Përgjigjet tona janë se italishtja shkruhet dhe nuk përkthehet, se "
                "përgjigjemi brenda 24 orëve, se domeni dhe kodi rrinë në emrin tënd që "
                "ditën e parë, dhe se auditimi ekziston pikërisht që ti ta gjykosh punën "
                "para se të paguash ndonjë.</p>",
            ]),
            ("Provat që kemi nuk janë italiane", [
                "<p>Shifrat e Search Console të botuara në këtë faqe janë të një dyqani "
                "orësh në Durrës: 900 klikime dhe 82k herë e shfaqur nga 2 qershori deri më 30 gusht 2026, me "
                "pozicion mesatar 8,8 dhe përqindje klikimesh 1,1%. Marrë në gusht 2026. "
                "Pozicionet lëvizin, prandaj ajo që sheh ti sot nuk do të përputhet me "
                "këtë.</p>",
                "<p>I botojmë numrat e dobët krah atyre të mirë me qëllim. Pozicioni 8,8 "
                "është fundi i faqes së parë dhe preferojmë ta shohësh sesa ta zbulosh.</p>",
            ]),
            ("Kur zgjedhja e duhur është thjesht ajo pranë", [
                "<p>Nëse biznesi yt rron me njerëz që hyjnë dhe me shtrëngime duarsh, nëse "
                "të duhet dikush fizikisht i pranishëm të fotografojë punën ndërsa ndodh, "
                "ose nëse preferon të paguash më shumë për një fytyrë në dhomë, është "
                "zgjedhje e ligjshme dhe nuk do të provojmë të ta ndryshojmë.</p>",
            ]),
        ],
        "faq": [
            ("Kush e bën materialisht punën?",
             "I njëjti me të cilin flet. Askush nuk të kalon te dikush tjetër, "
             "gjë që është kufi po aq sa premtim: vë një tavan te sa klientë "
             "ndjekim dot njëherësh."),
            ("Italishtja shkruhet apo përkthehet?",
             "Shkruhet. Një faqe e përkthyer tradhtohet vetë që në rreshtin e dytë dhe "
             "klientët e tu e vënë re para Google."),
            ("Po për faturën dhe taksat?",
             "Faturojmë nga Shqipëria dhe kontabilisti yt e trajton si shërbim të blerë "
             "jashtë Italisë. Është punë e zakonshme, dhe vlen një fjalë me të para se "
             "të angazhohesh sesa pas."),
            ("A mund të flasim në telefon?",
             "Po, dhe në WhatsApp, që është si shkojnë gati të gjitha bisedat këtu. "
             "Asgjë nga kjo nuk kërkon një takim për të nisur."),
            ("Po nëse nuk funksionon?",
             "Të mbeten domeni, kodi dhe çdo llogari, sepse ishin në emrin tënd që nga "
             "fillimi. Nuk ka gjë për t'u kthyer ose për t'u kërkuar."),
        ],
        "payoff": "Na thuaj çfarë të shqetëson te punësimi nga larg. Nëse përgjigja e "
                  "ndershme është se nuk të bëjmë punë, atë merr.",
        "related": [("/work/iglisi-watch/", "Iglisi Watch"), ("/studio/", "Studio")],
    },
    # 5 shkrime, 2026-09-06. Regjistri ti: faqja jote, biznesi yt, kurrë
    # "faqja juaj". Termat nga glossary.TERMS: auditim, kërkimi me AI,
    # profili në Google, klikime. Durrës me ë, Shqipëri me ë.

    {
        "slug": "who-owns-your-website",
     "src": "9579addc",
        "date": "2026-09-06",
        "updated": "2026-09-06",
        "topic": "Faqe interneti",
        "work": "iglisi-watch",
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Kush e zotëron faqen tënde?",
        "h1": "Po të ndaloje pagesat nesër, çfarë do të të mbetej?",
        "summary": "Domeni, hostingu dhe kodi janë 3 gjëra të ndara, dhe një "
                   "biznes duhet t'i ketë të 3.",
        "standfirst": "Askush nuk e pyet në fillim. Të gjithë e pyesin në "
                      "fund, dhe atëherë përgjigja është e vendosur.",
        "description": "Kush i zotëron domenin, hostingun dhe kodin kur "
                       "ndalon punën me një agjenci, si ta kontrollosh për 5 "
                       "minuta, dhe çfarë të pyesësh para se të firmosësh.",
        "og_desc": "Një faqe janë 3 gjëra për t'u zotëruar, dhe pothuajse "
                   "askush nuk i ka.",

        "body": [
            ("Përgjigja e shkurtër", [
                "<p>Gjithçka duhet të jetë e regjistruar në emër të biznesit: "
                "domeni, llogaria e hostingut, kodi, profili në Google, "
                "statistikat. Nëse diçka rri në llogarinë e dikujt tjetër, "
                "atë pjesë po e merr me qira dhe qiraja nuk ka tavan.</p>",
                "<p>Nuk është çështje besimi. Është çfarë ndodh kur dikush "
                "ndërron punë, mbyll, ose pushon së përgjigjuri.</p>",
            ]),
            ("Tri gjëra, dhe ndahen nga njëra-tjetra", [
                "<p><strong>Domeni</strong> është adresa. Kush figuron te "
                "regjistruesi mund ta zhvendosë, ta shesë ose ta lërë të "
                "skadojë, dhe askush tjetër nuk bën dot gjë.</p>",
                "<p><strong>Hostingu</strong> është aty ku rrinë skedarët. "
                "Një llogari në emër të një studioje do të thotë që faqja "
                "zhduket ditën që zhduket ajo llogari.</p>",
                "<p><strong>Kodi</strong> është vetë faqja. Nëse nuk e "
                "shkarkon dot, nuk e çon dot askund, dhe të mbetet vetëm një "
                "ofertë për ta rindërtuar.</p>",
            ]),
            ("Kontrollohet për 5 minuta", [
                "<p>Hap një kërkim WHOIS dhe shkruaj domenin tënd. Tregon "
                "kush e ka regjistruar dhe kur skadon. Shërbimet e privatësisë "
                "e fshehin emrin, prandaj nëse kthehet privat, pyet kush e "
                "mban llogarinë.</p>",
                "<p>Pastaj gjej email-in e rinovimit. Kujt i vjen, ai e "
                "kontrollon adresën, çfarëdo që të thotë kushdo.</p>",
                "<p>Pastaj kërko një hyrje te hostingu dhe një kopje të "
                "skedarëve. Një studio që nuk zotëron asgjë t'i jep të dyja "
                "po atë pasdite.</p>",
            ]),
            ("Si duket kur shkon keq", [
                "<p>Një dyqan do të ndërrojë dizajnerin dhe zbulon se domeni "
                "është në emër të të vjetrit. Ndonjëherë zhvendoset për një "
                "javë. Ndonjëherë bëhet një çmim.</p>",
                "<p>Ose tarifa e platformës pushon së vleni dhe nuk ka asnjë "
                "eksport, sepse faqja nuk ka qenë kurrë një grup skedarësh, "
                "vetëm një abonim me një dyqan të vizatuar sipër.</p>",
            ]),
            ("Pyete para se të firmosësh, jo pas", [
                "<p>Në emër të kujt është domeni. Në emër të kujt hostingu. A "
                "e marr kodin. Çfarë u ndodh të 3-ave nëse ndalojmë. Katër "
                "pyetje, dhe përgjigjet duhet të vijnë menjëherë.</p>",
                "<p>Një ngurrim te njëra është përgjigja për të gjitha.</p>",
            ]),
            ("Si janë vendosur tanat", [
                "<p>Çdo domen, llogari dhe depo kodi ku punojmë është e "
                "regjistruar në emër të klientit që ditën e parë, jo në tonin. "
                "Iglisi Watch në Durrës zotëron watch.al, hostingun dhe kodin, "
                "dhe këtë javë mund t'ia dorëzonte të gjitha dikujt tjetër pa "
                "na pyetur.</p>",
                "<p>Duam më mirë të na mbajnë sesa të jemi të vështirë për "
                "t'u lënë.</p>",
            ]),
        ],
        "payoff": "Na dërgo adresën tënde dhe të themi se kujt i del në emër "
                  "sipas internetit.",
        "faq": [
            ("Dizajneri im thotë se është më lehtë po ta mbajë ai domenin.",
             "Është më lehtë për të. Ta regjistrosh në emrin tënd do rreth 10 "
             "minuta dhe një kartë, dhe që nga ai çast njoftimi i rinovimit "
             "të vjen ty e jo dikujt që s'e ke më në kontakt."),
            ("Faqja ishte falas me paketën e hostingut. A është imja?",
             "Zakonisht jo kodi. Platformat me blloqe të lënë të nxjerrësh "
             "fotot dhe tekstet e pothuajse kurrë faqen që punon, prandaj "
             "zhvendosja do rindërtim. Kërko një buton eksporti para se të të "
             "duhet."),
            ("Po nëse domenin e kam humbur tashmë?",
             "Varet kush e mban dhe sa afër është skadimi. Nis me një kërkim "
             "WHOIS, pastaj një kërkesë të shkruar e të sjellshme që emërton "
             "domenin dhe datën kur do ta zhvendosësh. Regjistruesit kanë një "
             "procedurë transferimi dhe nuk kërkohet vullnet i mirë."),
            ("Ta zotërosh do të thotë ta mirëmbash vetë?",
             "Jo. Të zotërosh llogaritë dhe të paguash dikë që të kujdeset "
             "për to janë dy vendime të ndara, dhe t'i mbash të ndara është "
             "gjithë kuptimi."),
        ],
        "related": [("/web-design/", "Faqe interneti"),
                    ("/studio/", "Studio"),
                    ("/audit/", "Një auditim falas")],
    },

    {
        "slug": "your-phone-number-says-three-things",
     "src": "5fb20f82",
        "date": "2026-09-06",
        "updated": "2026-09-06",
        "topic": "Kërkim vendor",
        "work": "iglisi-watch",
        "service": ("/seo/", "SEO dhe kërkim vendor"),

        "title": "Numri yt thotë 3 gjëra të ndryshme",
        "h1": "Harta ka një numër, faqja ka një tjetër, dhe një listë online "
              "ka të tretin.",
        "summary": "Google i lexon të 3, s'e dallon dot cili është i vërteti, "
                   "dhe në heshtje i beson atij që thotë vetëm një.",
        "standfirst": "Një nga gjërat më të lira në një auditim, dhe një nga "
                      "më të shpeshtat.",
        "description": "Pse i njëjti biznes shfaq numër, adresë ose orare të "
                       "ndryshme në 3 vende, sa kushton kjo në kërkimin "
                       "vendor, dhe si të rregullohet me radhë.",
        "og_desc": "Google lexon çdo kopje të të dhënave të tua që gjen.",

        "body": [
            ("Përgjigja e shkurtër", [
                "<p>Emri, adresa dhe telefoni janë shkruar në më shumë vende "
                "sesa i mban mend: profili në Google, fundi i faqes, "
                "Facebook, një listë e vjetër online, faqja e një furnitori. "
                "Kur nuk përputhen, një motor kërkimi duhet ta hamendësojë "
                "cili është i saktë.</p>",
                "<p>E hamendëson me kujdes, dhe kështu një dyqan me një "
                "përgjigje të vetme koherente kalon përpara një dyqani me 3 "
                "versione.</p>",
            ]),
            ("Nga vijnë kopjet", [
                "<p>Një numër ndryshon, dhe faqja përditësohet sepse faqen e "
                "sheh dikush. Lista që dikush e plotësoi 4 vjet më parë jo, "
                "sepse askush nuk mban mend që ekziston.</p>",
                "<p>Pastaj janë versionet që nuk i shkroi askush: një profil "
                "i dytë në Google nga pronari i mëparshëm, një adresë e "
                "shkurtuar në një vend dhe e plotë në një tjetër, një celular "
                "në hartë dhe një fiks në fund të faqes.</p>",
            ]),
            ("Pse hartës i intereson më shumë se faqes", [
                "<p>Rezultati në hartë vendoset pjesërisht nga sa i sigurt "
                "është Google që një biznes është real dhe i përditësuar. "
                "Përputhja mes vendeve që ai nuk i kontrollon është prova më "
                "e lirë që ka.</p>",
                "<p>Prandaj 2 dyqane me të njëjtat vlerësime dhe të njëjtën "
                "largësi nuk dalin gjithmonë njësoj.</p>",
            ]),
            ("Rregulloje me këtë radhë", [
                "<p>Në fillim vendos versionin e vërtetë, me shkrim: një "
                "emër, një adresë e shkruar në një mënyrë të vetme, një "
                "numër. Pastaj korrigjo profilin në Google, sepse ai ushqen "
                "hartën.</p>",
                "<p>Pastaj fundin e faqes dhe faqen e kontaktit. Pastaj "
                "Facebook dhe Instagram. Pastaj listat online, nga më e "
                "vjetra, që është ora e mërzitshme të cilën pothuajse asnjë "
                "biznes nuk e jep.</p>",
                "<p>Pastaj kërko dublikatat e profilit tënd dhe mbylli. Një "
                "profil i dytë i ndan vlerësimet e tua mes 2 dyqaneve.</p>",
            ]),
            ("Çfarë ndryshoi për një dyqan", [
                "<p>Iglisi Watch në Durrës ishte koherent kudo para se faqja "
                "të ishte gati, dhe prandaj profili punoi para faqeve. Nga 2 "
                "qershori deri më 30 gusht 2026 faqja mori 900 klikime nga "
                "Google, dhe javët e para i solli profili vetëm.</p>",
                "<p>Ato shifra u lexuan në gusht 2026. Kërkimi lëviz, prandaj "
                "kontrollo të tuat në vend që të marrësh hua tonat.</p>",
            ]),
        ],
        "payoff": "Na dërgo adresën dhe të listojmë çdo version të të dhënave "
                  "të tua që gjejmë, me ato të çuditshmet të shënuara.",
        "faq": [
            ("A ka rëndësi nëse numri ndryshon vetëm pak?",
             "Një prefiks që mungon ose një hapësirë zakonisht falet. Një "
             "numër tjetër jo, dhe as një rrugë tjetër. Zgjidh një shkrim dhe "
             "përdore kudo, bashkë me shenjat e pikësimit."),
            ("Nuk hyj dot në një listë të vjetër për ta ndryshuar.",
             "Shumica e listave kanë një lidhje për ta marrë profilin te vetë "
             "faqja, dhe të tjerat një adresë ku të shkruash. Aty ku s'punon "
             "as njëra as tjetra, lista është aq e vjetër sa është më lehtë "
             "të kërkosh heqjen sesa korrigjimin."),
            ("A duhet të përdor një numër gjurmimi për reklamat?",
             "Vetëm aty ku platforma lejon të shfaqet numri i vërtetë për të "
             "gjithë të tjerët. Një numër gjurmimi mbi faqet e tua publike "
             "është një version i katërt i së vërtetës."),
            ("Sa kohë duhet para se të ndryshojë diçka?",
             "Profili përditësohet për pak ditë. Listat marrin aq sa marrin, "
             "dhe rezultati në hartë lëviz kur mjaftueshëm prej tyre "
             "përputhen, prandaj radha më sipër nis me ato që i kontrollon "
             "ti."),
        ],
        "related": [("/seo/", "SEO dhe kërkim vendor"),
                    ("/glossary/map-listing/", "Profili në Google"),
                    ("/audit/", "Një auditim falas")],
    },

    {
        "slug": "why-chatgpt-names-your-competitor",
     "src": "247055b4",
        "date": "2026-09-06",
        "updated": "2026-09-06",
        "topic": "Kërkimi me AI",
        "work": None,
        "service": ("/geo/", "Kërkimi me AI"),

        "title": "Pse ChatGPT përmend konkurrentin tënd",
        "h1": "Lexo përgjigjen që të dha, pastaj gjej nga vjen çdo pjesë e "
              "saj.",
        "summary": "Një metodë në vend të një këshille: pyet, shkruaje, dhe "
                   "ndiqe çdo pohim deri te faqja nga u mor.",
        "standfirst": "Arsyeja duket pothuajse gjithmonë në vetë përgjigjen, "
                      "nëse e lexon si provë.",
        "description": "Si ta kuptosh pse një asistent rekomandon një biznes "
                       "tjetër e jo tëndin, duke ndjekur çdo fjali të "
                       "përgjigjes deri te një burim që e hap dot.",
        "og_desc": "Përgjigja është provë. Lexoje si provë.",

        "body": [
            ("Në fillim pyet si duhet", [
                "<p>Pyet siç do të pyeste një klient, jo siç do të pyeste një "
                "pronar. Jo emrin e biznesit tënd, me të cilin çdo asistent "
                "do të jetë i sjellshëm, por punën që i duhet dikujt dhe "
                "qytetin ku i duhet.</p>",
                "<p>Pyet 3 asistentë, ruaji përgjigjet me datën, dhe pyet "
                "sërish pas një muaji. Pa shënimet ke një përshtypje në vend "
                "të një matjeje.</p>",
            ]),
            ("Ndaje përgjigjen në pohime", [
                "<p>Merr paragrafin për biznesin që përmendi dhe ndaje në "
                "fjali të veçanta. Ku janë. Çfarë bëjnë. Prej sa kohësh e "
                "bëjnë. Çfarë thotë bota për ta. Sa kushton.</p>",
                "<p>Secila prej tyre erdhi nga diku, dhe zakonisht është një "
                "faqe që e hap dot.</p>",
            ]),
            ("Gjej burimin e secilës", [
                "<p>Kërko fjalinë e saktë në thonjëza. Një fjali e veçantë "
                "zakonisht të çon te faqja nga u mor, dhe shpesh ajo faqe "
                "nuk është faqja e konkurrentit: një listë online, një "
                "vlerësim, një lajm vendor, lista e shitësve e një "
                "furnitori.</p>",
                "<p>Asistentët që citojnë burime t'i emërtojnë po t'u kërkosh "
                "një listë. Ata që nuk e bëjnë, i përgjigjen prapëseprapë "
                "kërkimit në thonjëza.</p>",
            ]),
            ("Tani pyet çfarë mund të kishte thënë për ty", [
                "<p>Kalo faqen tënde duke kërkuar secilin pohim që bëri për "
                "ta. Ku e thua çfarë bën, në një fjali? Ku e thua qytetin? Ku "
                "del një çmim ose një interval çmimi?</p>",
                "<p>Shumicën e herëve boshllëku nuk është teknik. Fjalia "
                "thjesht nuk është në faqe, në asnjë formë, dhe s'ka çfarë të "
                "merret.</p>",
            ]),
            ("Pastaj shih jashtë faqeve të tua", [
                "<p>Numëro vendet ku dikush tjetër e përshkruan biznesin "
                "tënd. Vlerësime me fjalë brenda, një profil i plotësuar në "
                "një listë, çdo gjë të botuar nga dikush që nuk punon për "
                "ty.</p>",
                "<p>Një biznes me 4 përmendje të jashtme dhe një konkurrent "
                "me 40 nuk po gjykohen padrejtësisht. Po përshkruhen nga "
                "sasi të ndryshme provash.</p>",
            ]),
            ("Shkruaj çfarë gjete", [
                "<p>Në fund duhet të kesh një listë të shkurtër: 3 pohime që "
                "bëri për ta, burimin e secilit, dhe nëse faqja jote e thotë "
                "të njëjtën gjë diku. Ajo listë është puna, me radhë, dhe "
                "zakonisht është më e shkurtër se sa frikësohet bota.</p>",
            ]),
        ],
        "payoff": "Na thuaj zanatin tënd dhe qytetin dhe i bëjmë ne pyetjet, "
                  "pastaj të dërgojmë përgjigjet dhe nga erdhën.",
        "faq": [
            ("A ia vlen të ankohesh te asistenti?",
             "S'ka njeri te kush të ankohesh dhe asnjë radhë ku të futesh. "
             "Leva e vetme që ka dikush nga jashtë është ajo që botohet për "
             "biznesin, prandaj pjesa e dobishme është ajo më sipër."),
            ("Përmendi një biznes që ka mbyllur.",
             "Ndodh, dhe të thotë diçka të dobishme: ai model punon me "
             "material të vjetër në vend që të lexojë faqet e gjalla. Bëj të "
             "njëjtën pyetje te një që citon burime dhe krahaso."),
            ("Përmendi një listë të madhe online dhe asnjë biznes.",
             "Atëherë lista është faqja ku duhet të jesh, dhe të jesh aty si "
             "duhet kushton më pak sesa të përmendesh drejtpërdrejt. "
             "Kontrollo çfarë thotë profili yt para se ta marrësh të mirëqenë "
             "që ekziston."),
            ("A duhet ta bëj më shumë se një herë?",
             "Po, me një ritëm, sepse përgjigjet ndryshojnë pa paralajmërim "
             "dhe asgjë nuk të njofton. Një shënim në një skedar çdo muaj "
             "është gjithë metoda."),
        ],
        "related": [("/geo/", "Kërkimi me AI"),
                    ("/glossary/ai-search/", "Kërkimi me AI"),
                    ("/audit/", "Një auditim falas")],
    },

    {
        "slug": "when-ai-gets-your-business-wrong",
     "src": "c06b6aa2",
        "date": "2026-09-06",
        "updated": "2026-09-06",
        "topic": "Kërkimi me AI",
        "work": None,
        "service": ("/geo/", "Kërkimi me AI"),

        "title": "Kur AI e gabon biznesin tënd",
        "h1": "Të përmendi, dhe gjysma e asaj që tha është e vjetruar.",
        "summary": "Të përshkruhesh gabim është një rast i tretë, dhe "
                   "riparohet ndryshe nga mungesa.",
        "standfirst": "Një adresë e vjetër, orare të ndryshuara vite më parë, "
                      "një shërbim që nuk e bën më.",
        "description": "Çfarë të bësh kur një asistent thotë diçka të "
                       "pavërtetë për biznesin tënd: ku rri informacioni i "
                       "vjetër, dhe pse rregullimi i faqes sate nuk mjafton.",
        "og_desc": "Mungesa është një problem. Prania e gabuar është një "
                   "tjetër.",

        "body": [
            ("Përgjigja e shkurtër", [
                "<p>Korrigjo burimet, jo asistentin. Asgjë nga ajo që i "
                "shkruan nuk e arrin, dhe as ajo që ndryshon në faqen tënde "
                "nuk e arrin derisa të ndryshojë edhe materiali nga i cili "
                "mësoi.</p>",
                "<p>Pra puna është të gjesh cilën kopje të të dhënës së "
                "vjetër po lexon, dhe zakonisht janë 2 ose 3.</p>",
            ]),
            ("Dy mënyra për të gabuar", [
                "<p>Disa asistentë i lexojnë faqet ndërsa përgjigjen. Ata "
                "gabojnë sepse diçka e gjallë është gabim: një profil i "
                "vjetër, një listë që s'e ka prekur më askush, një faqe e "
                "jotja që rendit ende shërbimet e vitit të kaluar.</p>",
                "<p>Të tjerët përgjigjen nga materiali i trajnimit me një "
                "datë prerjeje. Ata përsërisin atë që ishte e vërtetë kur e "
                "mësuan, dhe asnjë korrigjim nuk i arrin derisa të "
                "ritrajnohen.</p>",
                "<p>Bëj të njëjtën pyetje te të dy llojet dhe ndryshimi mes "
                "përgjigjeve të thotë cilin problem ke.</p>",
            ]),
            ("Gjej kopjen që po lexon", [
                "<p>Kërko vetë të dhënën e gabuar, në thonjëza. Një adresë e "
                "vjetër ose një shërbim i braktisur janë vargje të veçanta, "
                "dhe faqet që i mbajnë ende kthehen të gjitha bashkë.</p>",
                "<p>Kontrollo në fillim faqen tënde, përfshirë faqet që nuk i "
                "lidh më askush. Një listë çmimesh e 2 viteve më parë është "
                "prapë një listë çmimesh e botuar.</p>",
            ]),
            ("Rregullo ato që i kontrollon, me radhë", [
                "<p>Në fillim profilin në Google, sepse e lexojnë më shumë "
                "gjëra se çdo gjë tjetër tënden. Pastaj faqet e tua, dhe "
                "fshi në vend që të fshehësh: një faqe pa lidhje mbetet e "
                "lexueshme.</p>",
                "<p>Pastaj rrjetet sociale, pastaj listat online. Aty ku një "
                "profil nuk korrigjohet dot, kërko që të hiqet.</p>",
            ]),
            ("Pastaj botoje korrigjimin qartë", [
                "<p>Vëre të dhënën e tanishme në një fjali, në një faqe, me "
                "fjalë të zakonshme: ku je tani, çfarë bën tani, kur hap "
                "tani. Ajo që lexohet si përgjigje përdoret si përgjigje.</p>",
                "<p>Mos shkruaj një faqe për gabimin. Shkruaj faqen që thotë "
                "të vërtetën, dhe bëje më të lehtën për t'u gjetur.</p>",
            ]),
            ("Prit që të marrë kohë, dhe kontrollo", [
                "<p>Lloji që lexon faqet mund ta marrë një faqe të korrigjuar "
                "brenda pak ditësh. Lloji i trajnuar ndjek një kalendar që "
                "askush nga jashtë nuk e boton, dhe nuk e lëviz asnjë "
                "kërkesë.</p>",
                "<p>Bëj të njëjtën pyetje çdo muaj dhe ruaji përgjigjet me "
                "datën pranë. Ai skedar është i vetmi regjistër që do të "
                "kesh.</p>",
            ]),
        ],
        "payoff": "Na dërgo emrin e biznesit dhe qytetin dhe pyesim disa "
                  "asistentë për ty, pastaj të dërgojmë çfarë thanë dhe "
                  "çfarë është e vjetruar.",
        "faq": [
            ("A mund t'i them që e ka gabim?",
             "Të shkruash një korrigjim në një bisedë ndryshon atë bisedë dhe "
             "asgjë tjetër. I ardhshmi që pyet merr përgjigjen e vjetër, "
             "sepse materiali prapa nuk ka lëvizur."),
            ("Shpiku një çmim që s'e kam bërë kurrë.",
             "Kontrollo nëse një konkurrent ose një listë online e boton atë "
             "çmim për një shërbim të ngjashëm, sepse zakonisht prej andej "
             "vjen. Të botosh intervalin tënd me fjalë të qarta është "
             "korrigjimi më i shpejtë që ekziston."),
            ("Thotë që kam mbyllur përgjithmonë.",
             "Ajo nis pothuajse gjithmonë nga një profil në Google, "
             "ndonjëherë nga një dublikatë që s'e dije se ekzistonte. Kërko "
             "emrin e biznesit tënd në hartë dhe shih nëse ka një kopje të "
             "dytë tënden."),
            ("Faqet e vjetra t'i heq apo t'i lë?",
             "Hiqi, ose përditësoji. Një faqe e vjetër e mbajtur nga dashuria "
             "është një pohim i botuar, dhe kushdo që lexon faqen tënde e "
             "trajton si të tanishme nëse faqja nuk thotë ndryshe."),
        ],
        "related": [("/geo/", "Kërkimi me AI"),
                    ("/seo/", "SEO dhe kërkim vendor"),
                    ("/audit/", "Një auditim falas")],
    },

    {
        "slug": "ai-search-milano",
     "src": "78736421",
        "date": "2026-09-06",
        "updated": "2026-09-06",
        "topic": "Kërkimi me AI",
        "work": None,
        "service": ("/geo/", "Kërkimi me AI"),

        "title": "Kërkimi me AI në Milano",
        "h1": "Në një qytet kaq të madh, asistenti duhet të zgjedhë 3.",
        "summary": "Milano i jep një asistenti më shumë kandidatë se çdo "
                   "qytet tjetër italian, dhe kjo e bën listën e shkurtër më "
                   "të vështirë për t'u arritur dhe më të vlefshme.",
        "standfirst": "Konkurrenca nuk janë bizneset sipër teje. Është "
                      "gjatësia e përgjigjes.",
        "description": "Si punon kërkimi me AI në një qytet me mijëra "
                       "konkurrentë: pse asistentët përmendin 3, çfarë "
                       "vendos cilët 3, dhe çfarë mund të ndryshojë një "
                       "biznes i vogël.",
        "og_desc": "Një faqe rezultatesh ka 10. Një përgjigje ka 3.",

        "body": [
            ("Pse një qytet i madh e ndryshon problemin", [
                "<p>Në një qytezë një asistent që përmend biznese vendore "
                "mund të ketë vetëm një grusht për të përshkruar. Në Milano "
                "për të njëjtën pyetje ka qindra, dhe prapë përgjigjet me "
                "3.</p>",
                "<p>Pra distanca mes të qenit i njohur dhe të qenit i "
                "përmendur këtu është më e madhe se kudo tjetër në Itali, dhe "
                "nuk mbyllet duke qenë pak më i mirë.</p>",
            ]),
            ("Çfarë e fut një biznes në një listë të shkurtër", [
                "<p>Diçka duhet ta veçojë në një fjali. Një lagje në vend të "
                "qytetit. Një shërbim i saktë në vend të zanatit. Një lloj "
                "klienti, një gjuhë e folur, një orar që nuk e mban askush "
                "tjetër.</p>",
                "<p>Asistentët i përshkruajnë bizneset në një rresht a dy. "
                "Një biznes që nuk përshkruhet dot në një rresht është i "
                "vështirë për t'u futur fare në një përgjigje.</p>",
            ]),
            ("Milano pyet në më shumë se një gjuhë", [
                "<p>Qyteti punon në italisht dhe një pjesë e mirë e biznesit "
                "atje bëhet në anglisht. Janë 2 pyetje të ndryshme, dhe "
                "asistentët i përgjigjen secilës me materialin që lexojnë "
                "dot në atë gjuhë.</p>",
                "<p>Një faqe që ekziston vetëm në italisht mungon nga gjysma "
                "e pyetjes, në të vetmin qytet italian ku ajo gjysmë është e "
                "madhe.</p>",
            ]),
            ("Lagjja është njësia e vërtetë", [
                "<p>Askush që jeton atje nuk kërkon për gjithë qytetin. Kërkon "
                "Navigli, Isola, Porta Romana, Lambrate, dhe nënkupton 15 "
                "minuta në këmbë.</p>",
                "<p>Një faqe që emërton zonën ku punon i përgjigjet një "
                "pyetjeje që bëhet vërtet, dhe konkurron me ndonjë dhjetëshe "
                "biznesesh në vend të ndonjë mijëshe.</p>",
            ]),
            ("Kontrolloje para se të shpenzosh", [
                "<p>Pyet 3 asistentë për një rekomandim në zanatin tënd dhe "
                "në lagjen tënde. Shkruaj kë përmendin dhe datën pranë.</p>",
                "<p>Bëje sërish për gjithë qytetin dhe krahaso. Nëse del në "
                "njërën e jo në tjetrën, e di tashmë cilën faqe të "
                "shkruash.</p>",
            ]),
        ],
        "payoff": "Na thuaj zanatin tënd dhe zonën tënde të Milanos dhe "
                  "pyesim ne asistentët, pastaj të dërgojmë përgjigjet.",
        "faq": [
            ("Jemi jashtë qendrës. A na dëmton?",
             "Për një pyetje mbi qytetin, po. Për një pyetje mbi lagjen është "
             "arsyeja pse do të përmendeshe fare, dhe pyetjet mbi lagjen janë "
             "ato që bota i bën vërtet."),
            ("A ndryshon nga SEO në Milano?",
             "Puna mbivendoset dhe rezultati jo. Kërkimi tregon një listë ku "
             "mund të dalësh i teti; një përgjigje përmend 3 biznese dhe të "
             "tjerat nuk i zë në gojë."),
            ("A na duhet një version anglisht i faqes?",
             "Në Milano vlen më shumë se në shumicën e qyteteve italiane, "
             "sepse një pjesë reale e blerjeve bëhet në anglisht. Gjetkë "
             "zakonisht është punë e mëvonshme."),
            ("Sa kohë do e gjitha kjo?",
             "Të botosh një faqe që përgjigjet do një pasdite. Të kapesh "
             "varet nga asistenti, dhe ata që punojnë me material trajnimi "
             "ndjekin një kalendar që askush nga jashtë nuk e boton."),
        ],
        "related": [("/geo/", "Kërkimi me AI"),
                    ("/glossary/ai-search/", "Kërkimi me AI"),
                    ("/audit/", "Një auditim falas")],
    },
    # 6 shkrime për tregun italian, 2026-09-06. Regjistri ti. Durrës me ë,
    # Shqipëri me ë. Termat nga glossary.TERMS: software me porosi, profili
    # në Google, klikime.

    {
        "slug": "what-meta-ads-cost-in-italy",
     "src": "4dec08bc",
        "date": "2026-09-06",
        "updated": "2026-09-06",
        "topic": "Meta ads",
        "work": None,
        "service": ("/meta-ads/", "Meta ads"),

        "title": "Sa kushton reklama në Instagram",
        "h1": "Pjesa më e madhe e asaj që shpenzon nuk vjen te ne.",
        "summary": "Tarifa dhe buxheti janë para të ndryshme, dhe vetëm njëra "
                   "prej tyre është çmim që e vendos dikush.",
        "standfirst": "Çdo muaj dalin dy shuma nga llogaria jote. Një studio "
                      "që të thotë vetëm një po fsheh cilën.",
        "description": "Sa i kushtojnë reklamat në Instagram dhe Facebook një "
                       "biznesi të vogël italian: çfarë vendos tarifën, "
                       "çfarë vendos buxhetin, dhe ku humbasin paratë.",
        "og_desc": "Dalin dy shuma nga llogaria. Vetëm njëra është jona.",

        "body": [
            ("Pse do të nisnim nga Instagram", [
                "<p>Një butik, një pastiçeri dhe një b&amp;b shesin të gjithë "
                "diçka që del bukur në foto, dhe në Instagram fotoja është e "
                "gjithë reklama. Një hidraulik shet fundin e një problemi, që "
                "në foto nuk duket dhe me shkrim po.</p>",
                "<p>Sistemi i blerjes është i njëjti në të dyja rastet. Se ku "
                "t'i çosh paratë është një gjykim për mallin tënd, jo për "
                "software-in.</p>",
            ]),
            ("Dy shumat", [
                "<p>Buxheti shkon te Meta dhe blen shfaqjet. Tarifa vjen te "
                "ne dhe blen ngritjen, tekstet, mbikëqyrjen dhe ndryshimet. "
                "Vijnë në dy fatura sepse janë dy blerje.</p>",
                "<p>Kush të jep një shifër të vetme për të dyja ose po e "
                "hamendëson buxhetin tënd ose po merr një pjesë prej tij.</p>",
            ]),
            ("Çfarë vendos tarifën", [
                "<p>Sa publikë, sa materiale, sa shpesh ndryshojnë, dhe nëse "
                "ka dikush që u përgjigjet mesazheve që kthehen. Një fushatë e "
                "vetme që rri gjithë vitin nuk është e njëjta punë me 4 "
                "sezonale.</p>",
                "<p>E mbajmë fikse dhe jo si përqindje mbi buxhetin, kështu "
                "këshilla për të shpenzuar më shumë nuk është kurrë një "
                "këshillë që na paguan më shumë.</p>",
            ]),
            ("Çfarë vendos buxhetin", [
                "<p>Me sa e shet, sa shpesh një klient blen sërish, dhe sa "
                "njerëz aty rreth mund ta duan vërtet këtë muaj. Një prerje "
                "flokësh 40 euro dhe një kaldajë 4.000 euro kanë aritmetika "
                "krejt të ndryshme para se të shpenzohet një cent.</p>",
                "<p>Nis nga një shifër që nuk të mungon, lëre të punojë sa "
                "duhet që të thotë diçka, dhe lexo kërkesat e jo pëlqimet.</p>",
            ]),
            ("Ku humbasin paratë atje", [
                "<p>Një reklamë në italisht që të çon te një faqe në "
                "anglisht. Një mesazh të shtunën i lexuar të hënën. Një numër "
                "në profil që bie në një prapavijë ku nuk rri askush.</p>",
                "<p>Asnjë nga këto nuk është fushata. Të gjitha paguhen nga "
                "fushata, dhe janë pjesa më e lirë e gjithë punës për t'u "
                "rregulluar.</p>",
            ]),
        ],
        "payoff": "Na thuaj çfarë shet dhe sa vlen një klient për ty, dhe të "
                  "themi nëse reklama është leva e duhur apo jo.",
        "faq": [
            ("A i bëni në italisht?",
             "Po, dhe reklama, faqja ku bie dhe përgjigjja duhet të jenë në "
             "të njëjtën gjuhë ose paratë humbasin midis tyre. Këtu është "
             "gjëja e zakonshme dhe jo një kërkesë e veçantë."),
            ("A merrni përqindje mbi shpenzimin?",
             "Jo. Një tarifë fikse, e rënë dakord para se të nisë gjë. "
             "Përqindja e paguan më shumë një studio që të thotë të shpenzosh "
             "më shumë, dhe preferojmë të mos e bëjmë atë bisedë me veten."),
            ("Pas sa kohe kuptohet nëse funksionon?",
             "Pas aq kohe sa platforma të pushojë së hamendësuari dhe sa të "
             "vijnë kërkesa në numër që ka kuptim. Të gjykosh një fushatë pas "
             "3 ditësh është të gjykosh zhurmën."),
            ("Po nëse për zanatin tim nuk funksionon?",
             "Ta themi dhe ndalojmë. Disa gjëra shiten me një kërkim dhe jo "
             "me një scroll, dhe një studio që nuk di të të thotë cila është "
             "e jotja nuk ka parë."),
        ],
        "related": [("/meta-ads/", "Meta ads"),
                    ("/web-design/", "Faqe interneti"),
                    ("/audit/", "Një auditim falas")],
    },

    {
        "slug": "what-custom-software-costs-in-italy",
     "src": "3125856f",
        "date": "2026-09-06",
        "updated": "2026-09-06",
        "topic": "Software me porosi",
        "work": None,
        "service": ("/systems/", "Software me porosi"),

        "title": "Sa kushton një gestionale me porosi",
        "h1": "Licenca që pushon së paguari nuk është i gjithë kursimi.",
        "summary": "I gatshëm, për postacion, në muaj, përgjithmonë. Ose "
                   "ndërtuar një herë rreth një zanati të vetëm.",
        "description": "Sa i kushton një gestionale një biznesi të vogël "
                       "italian, si krahasohet një licencë për postacion me "
                       "diçka të ndërtuar një herë, dhe çfarë kushton ende "
                       "pas.",
        "standfirst": "Një parukeri, një b&amp;b dhe një firmë ndërtimi i shesin "
                      "të njëjtin software me tri etiketa të ndryshme.",
        "og_desc": "Për postacion, në muaj, përgjithmonë. Ose ndërtuar një "
                   "herë.",

        "body": [
            ("Çfarë ka në treg", [
                "<p>Ka paketën për parukeri, atë për restorante, atë për "
                "palestra, atë për qendra estetike, atë për b&amp;b dhe atë për "
                "firma ndërtimi. Poshtë shumë prej tyre është i njëjti sistem "
                "me një fjalë tjetër në ekranin e hyrjes.</p>",
                "<p>Nuk është skandal. Është e vetmja mënyrë që një shitës të "
                "shesë te 6 zanate njëherësh, dhe për shumë biznese mjafton "
                "vërtet.</p>",
            ]),
            ("Kur paketa pushon së shkuari", [
                "<p>Në çastin kur puna jote ka nevojë për një fushë që paketa "
                "nuk e ka, dhe zgjidhja bëhet ta mbash atë pjesë në një "
                "fletore aty pranë. Tani ke 2 sisteme dhe vetëm në njërin "
                "kërkohet.</p>",
                "<p>Shenja e dytë është numri i postacioneve. Një software që "
                "paguhet për person në muaj bëhet më i shtrenjtë pikërisht kur "
                "biznesi po shkon mirë.</p>",
            ]),
            ("Sa kushton vërtet ta ndërtosh një herë", [
                "<p>Ndërtimi është një pagesë e vetme, e matur sipas sa gjëra "
                "duhet të mbajë dhe sa prej tyre flasin me njëra-tjetrën. "
                "Stoku, punët, klientët dhe paratë në një vend të vetëm është "
                "punë më e madhe se secila prej tyre veç.</p>",
                "<p>Ajo që nuk e sjell me vete është një licencë mujore, një "
                "çmim për postacion, ose një rritje çdo janar e vendosur nga "
                "dikush që nuk e ke parë kurrë.</p>",
            ]),
            ("Çfarë kushton ende pas", [
                "<p>Një vend ku të punojë, një domen, kopjet rezervë, dhe "
                "koha kur do ta ndryshosh. Ndërtojmë mbi infrastrukturë falas "
                "aty ku plani falas mjafton ndershmërisht, dhe e themi qartë "
                "kur nuk do të mjaftojë.</p>",
                "<p>Sistemi që punon për një dyqan orësh në Durrës nuk "
                "kushton asgjë në muaj. Është fakt për madhësinë e tij, jo "
                "premtim për tënden.</p>",
            ]),
            ("Kur është më mirë ta marrësh me qira", [
                "<p>Nëse një paketë mbulon atë që bën, bli paketën. Nëse të "
                "duhet në punë javën tjetër, bli paketën. Nëse biznesi po "
                "vendos ende çfarë është, bli paketën dhe ndërto më vonë.</p>",
                "<p>Ndërtimi ia vlen kur mënyra si punon është ajo që bën "
                "paratë, dhe software-i për momentin i shkon kundër.</p>",
            ]),
        ],
        "payoff": "Na thuaj cila punë të ha një mbrëmje çdo muaj dhe të themi "
                  "nëse duhet ta prekë një software.",
        "faq": [
            ("Në fund kushton më pak se një abonim?",
             "Varet plotësisht nga sa gjatë e mban dhe sa njerëz hyjnë. Një "
             "ndërtim është një pagesë e vetme kundrejt një fature që nuk "
             "mbaron kurrë, prandaj përgjigjja është aritmetikë dhe e bëjmë "
             "me ty para se të angazhohesh."),
            ("I kujt është?",
             "Yti. Kodi, llogaritë dhe të dhënat janë në emër të biznesit që "
             "ditën e parë, dhe është i dokumentuar që dikush tjetër ta marrë "
             "përsipër."),
            ("A flet me faturimin elektronik italian?",
             "Mund të ndërtohet që ta bëjë, dhe është pyetje për "
             "kontabilistin tënd para se të jetë për ne, sepse sistemi nga i "
             "cili tashmë nis faturat vendos pjesën më të madhe të "
             "përgjigjes."),
            ("Po nëse na vjen i vogël?",
             "Zgjerohet, sepse është yti. Një paketë nuk zgjerohet, prandaj të "
             "vijë e vogël do të thotë të nisësh nga e para diku tjetër."),
        ],
        "related": [("/systems/", "Software me porosi"),
                    ("/audit/", "Një auditim falas")],
    },

    {
        "slug": "web-design-milano",
     "src": "f137ba9d",
        "date": "2026-09-06",
        "updated": "2026-09-06",
        "topic": "Faqe interneti",
        "work": None,
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Faqe interneti në Milano",
        "h1": "Atje nuk të mbarojnë studiot. Të mbaron durimi për t'i "
              "krahasuar.",
        "summary": "Mes çfarësh po zgjedh vërtet një biznes i vogël në "
                   "Milano, dhe ku hyn një studio 900 kilometra larg.",
        "standfirst": "Pjesa e vështirë nuk është të gjesh dikë. Është të "
                      "dallosh dy oferta që tingëllojnë njësoj mirë.",
        "description": "Si t'i krahasosh studiot e uebit nëse ke një biznes "
                       "të vogël në Milano, çfarë ndryshon largësia dhe "
                       "çfarë jo, dhe kur ia vlen të marrësh dikë në qytet.",
        "og_desc": "E vështira nuk është t'i gjesh. Është t'i dallosh.",

        "body": [
            ("Për kë është", [
                "<p>Një dyqan, një studio ose një ambulancë me një person deri "
                "në njëzet, që shet te një pjesë e qytetit dhe jo te i gjithë "
                "vendi. Jo një markë me zyrë marketingu, që duhet të marrë "
                "një agjenci dhe do ta marrë.</p>",
            ]),
            ("Mes çfarësh po zgjedh", [
                "<p>Një shabllon i mbushur lirë, një agjenci që do të të shesë "
                "një proces, një i pavarur që mund të jetë shumë i mirë dhe "
                "mund të zhduket, ose dikush që e ndërton gjënë dhe të dorëzon "
                "çelësat.</p>",
                "<p>Të 4 prodhojnë një faqe. Ndryshojnë në atë që të mbetet në "
                "dorë pas, që është pjesa të cilën askush nuk e pyet derisa "
                "duhet.</p>",
            ]),
            ("Puna bëhet nga larg", [
                "<p>Jemi në Durrës dhe puna arrin Milanon me WhatsApp, email "
                "dhe një ekran që e shohim bashkë. Askush nuk vjen të "
                "fotografojë dyqanin, dhe nëse punës i duhet ajo, nuk është "
                "punë për ne.</p>",
                "<p>Ajo që udhëton përsosur është ndërtimi. Çdo faqe që kemi "
                "bërë del në italisht përveç shqipes dhe anglishtes, prandaj "
                "të shkruash për një lexues italian është ajo që bëjmë dhe jo "
                "një përkthim i ngjitur në fund.</p>",
            ]),
            ("Çfarë do të ndërtonim të parën", [
                "<p>Faqen që i përgjigjet pyetjes që dikush shkroi, një mënyrë "
                "për të të gjetur që punon nga telefoni me një gisht, dhe një "
                "profil në Google që thotë të njëjtat gjëra me të dyja. Me këtë "
                "radhë, sepse i treti shpesh sjell klientët e parë.</p>",
                "<p>Çdo gjë zbukuruese pret derisa të vijë diçka për t'u "
                "zbukuruar.</p>",
            ]),
            ("Kur duhet marrë dikush në qytet", [
                "<p>Nëse do një njeri në dhomë, nëse punës i duhen fotografi "
                "të bëra në ambientet e tua, ose nëse thjesht preferon të "
                "blesh nga një fqinj. Të 3 janë arsye të mira dhe asnjëra nuk "
                "ka të bëjë me kodin.</p>",
            ]),
        ],
        "payoff": "Na dërgo adresën dhe të themi çfarë do të ndryshonim të "
                  "parën, kushdo qoftë ai që e bën pastaj.",
        "faq": [
            ("A jeni në Milano?",
             "Jo. Studioja rri në Shqipëri dhe e gjithë puna bëhet nga larg. "
             "Preferojmë ta vëmë në rreshtin e parë të përgjigjes sesa ta "
             "zbulosh pas tre email-esh."),
            ("Kushton më pak sepse nuk jeni atje?",
             "Zakonisht po. Preferojmë ta themi qartë në vend që të bëjmë sikur "
             "çmimi vjen nga diçka misterioze, dhe është edhe arsyeja pse nuk "
             "do të garojmë për të qenë oferta më e ulët që merr."),
            ("Kush e shkruan italishten?",
             "E shkruajmë ne, dhe është e shkruar e jo e përkthyer. Një faqe e "
             "kthyer në italisht nga diçka tjetër ndihet, dhe një lexues "
             "italian e kap brenda një fjalie."),
            ("Çfarë më mbetet në fund?",
             "Domeni, llogaria e hostingut dhe kodi, të gjitha në emër të "
             "biznesit tënd që ditën e parë. Nuk mbajmë asgjë për llogari "
             "tënde dhe nuk ka asnjë dorëzim për t'u negociuar."),
        ],
        "related": [("/web-design/", "Faqe interneti"),
                    ("/blog/seo-milano/", "SEO në Milano"),
                    ("/audit/", "Një auditim falas")],
    },

    {
        "slug": "voucher-doppia-transizione",
     "src": "56cfaec4",
        "date": "2026-09-06",
        "updated": "2026-09-06",
        "topic": "Software me porosi",
        "work": None,
        "service": ("/systems/", "Software me porosi"),

        "title": "Vauçeri italian për dixhitalizimin",
        "h1": "Një pjesë e paguan dikush tjetër, dhe shumica e humbasin "
              "afatin.",
        "summary": "Dhomat e tregtisë italiane kanë një vauçer kombëtar për "
                   "dixhitalizimin, dhe secila i vendos vetë datat.",
        "standfirst": "Mbulon sistemet e menaxhimit. Nuk mbulon qartë një "
                      "faqe interneti, dhe preferojmë ta themi.",
        "description": "Çfarë mbulon Voucher Doppia Transizione, kush e "
                       "drejton, si të gjesh afatin e dhomës sate të "
                       "tregtisë, dhe pjesa që faqja jote ndoshta nuk e "
                       "prek.",
        "og_desc": "Një vauçer kombëtar me njëqind afate vendore.",

        "body": [
            ("Çfarë është", [
                "<p>Edicioni i parë kombëtar i një vauçeri që drejtohet "
                "përmes Punto Impresa Digitale, krahut dixhital të dhomave të "
                "tregtisë. Është contributo a fondo perduto, pra grant e jo "
                "hua, në regjimin de minimis.</p>",
                "<p>Skema vë pas tij 150 milionë euro nga 2026 deri në 2029, "
                "deri në 70% të projektit sipas dhomës. Verifikuar më 6 "
                "shtator 2026 te "
                "<a href=\"https://www.puntoimpresadigitale.camcom.it/bandi-nazionali/bando-doppia-transizione-2026\" "
                "target=\"_blank\" rel=\"noopener\">faqja e skemës</a>, dhe "
                "këto gjëra lëvizin, prandaj lexoje atje para se të mbështetesh "
                "te ajo.</p>",
            ]),
            ("Problemi është që s'ka një afat të vetëm", [
                "<p>Janë para kombëtare të shpërndara vendore. Çdo dhomë "
                "tregtie hap dhe mbyll afatin e vet dhe vë tavanin e vet, "
                "prandaj Bergamo dhe Bari ecin me dy orë të ndryshme brenda "
                "së njëjtës skemë.</p>",
                "<p>Kërkesat përgatiten në ReStart, te "
                "<a href=\"https://restart.infocamere.it/\" target=\"_blank\" "
                "rel=\"noopener\">restart.infocamere.it</a>. E vetmja datë që "
                "të përket është ajo e dhomës sate, dhe rri në faqen e dhomës "
                "sate e jo diku në nivel kombëtar.</p>",
            ]),
            ("Çfarë mbulon", [
                "<p>Lista e pranueshme shkon nga inteligjenca artificiale te "
                "kiberssiguria, te pajisjet e lidhura, te cloud, te sistemet "
                "ERP dhe CRM, te analiza e të dhënave, te blockchain, te "
                "robotika, te realiteti i shtuar, te mjetet e "
                "qëndrueshmërisë, plus konsulenca dhe trajnimi rreth "
                "tyre.</p>",
                "<p>ERP dhe CRM është rreshti që i intereson një biznesi të "
                "vogël me problem stoku. Është e njëjta kategori me një sistem "
                "menaxhimi të ndërtuar rreth një zanati të vetëm.</p>",
            ]),
            ("Çfarë nuk mbulon qartë", [
                "<p>Një faqe interneti. Në kategoritë e publikuara nuk dalin "
                "faqe, dyqane online ose reklama, dhe nuk i fusim ne brenda "
                "sepse do të na leverdiste. Nëse dikush të thotë se vauçeri "
                "paguan një faqe të re, pyete cilën kategori.</p>",
                "<p>Pyet dhomën tënde para se të bësh plane, dhe pyete me "
                "shkrim.</p>",
            ]),
            ("Çfarë të bësh këtë javë nëse të përket", [
                "<p>Gjej dhomën tënde, shih nëse afati është i hapur, dhe "
                "lexo kategoritë përballë gjësë që do vërtet të ndërtosh. "
                "Është një orë punë dhe vjen para se dikush të të bëjë një "
                "ofertë.</p>",
                "<p>Asgjë nga këto nuk është mendim kontabilisti, dhe ne nuk "
                "jemi të tillë. Është ku të shohësh.</p>",
            ]),
        ],
        "payoff": "Na thuaj çfarë do të ndërtoje me to dhe të themi nëse i "
                  "ngjan një kategorie të pranueshme apo një shprese.",
        "faq": [
            ("A e bëni ju kërkesën?",
             "Jo. Ajo është punë për kontabilistin tënd ose për një konsulent "
             "që merret me bandi si zanat, dhe ta bësh keq të kushton afatin. "
             "Mund ta përshkruajmë me shkrim pjesën teknike të një projekti që "
             "ta paraqesë dikush tjetër."),
            ("A vlen kush vjen i pari?",
             "E vendos çdo dhomë, dhe disa e bëjnë kështu, prandaj data e "
             "hapjes vlen sa ajo e mbylljes. Lexo rregulloren e dhomës sate e "
             "jo përmbledhjen e një tjetre."),
            ("Po nëse afati i dhomës sime ka mbyllur?",
             "Skema është e financuar deri në 2029, prandaj shumë mundet të "
             "ketë një raund tjetër. Është arsye për ta vënë projektin me "
             "shkrim tani, jo për të nxjerrë me nxitim një të keq këtë muaj."),
            ("A mund ta përdor për trajnim?",
             "Konsulenca e specializuar dhe trajnimi janë në listën e "
             "pranueshme, prandaj shpesh po. Nëse yti hyn e vendos dhoma, dhe "
             "përgjigjen ata."),
        ],
        "related": [("/systems/", "Software me porosi"),
                    ("/audit/", "Një auditim falas")],
    },

    {
        "slug": "what-an-italian-website-must-show",
     "src": "808de016",
        "date": "2026-09-06",
        "updated": "2026-09-06",
        "topic": "Faqe interneti",
        "work": None,
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Çfarë duhet të ketë një faqe italiane",
        "h1": "Gjashtë gjëra për të kontrolluar te faqja jote, në rreth 5 "
              "minuta.",
        "summary": "Një pjesë është ligj me nen të saktë. Një tjetër është "
                   "rregull për të cilin ndoshta të kanë trembur pa arsye.",
        "standfirst": "Hape faqen tënde ndërsa lexon. Shumica e këtyre "
                      "rregullohen me një rresht.",
        "description": "Çfarë duhet të mbajë faqja e një biznesi italian: "
                       "partita IVA dhe ku shkon, çfarë shton një dyqan "
                       "online, rregulli i cookies, dhe kujt i vlen "
                       "aksesueshmëria.",
        "og_desc": "Hape faqen tënde ndërsa lexon këtë.",

        "body": [
            ("Partita IVA, në faqen kryesore", [
                "<p>Kush ka një partita IVA duhet ta botojë te faqja, dhe "
                "norma thotë pikërisht faqen kryesore. Vjen nga neni 35 i "
                "D.P.R. 633/1972, dhe sanksioni i raportuar nga "
                "<a href=\"https://www.lexdo.it/blog/dati-obbligatori-sito-web/\" "
                "target=\"_blank\" rel=\"noopener\">ata që shkruajnë për "
                "të</a> shkon nga 258,23 në 2.065,83 euro.</p>",
                "<p>Fundi i faqes vlen. Vetëm faqja e kontaktit jo, sepse "
                "norma thotë ku.</p>",
            ]),
            ("Një dyqan online duhet të thotë më shumë", [
                "<p>Shitja online shton emrin, selinë ligjore, një mënyrë të "
                "shpejtë për të kapur një njeri, dhe numrin e Registro "
                "Imprese ose REA, sipas nenit 7 të D.Lgs. 70/2003.</p>",
                "<p>Një formular kontakti vetëm nuk është mënyrë e shpejtë për "
                "të kapur një njeri. Një adresë dhe një telefon po.</p>",
            ]),
            ("Rregulli i cookies që gabohet më shumë", [
                "<p>Pranimi, refuzimi dhe personalizimi duhet të jenë njësoj "
                "të lehta për t'u shtypur. Një Prano i madh me ngjyrë pranë "
                "një lidhjeje të vogël gri është pikërisht skema që "
                "<a href=\"https://www.garanteprivacy.it/home/docweb/-/docweb-display/docweb/9677876\" "
                "target=\"_blank\" rel=\"noopener\">udhëzimet e Garante për "
                "cookies</a> u shkruan për ta ndalur.</p>",
                "<p>Cookies jo teknike rrinë të fikura derisa dikush të thotë "
                "po, dhe një refuzim nuk është arsye për të pyetur sërish "
                "nesër.</p>",
            ]),
            ("Ligji i aksesueshmërisë ndoshta nuk të prek", [
                "<p>European Accessibility Act mbërriti në Itali si D.Lgs. "
                "82/2022 dhe zbatohet nga qershori 2025, dhe që atëherë shumë "
                "bizneseve të vogla u është thënë se duhet të "
                "përshtaten.</p>",
                "<p>Mikrondërmarrjet që ofrojnë shërbime janë të përjashtuara: "
                "nën 10 persona dhe nën 2 milionë euro qarkullim. Nëse je ti, "
                "përgjigjja e ndershme është që ligji nuk të arrin, dhe kush "
                "po të bën ofertë për t'u përshtatur duhej të ta kishte "
                "thënë.</p>",
            ]),
            ("Çfarë të bësh me gjithë këtë", [
                "<p>Kontrollo të 4 më sipër te faqja jote tani. Pastaj bëje "
                "të aksesueshme sido që të jetë nëse shet te publiku, sepse të "
                "jesh i lexueshëm në një ekran të keq me sy të lodhur nuk "
                "është çështje ligjore.</p>",
                "<p>Kjo është ku të shohësh dhe jo mendim ligjor, dhe personi "
                "me të cilin ta konfirmosh është kontabilisti yt.</p>",
            ]),
        ],
        "payoff": "Na dërgo adresën dhe të listojmë çfarë mungon, me normën "
                  "pranë secilës.",
        "faq": [
            ("Ku saktësisht duhet vënë partita IVA?",
             "Te faqja kryesore. Shumica e vënë te fundi i faqes, që shfaqet "
             "te faqja kryesore dhe kudo tjetër njëherësh, dhe është mënyra më "
             "e thjeshtë për të pushuar së menduari për të."),
            ("A më duhet vërtet një banner cookies?",
             "Vetëm nëse faqja ngarkon diçka që nuk është rreptësisht e "
             "nevojshme, që zakonisht do të thotë statistika, video të "
             "ngulitura ose një chat. Një faqe që nuk ngarkon asnjë prej "
             "tyre nuk ka nevojë për banner, dhe një banner mbi një faqe që "
             "s'ka nevojë është thjesht diçka për të klikuar."),
            ("Faqen ma bëri dikush që u zhduk.",
             "Atëherë nis nga kush e ka domenin dhe hostingun, sepse gjithçka "
             "më sipër është e parregullueshme derisa dikush të mund t'i "
             "ndryshojë faqet. Është problem tjetër dhe më i ngutshëm."),
            ("A është një studio shqiptare vendi i duhur për të pyetur për ligj italian?",
             "Për ku të shohësh po, dhe i kemi shkruar nenet që të mund të na "
             "kontrollosh. Për të ditur nëse i përket biznesit tënd pyet "
             "kontabilistin, që është personi që përgjigjet për të."),
        ],
        "related": [("/web-design/", "Faqe interneti"),
                    ("/audit/", "Një auditim falas")],
    },

    {
        "slug": "instagram-or-the-local-tv-slot",
     "src": "e923f4a2",
        "date": "2026-09-06",
        "updated": "2026-09-06",
        "topic": "Meta ads",
        "work": None,
        "service": ("/meta-ads/", "Meta ads"),

        "title": "Instagram apo televizioni vendor",
        "h1": "Për shumë njerëz fjala reklamë do të thotë ende televizor.",
        "summary": "Ku shkojnë sot paratë e reklamës së një biznesi të vogël "
                   "italian, dhe si të kuptosh cila gjysmë punon.",
        "standfirst": "Njëra të thotë saktësisht kush erdhi. Tjetra të thotë "
                      "sa veta ndoshta.",
        "description": "Televizioni vendor, radioja, gazeta falas apo "
                       "Instagrami: çfarë merr një biznes i vogël italian me "
                       "të njëjtat para, dhe cila mund të matet vërtet.",
        "og_desc": "Njëra të thotë kush erdhi. Tjetra sa veta ndoshta.",

        "body": [
            ("Pse krahasimi është ende i gjallë", [
                "<p>Shumë biznese të vogla italiane e mendojnë ende reklamën "
                "si një hapësirë mbi një ekran ose mbi një faqe, sepse për 30 "
                "vjet ajo ishte, dhe ata që i shesin ato hapësira vazhdojnë të "
                "marrin në telefon.</p>",
                "<p>Nuk e kanë krejt gabim. Një hapësirë vendore arrin njerëz "
                "që nuk po të kërkojnë, që është e vetmja gjë që kërkimi nuk "
                "di ta bëjë.</p>",
            ]),
            ("Çfarë blen vërtet secila", [
                "<p>Një hapësirë në transmetim blen shfaqje te një grup i madh "
                "i përcaktuar kryesisht nga koha kur po shihte. Një fushatë në "
                "rrjete blen shfaqje te një grup më i vogël i përcaktuar nga ku "
                "jeton, sa vjeç është dhe çfarë ka treguar se ndjek.</p>",
                "<p>Asnjëra nuk është më e mirë në abstrakt. Janë dy forma të "
                "ndryshme të së njëjtës blerje.</p>",
            ]),
            ("Ndryshimi që ka rëndësi është çfarë kthehet", [
                "<p>Pas një hapësire në transmetim di sa kushtoi dhe pak a "
                "shumë sa njerëz mund ta shihnin. Pas një fushate në rrjete di "
                "sa klikuan, çfarë bënë pastaj, dhe sa të kushtoi çdo "
                "kërkesë.</p>",
                "<p>Nuk është pohim se cila shet më shumë. Është pohim se "
                "vetëm njëra mund të kontrollohet, dhe një shpenzim që nuk "
                "matet rinovohet me ndjesi.</p>",
            ]),
            ("Kur kanali i vjetër fiton ende", [
                "<p>Hapja e një dyqani. Një zanat ku ai që blen është 70 vjeç "
                "dhe radion e ka ndezur gjithë ditën. Çdo gjë ku të jesh i "
                "njohur në zonë vlen më shumë se të gjendesh nga dikush i "
                "caktuar.</p>",
                "<p>Edhe sponsorizimi i skuadrës së fshatit është reklamë, dhe "
                "në një vend të vogël ndonjëherë i mund të gjitha ato që janë "
                "në këtë faqe.</p>",
            ]),
            ("Si ta bësh krahasimin ndershmërisht", [
                "<p>Pyet çdo klient që hyn se ku dëgjoi për ty, për një muaj, "
                "dhe shkruaje. Është një muaj i mërzitshëm dhe mbyll debate që "
                "asnjë panel nuk i mbyll.</p>",
                "<p>Pastaj vëre buxhetin tjetër aty ku ishin përgjigjet, dhe "
                "jo aty ku ishte fatura e fundit.</p>",
            ]),
        ],
        "payoff": "Na thuaj sa ke shpenzuar dhe ku, dhe të themi cila pjesë "
                  "e asaj shpenzimi mund të matet fare.",
        "faq": [
            ("Instagrami kushton më pak se televizioni vendor?",
             "Për person të arritur zakonisht po. Për klient që hyn vërtet "
             "varet plotësisht nga zanati, dhe kush përgjigjet pa të pyetur "
             "çfarë shet po të shet shërbimin e vet."),
            ("T'i bëj të dyja?",
             "Nëse buxheti i mbulon vërtet të dyja po, dhe mat atë që matet "
             "që të shohësh çfarë duhet të mundë tjetra. Nëse mbulon një, nis "
             "nga ajo që të kthen përgjigje."),
            ("A sheh njeri nën 40 vjeç kanalet vendore?",
             "Disa po, dhe është pyetja e gabuar. E duhura është nëse i "
             "shohin klientët e tu, dhe këtë e mëson duke i pyetur ata në vend "
             "që të pyesësh ne."),
            ("Po gazeta falas e zonës?",
             "E njëjta aritmetikë me transmetimin, zakonisht kushton më pak, "
             "dhe shpesh është më e synuar se të dyja sepse bie në një grup të "
             "përcaktuar kutish postare. Ia vlen t'i marrësh çmimin para se ta "
             "hedhësh poshtë."),
        ],
        "related": [("/meta-ads/", "Meta ads"),
                    ("/seo/", "SEO dhe kërkim vendor"),
                    ("/audit/", "Një auditim falas")],
    },

    # =============================================== INDUSTRY: HOLIDAY LETS ===
    {
        "slug": "holiday-apartments",
        "src": "45c099e4",
        "ask": ("apartamente pushimi", "Durrës"),
        "date": "2026-10-07",
        "updated": "2026-12-04",
        "topic": "Faqe interneti",
        "work": "vila-flamuri",
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Faqe për apartamente pushimi në Durrës",
        "h1": "Portalin e paguan sërish për një mysafir që të njeh tashmë.",
        "summary": "Një mysafir që kthehet të kushton të njëjtin komision si "
                   "një i panjohur. Vetëm një faqe e jotja e ndryshon këtë.",
        "standfirst": "Komisioni nuk është pjesa që dhemb. Ta paguash dy herë, "
                      "për dikë që ta di tashmë emrin, po.",
        "description": "Pse apartamentet dhe vilat e vogla vazhdojnë të "
                       "paguajnë komision për mysafirë që i kanë tashmë, dhe "
                       "çfarë duhet të bëjë një faqe për ta fituar mesazhin.",
        "og_desc": "Portali ta prezantoi një herë. Ti paguan për çdo qëndrim "
                   "pas asaj.",
        "image": ("vila-flamuri-home.webp", 900, 453,
                  "Ballina e një faqeje apartamentesh pushimi, me një "
                  "fotografi të shtëpisë dhe një shirit që kërkon datat e "
                  "mbërritjes",
                  "Vila Flamuri, vilaflamuri.com"),

        "body": [
            ("Përgjigjja e shkurtër", [
                "<p>Një portal është shumë i mirë në një punë, që është të të "
                "nxjerrë para dikujt që nuk ka dëgjuar kurrë për ty. Dhe "
                "paguhet njësoj, pavarësisht nëse e bëri atë punë apo jo.</p>",
                "<p>Pra faqja nuk është aty për ta mundur portalin. Është aty "
                "për të marrë mysafirin që portali e prezantoi tashmë.</p>",
            ]),
            ("Portali është i mirë pikërisht në një punë", [
                "<p>Të të gjejë një i panjohur ia vlen të paguhet. Një familje "
                "që zgjedh një bregdet ku nuk ka qenë kurrë ka nevojë për një "
                "vend ku të krahasojë, dhe asnjë faqe e vogël nuk do të jetë "
                "ajo.</p>",
                "<p>Problemi nis sapo i panjohuri pushon së qeni i tillë. "
                "Asgjë në atë marrëveshje nuk e vëren se erdhën në gusht, u "
                "ndien mirë, dhe do të të kishin shkruar drejtpërdrejt po të "
                "kishte ku.</p>",
            ]),
            ("Qëndrimi i dytë është aty ku janë paratë", [
                "<p>Kush ka qëndruar tashmë te ti është rezervimi më i lirë që "
                "do të marrësh ndonjëherë. E di rrugën, plazhin dhe kuzhinën, "
                "dhe nuk ka nevojë të bindet.</p>",
                "<p>Nëse e vetmja rrugë për t'u kthyer është shpallja ku të "
                "gjeti herën e parë, ai rezervim mban të njëjtën pjesë si i "
                "pari. Mysafiri është yti dhe prezantimin po ta shesin dy "
                "herë.</p>",
            ]),
            ("Çfarë ndërtojmë për një vend të tillë", [
                "<p>Te <a href=\"/work/vila-flamuri/\">Vila Flamuri</a> "
                "kërkesa niset si mesazh WhatsApp, me datat, mysafirët dhe "
                "moshën e çdo fëmije tashmë të shkruara. Përgjigjet vetë "
                "familja.</p>",
                "<p>Asgjë nuk zihet vetvetiu. Një shtëpi me 15 apartamente "
                "përgjigjet më shpejt se sa do të qëndronte i vërtetë një "
                "sistem disponueshmërie, dhe një kalendar që gënjen një herë "
                "kushton më shumë se sa ka kursyer ndonjëherë.</p>",
                "<p>Faqet janë në gjuhët ku mysafirët kërkojnë vërtet, dhe "
                "faqja nuk i kërkon asgjë asnjë kompanie tjetër që të shfaqet: "
                "pa harta nga jashtë, pa widget rezervimi, pa skripte të "
                "huaja.</p>",
            ]),
            ("Çfarë do të thotë kjo përtej apartamenteve", [
                "<p>Çdo biznes që e merr klientin e parë nga një treg online e "
                "ka të njëjtën llogari për të bërë. Tregu e fiton prezantimin "
                "dhe pastaj paguhet për marrëdhënien.</p>",
                "<p>Faqja që ia vlen të ndërtohet është ajo që e merr "
                "marrëdhënien mbrapsht, dhe këtë e bën duke qenë më e lehtë "
                "për t'i shkruar se sa është shpallja për t'u rihapur.</p>",
            ]),
            ("Çfarë tjetër i duhet një pronari apartamentesh", [
                "<p>Një <a href=\"/prices/\">CRM i thjeshtë</a> me mysafirët e "
                "kaluar, i mbajtur nga ti e jo nga portali, që mesazhi për "
                "verën e ardhshme t'u shkojë drejt atyre që kanë qëndruar. Një "
                "<a href=\"/prices/\">asistent AI</a> në faqe që u përgjigjet "
                "pyetjeve për parkimin, rrugën për te plazhi dhe orarin e "
                "hyrjes, dhe pyetjet për rezervime ia kalon WhatsApp-it "
                "tënd.</p>",
                "<p><a href=\"/meta-ads/\">Meta ads</a> në fund të dimrit, kur "
                "shumë familje fillojnë të planifikojnë verën. <a "
                "href=\"/geo/\">Kërkimi me AI</a>, për mysafirin që i kërkon "
                "ChatGPT një apartament pranë plazhit në Durrës.</p>",
            ]),
        ],
        "payoff": "Na thuaj sa prej mysafirëve të sezonit të kaluar kishin "
                  "qenë më parë, dhe të themi sa të kushtoi portali për t'i "
                  "njohur",
        "faq": [
            ("A duhet t'i lë fare portalet?",
             "Jo, dhe pothuajse askush nuk duhet. Ata gjejnë ata që nuk kanë "
             "dëgjuar kurrë për fshatin tënd, punë që vetë nuk e bën dot. "
             "Çështja është të pushosh së paguari për mysafirët që ata nuk po "
             "i gjejnë më."),
            ("A më duhet disponueshmëria e drejtpërdrejtë në faqe?",
             "Zakonisht jo, dhe shpesh është më keq. Një vend i vogël i "
             "përgjigjet një mesazhi brenda pak minutash, dhe një kalendar që "
             "tregon të lirë një javë që ia ke premtuar dikujt të kushton "
             "mysafirin dhe emrin e mirë njëherësh."),
            ("A i besojnë mysafirët një faqeje që nuk e njohin?",
             "I besojnë asaj që mund ta kontrollojnë: fotografi të vërteta, "
             "një adresë të vërtetë në hartë, minutat në këmbë deri te plazhi "
             "të matura e jo të hamendësuara, dhe një njeri që përgjigjet. "
             "Ata i humb faqja e hollë me foto të blera."),
            ("Po pagesa?",
             "Këtu shumica e vendeve të vogla paguhen në mbërritje dhe e "
             "shkruajnë. Nëse do një kaparr, një transfertë bankare e shënuar "
             "në konfirmim mjafton për të nisur. Arka me kartë është punë më e "
             "madhe dhe rrallë është ajo që të ndan nga rezervimi."),
            ("Sa gjuhë më duhen?",
             "Ato ku kërkojnë mysafirët e tu, që rrallë janë vetëm e jotja. "
             "Shiko nga erdhi sezoni i kaluar para se të vendosësh, sepse një "
             "gjuhë që nuk të sjell asgjë kushton për t'u mbajtur sa një që të "
             "sjell."),
        ],
        "related": [("/web-design/", "Faqe interneti"),
                    ("/seo/", "SEO dhe kërkim lokal")],
    },

    # =================================================== INDUSTRY: PROPERTY ===
    {
        "slug": "estate-agency-website",
        "src": "e6beb33f",
        "date": "2026-10-07",
        "updated": "2026-10-07",
        "topic": "Faqe interneti",
        "work": "census-properties",
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Faqe për një agjenci imobiliare në Shqipëri",
        "h1": "Çdo agjenci tregon të njëjtat apartamente. Pothuajse asnjë nuk "
              "tregon letrat.",
        "summary": "Fotografitë dhe çmimi janë në çdo portal. Ajo që mungon "
                   "është nëse dokumentet janë në rregull.",
        "standfirst": "Një blerës këtu nuk ka mungesë shpalljesh. Ka mungesë "
                      "arsyeje për t'i besuar njërës prej tyre.",
        "description": "Faqja e një agjencie nuk fiton dot te shpalljet, se "
                       "portali i ka të gjitha. Mund të botojë çfarë është "
                       "kontrolluar, dhe çfarë jo.",
        "og_desc": "Portali i ka shpalljet. Nuk i ka dokumentet.",
        "image": ("census-properties-home.webp", 900, 453,
                  "Ballina e një faqeje agjencie imobiliare, me një fotografi "
                  "në perëndim të gjirit pas një titulli për prona në shitje "
                  "dhe me qira",
                  "Census Properties, censusproperties.com"),

        "body": [
            ("Përgjigjja e shkurtër", [
                "<p>Një portal nuk e mund dot te shpalljet. Mban çdo agjenci "
                "të qytetit, përfshirë tënden, dhe një blerës do të nisë "
                "gjithmonë prej andej.</p>",
                "<p>Ajo që një portal nuk e mban dot është çfarë ke verifikuar "
                "ti. Është e vetmja gjë në faqen tënde që askush tjetër nuk e "
                "kopjon dot brenda mesditës.</p>",
            ]),
            ("Portali zotëron kërkimin, jo besimin", [
                "<p>Një portal është filtër: dhoma, çmim, lagje. Rendit atë që "
                "ka dhe ndalet aty, sepse nuk është ai që përgjigjet për "
                "asnjërën.</p>",
                "<p>Pyetja e vërtetë e blerësit nis pas filtrit. Ka 8 "
                "apartamente të hapura në 8 skeda dhe asnjë mënyrë për të "
                "kuptuar se cila i qëndron një avokati.</p>",
            ]),
            ("Nga çfarë ka frikë vërtet një blerës", [
                "<p>Jo nga çmimi. Frika është të lësh kaparr për diçka pronësia "
                "e së cilës del e ndarë, ose lejet e së cilës nuk u dhanë "
                "kurrë, dhe të kalosh një vit duke e zbuluar.</p>",
                "<p>Çdo agjenci thotë se kontrollon. Ta thuash është falas, "
                "ndaj nuk peshon asgjë. Të shtypësh cilat dokumente u panë, "
                "dhe cilat mungojnë ende, kushton diçka, dhe pikërisht prandaj "
                "blerësi e beson.</p>",
            ]),
            ("Çfarë ndërtojmë për një agjenci", [
                "<p>Te <a href=\"/work/census-properties/\">Census Properties</a> "
                "çdo shpallje boton kontrollin e vet të dokumenteve: çfarë "
                "është verifikuar dhe çfarë jo. Boshllëqet lexohen po aq lehtë "
                "sa konfirmimet.</p>",
                "<p>Përreth saj rri një regjistër i lagjeve, secila me faqen e "
                "vet, sepse një blerës që nuk e njeh qytetin zgjedh një zonë "
                "para se të zgjedhë një apartament.</p>",
                "<p>Shpalljet i mban agjencia dhe jo ne, dhe çdo ndryshim "
                "mbetet i shënuar, kështu ka gjithmonë një përgjigje se kur "
                "lëvizi një çmim dhe kush e lëvizi.</p>",
            ]),
            ("Çfarë do të thotë kjo përtej pronave", [
                "<p>Çdo zanat klienti i të cilit ka frikë se mos e hedhin e ka "
                "të njëjtën hapësirë. Konkurrenti kërkon t'i besohet, dhe "
                "fiton faqja që boton atë gjë që besimit zakonisht i kërkohet "
                "ta zëvendësojë.</p>",
            ]),
        ],
        "payoff": "Na dërgo 3 shpalljet e tua më të reja dhe të themi çfarë "
                  "një blerës i kujdesshëm prapë nuk e merr vesh prej tyre",
        "faq": [
            ("A nuk do të më rrijë gjithmonë përpara portali?",
             "Për vetë apartamentin zakonisht po, dhe nuk është ajo beteja për "
             "t'u zgjedhur. Mund të jesh përgjigjja e parë për lagjen, për "
             "çfarë do të thotë një certifikatë, dhe për blerjen nga jashtë, "
             "ku shikon vërtet kush zgjedh një agjenci."),
            ("A është rrezik të botosh çfarë NUK është kontrolluar?",
             "Lexohet e kundërta. Një faqe që pranon një certifikatë që "
             "mungon është një faqe të cilës blerësi i beson për gjithçka "
             "tjetër, dhe shitësi mëson çfarë duhet të shkojë e të marrë. "
             "Alternativa është ta zbulosh te noteri."),
            ("Kush i mban shpalljet të përditësuara?",
             "Ti, nga paneli yt. Një agjenci që duhet të na dërgojë një "
             "ndryshim çmimi është një agjenci me çmime të vjetra, dhe një "
             "çmim i vjetër është e vetmja ankesë që blerësi ua përsërit të "
             "tjerëve."),
            ("A më duhet faqja në gjuhë të tjera?",
             "Nëse u shet atyre që blejnë nga jashtë, po. Janë ata që nuk "
             "kalojnë dot të shtunën, nuk lexojnë dot një certifikatë, dhe "
             "kanë më shumë nevojë që letrat të jenë të shkruara. Janë edhe "
             "ata të cilëve çmimi u peshon më pak."),
            ("Nga se varet kostoja e një pune të tillë?",
             "Sa shpallje, sa gjuhë, nëse i mban vetë, dhe nëse kërkimi për "
             "lagjet ekziston tashmë apo duhet bërë. Auditimi vjen i pari dhe "
             "nuk kushton asgjë."),
        ],
        "related": [("/web-design/", "Faqe interneti"),
                    ("/seo/", "SEO dhe kërkim lokal")],
    },
    {
        "slug": "taxis-and-transfers",
        "src": "463f0457",
        "ask": ("taksi", "Durrës"),
        "date": "2026-10-07",
        "updated": "2026-12-04",
        "topic": "Kërkim lokal",
        "work": None,
        "service": ("/seo/", "SEO dhe kërkim lokal"),

        "title": "Taksi dhe transferta nga aeroporti: rezervimet",
        "h1": "Makina zgjidhet para se të ulet avioni.",
        "summary": "Shumica e vizitorëve vijnë në Durrës nga aeroporti i Tiranës, 36 "
                   "km larg, dhe e zgjedhin makinën në telefon para se të ulen. "
                   "Taksia që tregon rrugën dhe çmimin merr rezervimin.",
        "standfirst": "Një kurs në rrugë fitohet te stacioni. Një transfertë "
                      "fitohet në telefon, shpesh në një vend tjetër, natën para.",
        "description": "Si merr rezervime një taksi ose shërbim transferte në "
                       "Durrës: kursi nga aeroporti, çmimi në faqe, profili në "
                       "hartë, WhatsApp dhe gjuha e vizitorit.",
        "og_desc": "Makina zgjidhet në telefon para se të ulet avioni, shpesh në "
                   "një gjuhë tjetër.",

        "body": [
            ("Përgjigjja e shkurtër", [
                "<p>Një taksi në Durrës ka 2 lloje klientësh. Vendasi i bie një "
                "numri që e njeh. Vizitori s'ka qenë kurrë këtu dhe e zgjedh makinën "
                "në telefon para se të ulet avioni.</p>",
                "<p>Një faqe interneti mund ta fitojë të dytin, dhe shumica e "
                "taksive ia lënë atë rezervim faqeve të transfertave.</p>",
            ]),
            ("Shumica zbresin në aeroportin e Tiranës", [
                "<p>Në vitin 2025 Shqipëria numëroi 12.466.038 hyrje të shtetasve të "
                "huaj, 6,6% më shumë se në 2024, sipas <a href=\"https://www.instat.gov.al/media/1oebcbaa/movements-of-citizens-in-albania-december-2025.pdf\" target=\"_blank\" rel=\"noopener\">INSTAT</a>. Po atë vit "
                "aeroporti i Tiranës pati 11,6 milionë pasagjerë, <a href=\"https://www.ansa.it/nuova_europa/en/news/countries/albania/2026/05/18/naitec-save-group-will-develop-an-it-system-for-tirana-airport_eb27e70b-0695-4632-9363-ebb949319f4e.html\" target=\"_blank\" rel=\"noopener\">siç raportoi ANSA</a>.</p>",
                "<p>Durrësi është 36 km nga terminali me rrugë, sipas <a href=\"https://www.openstreetmap.org/directions?engine=fossgis_osrm_car&amp;route=41.4147%2C19.7206%3B41.3231%2C19.4565\" target=\"_blank\" rel=\"noopener\">rrugës në OpenStreetMap</a>. "
                "Pothuajse çdo pushim në atë bregdet nis me këtë udhëtim.</p>",
            ]),
            ("Vendos në faqe çmimin e kursit nga aeroporti", [
                "<p>Shqetësimi i parë në një vend të ri është tarifa. Një faqe "
                "transfertash e jep aeroport-Durrës nga 61 euro për 4 pasagjerë, te "
                "<a href=\"https://jamtransfer.com/taxi-transfers-from-tirana+airport-to-durres\" target=\"_blank\" rel=\"noopener\">JamTransfer</a>, dhe çmimi është gjëja e parë që shihet.</p>",
                "<p>Një taksi që shkruan çmimin e vet për atë kurs i përgjigjet të "
                "njëjtit shqetësim, dhe rezervimi të vjen drejtpërdrejt, pa një "
                "portal në mes.</p>",
            ]),
            ("Lëre profilin në hartë të bëjë punën e centralit", [
                "<p>Kush është te dalja e mbërritjeve, ose para një hoteli në "
                "mesnatë, kërkon taksi dhe zgjedh nga harta. Vendos kategorinë "
                "shërbim taksie, oraret kur përgjigjesh vërtet, një telefon dhe një "
                "numër WhatsApp, dhe foto të makinave, jo të një logoje.</p>",
                "<p>Kërko vlerësime pas kurseve të gjata. Një vlerësim që thotë "
                "aeroport-Golem në 40 minuta është ai që lexon vizitori i radhës.</p>",
            ]),
            ("Përgjigju në gjuhën në të cilën planifikojnë", [
                "<p>Në tabelën e INSTAT, 95% e hyrjeve të huaja të 2025 erdhën nga "
                "Evropa, dhe 3 në 4 prej tyre nga Evropa Jugore.</p>",
                "<p>Ndaj faqja e kursit nga aeroporti do çmimin dhe një lidhje "
                "WhatsApp në gjuhët ku këta vizitorë planifikojnë, italisht dhe "
                "anglisht së pari, pranë shqipes.</p>",
            ]),
            ("Aplikacionet marrin kurset në qytet, jo rezervimet nga jashtë", [
                "<p>Uber nuk punon në Shqipëri. Kurset në qytet i marrin aplikacione "
                "vendase si Speed Taxi, <a href=\"https://albaniatourguide.com/can-i-use-uber-in-albania-taxi-apps-taxi-prices-transportation/\" target=\"_blank\" rel=\"noopener\">shpjegon një udhëzues udhëtimi</a>.</p>",
                "<p>Një familje në Milano që rregullon një makinë për një ulje në "
                "23:40 bën një kërkim tjetër. Do një emër, një çmim dhe një "
                "përgjigje para se të hipë, dhe ai rezervim është ende i hapur për "
                "një taksi me faqe.</p>",
            ]),
            ("Çfarë tjetër i duhet një shërbimi transferte", [
                "<p><a href=\"/geo/\">Kërkimi me AI</a>, sepse një vizitor mund "
                "ta pyesë ChatGPT si të shkojë nga aeroporti i Tiranës në "
                "Durrës dhe të marrë emrin e parë që i jep. <a "
                "href=\"/meta-ads/\">Meta ads</a> në Itali në pranverë, kur "
                "rezervohen fluturimet e verës.</p>",
                "<p>Një <a href=\"/prices/\">automatizim</a> që e kthen çdo "
                "kërkesë rezervimi në një takim në kalendar me numrin e "
                "fluturimit, që asnjë ulje të mos humbasë. Një <a "
                "href=\"/prices/\">logo</a> për derën e makinës dhe tabelën që "
                "ngrihet te mbërritjet.</p>",
            ]),
        ],
        "payoff": "Na dërgo 3 kurset që bën më shpesh dhe sa merr për secilin, "
                  "dhe të tregojmë kush po i merr ato rezervime tani.",
        "faq": [
            ("Më duhet faqe interneti nëse jam në një aplikacion taksie?",
             "Aplikacioni të sjell kurse në qytet me çmimin e vet. Një faqe është "
             "vendi ku një vizitor të gjen para se të mbërrijë dhe të rezervon "
             "drejtpërdrejt, dhe një aplikacion s'ka vend për çmimin tënd nga "
             "aeroporti apo për gjuhët e tua."),
            ("A duhet t'i tregoj çmimet?",
             "Për kurset fikse po: aeroporti, porti dhe qytetet e bregdetit. Për "
             "kurset në qytet, shpjego si llogaritet tarifa. Kush sheh një çmim "
             "mund të rezervojë, dhe kush duhet të pyesë shpesh pyet dikë tjetër."),
            ("WhatsApp apo numër telefoni?",
             "Të dyja, me WhatsApp-in të parin për vizitorët. Të telefonosh një "
             "numër shqiptar nga jashtë kushton, dhe një mesazh me numrin e "
             "fluturimit dhe hotelin është pikërisht si duket një rezervim "
             "transferte."),
            ("Si marr vlerësime që ndihmojnë?",
             "Kërkoji menjëherë pas kurseve të gjata, me një lidhje të dërguar në "
             "WhatsApp sa udhëtimi është i freskët. Një vlerësim që përmend rrugën "
             "bën më shumë se 5 yje pa fjalë."),
            ("Çfarë e përcakton çmimin?",
             "Sa kurse rendit dhe sa gjuhë. Ta bësh të gjendet një taksi për kursin "
             "nga aeroporti është punë e vogël."),
        ],
        "related": [("/seo/", "SEO dhe kërkim lokal"),
                    ("/web-design/", "Faqe interneti")],
    },
    {
        "slug": "what-a-small-business-logo-has-to-do",
        "src": "b3244bba",
        "date": "2026-10-31",
        "updated": "2026-10-31",
        "topic": "Faqe interneti",
        "work": "vila-flamuri",
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Çfarë duhet të bëjë logoja e një biznesi të vogël",
        "h1": "Një logo duhet të funksionojë në 16 piksel para se të funksionojë në një tabelë.",
        "summary": "Prova e parë për një logo është më e vogla: skeda e shfletuesit.",
        "standfirst": "Pothuajse kudo ku shfaqet logoja e një biznesi të vogël, hapësira është "
                      "e vogël, e mbushur ose me një ngjyrë. Ne vizatojmë së pari për ato vende.",
        "description": "Çfarë duhet të durojë logoja e një biznesi të vogël, nga ikona 16 px e "
                       "shfletuesit te profili në hartë, dhe cilët skedarë të marrësh, me tri "
                       "logo që kemi vizatuar në Shqipëri.",
        "og_desc": "Vendi më i vogël ku shfaqet një logo është ai që e gjykon.",

        "body": [
            ("Ku shfaqet vërtet një logo", [
                "<p>Para se të dalë në një tabelë, logoja e një biznesi të vogël jeton pothuajse "
                "gjithmonë e vogël: skeda e shfletuesit, fotoja e rrumbullakët e profilit në "
                "Google Maps, cepi i një bisede në WhatsApp, koka e faqes në telefon.</p>",
                "<p>Prandaj vizatojmë së pari përmasat e vogla dhe pastaj zmadhojmë, kurrë "
                "anasjelltas. Një shenjë që funksionon vetëm në përmasa të mëdha është fotoja e "
                "një logoje.</p>",
            ]),
            ("Tri logo që i kemi vizatuar ne", [
                "<p>Për <a href=\"/work/vila-flamuri/\">Vila Flamurin</a>, një shtëpi familjare "
                "me apartamente në Golem, shenja është një çati mbi V-në dhe një shtizë flamuri "
                "që del nga F-ja. Ikona e shfletuesit heq çatinë dhe dallgët, sepse në 16 px "
                "kthehen në zhurmë.</p>",
                "<p>Për <a href=\"/work/census-properties/\">Census Properties</a>, një agjenci "
                "imobiliare në Durrës, është një logo tipografike: emri me kapitale të "
                "rralluara mbi një vijë të hollë, me qytetin në njërin skaj.</p>",
                "<p>Për <a href=\"/work/iglisi-watch/\">Iglisi Watch</a>, një dyqan orësh në "
                "Durrës, janë dy fjalë me kapitale serif dhe një romb i artë mes tyre, të "
                "vizatuara që të qëndrojnë të bardha mbi një kokë faqeje të errët.</p>",
            ]),
            ("Çfarë duhet të durojë logoja", [
                "<p>Një ngjyrë e vetme. Një vulë, një faturë e shtypur bardhezi, një gdhendje "
                "në banak: një logo që ka nevojë për gradientin e saj që të njihet dështon në "
                "të 3.</p>",
                "<p>Një prerje katrore. Profilet në hartë dhe në rrjetet sociale e presin "
                "imazhin në rreth ose në katror, ndaj një logo tipografike e gjatë ka nevojë "
                "për një shenjë të shkurtër pranë saj.</p>",
                "<p>Largësia. Një tabelë lexohet nga ana tjetër e rrugës, dhe aty fitojnë pak "
                "forma të trasha mbi detajet e holla.</p>",
            ]),
            ("Cilët skedarë duhet të kesh në fund", [
                "<p>Një origjinal vektorial, në SVG ose PDF, që çdo shtypshkronjë ose punishte "
                "tabelash mund ta zmadhojë. Një version me një ngjyrë, në të zezë dhe në të "
                "bardhë. Shenja e shkurtër më vete, për ikonën dhe foton e profilit. Ikonat e "
                "shfletuesit dhe një imazh për ndarjen e lidhjeve.</p>",
                "<p>Të gjitha janë të tuat, siç duhet të jetë edhe <a href=\"/blog/who-owns-your-website/\">"
                "faqja jote</a>. Një logo që duhet t'i kërkosh një grafisti ta eksportojë është "
                "një logo me qira.</p>",
            ]),
        ],
        "payoff": "Na dërgo logon që ke tani, ose një foto të tabelës sate, dhe të themi cilat "
                  "nga këto prova i kalon tashmë.",
        "related": [("/web-design/", "Faqe interneti"), ("/seo/", "SEO dhe kërkim lokal"),
                    ("/prices/", "Çmimet e 2027")],
    },
    {
        "slug": "a-product-catalogue-before-print",
        "src": "8479c382",
        "date": "2026-10-31",
        "updated": "2026-10-31",
        "topic": "Faqe interneti",
        "work": None,
        "service": ("/web-design/", "Faqe interneti"),

        "title": "Çfarë i duhet një katalogu produktesh para shtypjes",
        "h1": "Një katalog produktesh është një listë kodesh para se të jetë dizajn.",
        "summary": "Shumica e problemeve të një katalogu nisin te lista e produkteve, shumë "
                   "përpara se dikush të nisë faqosjen.",
        "standfirst": "Një katalog shtypet që të mbahet një vit. Duhet të jetë i saktë ditën që "
                      "shtypet, dhe ende i dobishëm kur çmimet lëvizin.",
        "description": "Çfarë i duhet një katalogu produktesh para shtypjes: një rresht për çdo "
                       "kod, çmimet veçmas, një skedar për shtyp dhe një PDF i lehtë, dhe një "
                       "listë e përbashkët me faqen.",
        "og_desc": "Një katalog është një listë kodesh para se të jetë dizajn.",

        "body": [
            ("Nis nga lista e produkteve", [
                "<p>Çdo produkt ka vetëm një rresht dhe një kod, dhe kodi është ai që klienti "
                "ta lexon në telefon. Dy produkte me të njëjtin kod, ose një produkt me dy "
                "kode, është gabimi që lexuesi e gjen i pari.</p>",
                "<p>E kontrollojmë listën para se të faqosim qoftë edhe një faqe: emrat, "
                "përmasat, paketimet, fotot që ekzistojnë dhe ato që mungojnë ende.</p>",
            ]),
            ("Mbaji çmimet jashtë katalogut", [
                "<p>Një katalog shtypet që të zgjasë, çmimet jo. Vendosi në një listë çmimesh "
                "më vete, me datë, që një çmim i ri të thotë një fletë të re dhe jo "
                "ristampimin e të gjitha faqeve.</p>",
            ]),
            ("Përgatit dy skedarë, jo një", [
                "<p>Shtypshkronja ka nevojë për një skedar me rezolucion të plotë dhe me "
                "tejkalim, sipas specifikimeve të saj, që i kërkojmë para se të faqosim faqen "
                "e parë.</p>",
                "<p>Klientët kanë nevojë për një PDF më të lehtë, që hapet në telefon. Gmail "
                "refuzon bashkëngjitjet mbi <a href=\"https://support.google.com/mail/answer/6584\" "
                "target=\"_blank\" rel=\"noopener\">25 MB</a>, ndaj kopja që dërgon me email "
                "duhet të qëndrojë nën këtë kufi, ose të shkojë si lidhje.</p>",
            ]),
            ("Lëri faqen dhe katalogun të përdorin një listë të vetme", [
                "<p>Të shkruar dy herë, katalogu dhe <a href=\"/web-design/\">faqja</a> nuk "
                "përputhen më brenda një stine. Një listë e vetme që i ushqen të dyja, ashtu si "
                "<a href=\"/systems/\">software-i ynë me porosi</a> mban në përputhje magazinën "
                "dhe faqen e një dyqani, bën që një korrigjim i bërë një herë të shfaqet "
                "kudo.</p>",
            ]),
            ("Çfarë bëjmë ne dhe çfarë bën shtypshkronja", [
                "<p>E faqosim katalogun dhe dorëzojmë skedarët gati për shtyp, në shqip, "
                "anglisht ose italisht. Letra, shtypja dhe lidhja mbeten te shtypshkronja jote, "
                "që i njeh makineritë e saj më mirë se ne.</p>",
            ]),
        ],
        "payoff": "Na dërgo listën e produkteve siç është sot, edhe një fletë llogaritëse, dhe "
                  "të themi çfarë i duhet para se të bëhet katalog.",
        "related": [("/web-design/", "Faqe interneti"), ("/systems/", "Software me porosi"),
                    ("/prices/", "Çmimet e 2027")],
    },
    {
        "slug": "abap-code-after-sap-ecc",
        "src": "0c812e32",
        "date": "2026-12-04",
        "updated": "2026-12-04",
        "topic": "Software me porosi",
        "work": None,
        "service": ("/systems/", "Software me porosi"),

        "title": "Çfarë ndodh me kodin tënd ABAP pas SAP ECC",
        "h1": "Kodi yt ABAP i personalizuar duhet të jetë gati për S/4HANA para se të mbarojë mbështetja e ECC në 2027.",
        "summary": "Data e 2027, çfarë prishet në kodin e personalizuar gjatë një konvertimi, dhe si e vlerësojmë punën në orë.",
        "standfirst": "Mirëmbajtja kryesore e SAP ECC mbaron më 31 dhjetor 2027. Në shumicën e konvertimeve kodi i personalizuar është pjesa që merr më shumë kohë.",
        "description": "Mirëmbajtja kryesore e SAP ECC mbaron në 2027. Çfarë ndodh me kodin ABAP të personalizuar në kalimin te S/4HANA, çfarë duhet përshtatur dhe si vlerësohet puna.",
        "og_desc": "Çfarë ndodh me kodin ABAP të personalizuar kur ECC kalon te S/4HANA.",

        "body": [
            ("Datat e ECC janë të caktuara", [
                "<p>Për ECC 6 me enhancement package 6, 7 ose 8, mirëmbajtja kryesore e SAP mbaron më 31 dhjetor 2027. Mirëmbajtja e zgjatur deri në fund të 2030 është me zgjedhje dhe kushton më shumë. <a href=\"https://blogs.sap.com/2022/09/20/maintenance-timelines-for-sap-erp-6.0/\" target=\"_blank\" rel=\"noopener\">Kalendari i mirëmbajtjes i SAP</a> i jep të dyja.</p>",
            ]),
            ("Konvertimi e çon kodin, pastaj fillon puna", [
                "<p>Në një konvertim brownfield, Software Update Manager i SAP e çon çdo program të personalizuar në sistemin e ri ashtu siç është. Përshtatja vjen pas, dhe është punë ABAP.</p>",
                "<p><a href=\"https://help.sap.com/doc/9dcbc5e47ba54a5cbb509afaa49dd5a1/2022.001/en-US/CustomCodeMigration_EndtoEnd.pdf\" target=\"_blank\" rel=\"noopener\">Udhëzuesi i SAP për migrimin e kodit të personalizuar</a> përshkruan tre hapa: vendos çfarë mbahet, kontrolloje kundrejt S/4HANA, pastaj përshtate.</p>",
            ]),
            ("Çfarë duhet përshtatur zakonisht", [
                "<p>S/4HANA ndryshoi pjesë të modelit të të dhënave që kodi i personalizuar i lexon drejtpërdrejt. Klientët dhe furnitorët bëhen business partner, dokumentet e materialeve kalojnë në një tabelë të vetme, MATDOC, dhe dokumentet kontabël në librin universal, ACDOCA.</p>",
                "<p>Numri i materialit u zgjat në 40 karaktere, ndaj kodi që e pret ose e krahason në 18 duhet parë. SAP mban pamje përputhshmërie për shumë nga tabelat e vjetra, ndaj pjesa më e madhe e kodit vazhdon të punojë. Kontrollet e gatishmërisë për S/4HANA në ATC tregojnë ku nuk punon.</p>",
            ]),
            ("Hiq atë që nuk e përdor askush", [
                "<p>Një sistem që punon prej vitesh mban programe që askush nuk i ka nisur prej kohësh. Të dhënat e përdorimit nga ABAP call monitor tregojnë cilat janë, dhe çdo program i hequr para konvertimit është një më pak për t'u përshtatur dhe testuar.</p>",
            ]),
            ("Si e vlerësojmë punën", [
                "<p>Kryejmë kontrollet e gatishmërisë mbi kodin tënd, i rendisim gjetjet sipas asaj që prekin, dhe japim vlerësimin në orë para se të nisë puna. Puna bëhet në distancë me 20 € në orë, nga zhvilluesi i përshkruar në <a href=\"/sap/\">faqen tonë për SAP</a>.</p>",
            ]),
        ],
        "payoff": "Na thuaj versionin tënd të ECC dhe afërsisht sa programe të personalizuara përdor, dhe të themi si do të bëheshin kontrollet në sistemin tënd.",
        "related": [("/sap/", "Zhvillim SAP"), ("/systems/", "Software me porosi"), ("/prices/", "Çmimet e 2027")],
    },
    # ============================================================ KËRKIME ===
    {
        "slug": "lombard-small-business-websites-2026",
        "src": "ef607b88",
        "date": "2026-11-22",
        "updated": "2026-11-22",
        "topic": "Kërkim lokal",
        "work": None,
        "service": ("/seo/", "SEO dhe kërkim lokal"),

        "title": "50 faqe interneti biznesesh të vogla në Lombardi",
        "h1": "Si paraqiten në internet bizneset e vogla të Lombardisë",
        "summary": f"Matëm faqet e internetit të {S.SITES} bizneseve të vogla që PagineGialle i "
                   f"rendit të parat në 6 qytete të Lombardisë. {S.n('Email authentication', 'full')} "
                   "prej tyre ka autentikim të plotë të email-it.",
        "standfirst": "6 qytete, 8 profesione dhe një raund matjesh më 1 dhe 2 nëntor 2026. "
                      "Botojmë vetëm totale dhe nuk përmendim asnjë biznes.",
        "description": f"{S.SITES} faqe interneti biznesesh të vogla në 6 qytete të Lombardisë, "
                       "të matura në nëntor 2026: HTTPS, shpejtësia, siguria, autentikimi i "
                       "email-it dhe bazat e faqeve.",
        "og_desc": f"{S.SITES} faqe interneti biznesesh të vogla në Lombardi, të matura në nëntor "
                   "2026.",

        "body": [
            ("Çfarë matëm dhe mbi kë", [
                "<p>Morëm bizneset që PagineGialle i rendit të parat në Milano, Brescia, "
                "Bergamo, Como, Varese dhe Pavia, në 8 profesione: parukierë, restorante, "
                "dentistë, hidraulikë ngrohjeje, servise makinash, agjenci imobiliare, "
                "argjendari dhe ndërtues. Listat i lexuam më 1 nëntor 2026 në Tuttocittà, që "
                "shfaq të njëjtat regjistrime.</p>",
                "<p>PagineGialle shfaq të parët reklamuesit që paguajnë. Pra, kjo është një "
                "mostër biznesesh të vogla që i paguajnë PagineGialle për t'u shfaqur të parat, "
                "jo e të gjitha bizneseve të vogla në Lombardi.</p>",
                f"<p>Minafy, motori ynë i auditimit, i mati të {S.SITES} faqet e internetit në "
                f"një raund të vetëm më 1 dhe 2 nëntor. Çdo shifër këtu është një numërim nga "
                f"ato {S.SITES}, ose nga faqet që një kontroll mundi t'i lexonte, dhe "
                f"<a href=\"{S.CSV_HREF}\">fleta llogaritëse</a> i mban të gjitha.</p>",
            ]),
            ("Te email-i ngecin pothuajse të gjithë", [
                "<p>Autentikimi i email-it janë 3 regjistrime në cilësimet e domenit, SPF, DKIM "
                "dhe DMARC, me të cilat serveri që merr postën kontrollon se një mesazh me "
                "adresën e biznesit vjen vërtet prej tij. Pa to, kushdo mund të dërgojë email "
                "që duket si i biznesit.</p>",
                f"<p>{S.n('Email authentication', 'full')} faqe interneti nga "
                f"{S.n('Email authentication', 'assessed')} e ka të plotë: një regjistrim SPF, "
                "DMARC të vendosur në quarantine ose reject e jo vetëm në monitorim, dhe një "
                f"çelës DKIM nëse kontrolli gjeti një. {S.n('Email authentication', 'partial')} "
                f"kanë një pjesë dhe {S.n('Email authentication', 'zero')} nuk kanë asnjë nga "
                "të 3-t.</p>",
            ]),
            ("HTTPS-ja është pothuajse kudo dhe header-at e sigurisë jo", [
                f"<p>{S.n('Valid TLS certificate', 'full')} faqe interneti nga "
                f"{S.n('Valid TLS certificate', 'assessed')} kanë certifikatë HTTPS të vlefshme "
                f"dhe {S.n('Valid TLS certificate', 'zero')} nuk përdorin fare HTTPS. Nga "
                f"{S.n('HTTP→HTTPS redirect', 'assessed')} ku mundëm ta provonim, "
                f"{S.n('HTTP→HTTPS redirect', 'full')} e çojnë te https:// atë që shkruan "
                "http://.</p>",
                "<p>Header-at e sigurisë janë udhëzime që serveri dërgon me çdo faqe, për t'i "
                "thënë shfletuesit çfarë mund të ngarkojë dhe kur të refuzojë. Minafy kërkon 6 "
                f"prej tyre: {S.n('Security headers', 'full')} faqe interneti nga "
                f"{S.n('Security headers', 'assessed')} i dërgojnë të 6-t dhe "
                f"{S.n('Security headers', 'zero')} asnjë.</p>",
            ]),
            ("Pikët në telefon janë një matje e vetme", [
                "<p>Lighthouse, mjeti i Google, i jep një faqeje pikë nga 0 në 100 në një "
                f"telefon të simuluar. {S.n('Mobile performance', 'lighthouse_0_49')} faqe "
                f"interneti morën nga 0 në 49, {S.n('Mobile performance', 'lighthouse_50_89')} "
                f"nga 50 në 89 dhe {S.n('Mobile performance', 'lighthouse_90_100')} nga 90 në "
                f"100. Për {S.n('Mobile performance', 'lighthouse_not_assessed')} nuk ktheu "
                "pikë.</p>",
                "<p>Është një matje laboratori për faqe interneti, dhe pikët ndryshojnë nga një "
                "matje te tjetra, prandaj brezat thonë më shumë se një numër i vetëm.</p>",
                S.bands("Pikët e Lighthouse në një telefon të simuluar, një matje për faqe "
                        "interneti",
                        ["Pikët", "Faqe interneti"],
                        ["nga 0 në 49", "nga 50 në 89", "nga 90 në 100", "Pa pikë"]),
                "<p>Google publikon shpejtësinë e matur te vizitorët realë vetëm për faqet që "
                "kanë mjaftueshëm prej tyre. Këto të dhëna i kishte për "
                f"{S.n('Core Web Vitals (field)', 'assessed')} nga {S.SITES}, dhe "
                f"{S.n('Core Web Vitals (field)', 'full')} prej tyre ishin të shpejta në çdo "
                "matje.</p>",
            ]),
            ("Shumica kanë bazat dhe pak i kanë të gjitha", [
                f"<p>{S.n('Title coverage', 'full')} faqe interneti kanë titull në çdo faqe që "
                f"lexuam, dhe {S.n('Unique titles', 'full')} nuk kanë 2 faqe me të njëjtin "
                "titull. Meta description, rreshti nën titull në rezultatet e kërkimit, është "
                f"në çdo faqe të {S.n('Meta descriptions', 'full')} faqeve të internetit dhe "
                f"në asnjë faqe të {S.n('Meta descriptions', 'zero')} të tjerave.</p>",
                "<p>Teksti alternativ, që i përshkruan një figurë atij që nuk e sheh, është në "
                f"çdo figurë të {S.n('Image alt text', 'full')} faqeve të internetit. Në 4 "
                f"faqet që ngarkoi kontrolli i aksesueshmërisë, "
                f"{S.n('Accessibility violations', 'assessed') - S.n('Accessibility violations', 'full')} "
                f"faqe interneti nga {S.n('Accessibility violations', 'assessed')} kishin të paktën "
                "një problem të rëndësisë mesatare ose më të madhe.</p>",
            ]),
            ("Çfarë lexojnë motorët e kërkimit dhe asistentët", [
                f"<p>{S.n('Structured data', 'full')} nga {S.SITES} kanë të dhëna të "
                "strukturuara, kod që u thotë motorëve të kërkimit dhe asistentëve AI se "
                f"çfarë është një faqe. Nga {S.n('Business entity schema', 'assessed')} ku "
                f"mund të lexoheshin, {S.n('Business entity schema', 'full')} përshkruajnë "
                "vetë biznesin.</p>",
                f"<p>{S.n('sameAs entity links', 'full')} faqe interneti i lidh këto të dhëna me "
                "4 ose më shumë profile të saj diku tjetër, lidhjet që i tregojnë një makine "
                "cili profil në Google dhe cilat faqe sociale janë i njëjti biznes. "
                f"{S.n('sameAs entity links', 'zero')} nuk lidhin asnjë.</p>",
                f"<p>{S.n('Prices in crawlable HTML', 'full')} faqe interneti shfaqin një çmim "
                "me simbolin e monedhës në 6.000 karakteret e para të tekstit të një faqeje, "
                f"aty ku lexon kontrolli. Asnjë nga {S.n('AI crawler access', 'assessed')} "
                "faqet e internetit nuk përjashton në robots.txt GPTBot, ClaudeBot, "
                "PerplexityBot ose 3 crawler-at e tjerë që përmend kontrolli.</p>",
            ]),
            ("Çdo numërim hyn në një tabelë", [
                S.table(f"{len(S.PUBLISHED) - 1} kontrolle në {S.SITES} faqe interneti: sa e "
                        "kaluan secilin kontroll plotësisht, pjesërisht ose aspak, dhe për sa "
                        "nuk mori lexim.",
                        ["Kontrolli", "Plotësisht", "Pjesërisht", "Aspak", "Pa vlerësuar"], [
                    ("Siguria dhe email-i", [
                        ("Valid TLS certificate", "Certifikatë HTTPS e vlefshme"),
                        ("HTTP→HTTPS redirect", "http:// kalon te https://"),
                        ("Security headers", "Të 6 header-at e sigurisë"),
                        ("Email authentication", "Autentikim i plotë i email-it"),
                    ]),
                    ("Shpejtësia", [
                        ("Desktop performance", "Shpejtësia në kompjuter: 100 nga 100"),
                        ("Core Web Vitals (field)",
                         "Shpejtësia te vizitorët realë: gjithçka e shpejtë"),
                        ("Compression", "Faqja kryesore dërgohet e ngjeshur"),
                    ]),
                    ("Çdo faqe", [
                        ("Title coverage", "Titull në çdo faqe"),
                        ("Unique titles", "Asnjë titull i përsëritur"),
                        ("Meta descriptions", "Meta description në çdo faqe"),
                        ("H1 coverage", "Titull H1 në çdo faqe"),
                        ("Image alt text", "Tekst alternativ në çdo figurë"),
                        ("Content depth", "Asnjë faqe nën 300 fjalë"),
                        ("Broken links", "Asnjë lidhje e prishur"),
                        ("Mobile viewport meta", "Etiketë viewport në çdo faqe"),
                        ("Accessibility violations",
                         "Asnjë problem aksesueshmërie përtej të lehtit"),
                    ]),
                    ("Çfarë lexojnë makinat", [
                        ("Structured data", "Të dhëna të strukturuara të çdo lloji"),
                        ("Business entity schema", "Të dhëna Organization ose LocalBusiness"),
                        ("LocalBusiness schema", "Të dhëna LocalBusiness"),
                        ("Required properties", "LocalBusiness: emri, adresa, URL"),
                        ("Recommended properties", "LocalBusiness: të 6 të rekomanduarat"),
                        ("sameAs entity links", "4 ose më shumë lidhje sameAs"),
                        ("Prices in crawlable HTML", "Çmim me simbolin e monedhës"),
                        ("City mentioned", "Qyteti i përmendur në faqe"),
                        ("AI crawler access", "Asnjë crawler AI i përjashtuar nga robots.txt"),
                    ]),
                ]),
                "<p>Versioni i Minafy që u përdor, rubrika 8 në commit-in 56cc3f9, 3 lexime "
                "bosh i vlerësoi me 0, dhe tabela i numëron ato faqe si të pavlerësuara. "
                "Kështu 3 numërime ndryshojnë nga ato të Minafy: vuri "
                f"{S.n('Mobile performance', 'minafy_lighthouse_0_49')} faqe interneti në "
                f"brezin më të ulët në telefon, {S.n('Desktop performance', 'minafy_zero')} në "
                f"zero për shpejtësinë në kompjuter dhe {S.n('HTTP→HTTPS redirect', 'minafy_zero')} "
                f"pa ridrejtim. Një nga {S.n('Image alt text', 'zero')} faqet pa tekst "
                "alternativ nuk kishte figura në faqet e lexuara, dhe Minafy e numëron si "
                "0.</p>",
            ]),
            ("Si u morën numrat", [
                "<p>Për çdo faqe interneti, Minafy ngarkoi deri në 12 faqe në një shfletues "
                "kompjuteri, me 0,8 sekonda midis tyre, pastaj 6 në madhësi telefoni për pamjet "
                "dhe 4 për kontrollin e aksesueshmërisë. Robots.txt, i lexuar si rregullat për "
                "të gjithë crawler-at, vendosi cilat 12 faqe të lexonte. Për 2 faqe interneti, "
                "crawler-i lexoi vetëm faqen kryesore.</p>",
                "<p>Kontrolloi gjithashtu deri në 150 lidhje të brendshme dhe 30 të jashtme për "
                "faqe interneti, duke kërkuar vetëm header-at aty ku mundi, dhe bëri disa "
                "kërkesa të veçanta: faqen kryesore, robots.txt, sitemap-in, llms.txt, "
                "header-at dhe adresën http://. Këto nuk e konsultuan robots.txt. Çdo kërkesë "
                "mbante një user agent të Chrome që mbaron me Minafy-study dhe adresën "
                "tonë, dhe Lighthouse i Google ngarkoi çdo faqe kryesore 2 herë për pikët e "
                "shpejtësisë.</p>",
                "<p>Çdo kontroll i jep një faqeje interneti të gjitha pikët, një pjesë ose "
                "asnjë, dhe tabela numëron faqet në secilin rast. Një kontroll që nuk mori "
                "lexim llogaritet si i pavlerësuar, kurrë si dështim. 6 header-at e sigurisë "
                "janë Strict-Transport-Security, Content-Security-Policy, X-Frame-Options, "
                "X-Content-Type-Options, Referrer-Policy dhe Permissions-Policy.</p>",
                "<p>Studimi nuk jep shifra për qytet ose për profesion: me 8 ose 9 faqe "
                "interneti për qytet dhe 6 ose 7 për profesion, grupet janë shumë të vogla për "
                f"t'u krahasuar. Nga {S.CSV_ROWS} leximet në fletën llogaritëse, "
                f"{S.counted('ai-judged')} janë gjykim i një modeli, "
                f"{S.counted('retired-tactic')} janë taktika që nuk i trajtojmë më si leva, "
                f"{S.counted('search-visibility')} varen nga rezultatet e kërkimit të ditës dhe "
                f"{S.counted('instrument-not-valid-here')} mjeti nuk i lexon mirë në faqet "
                "italiane, prandaj asnjë prej tyre nuk botohet si shifër.</p>",
            ]),
        ],
        "payoff": "Na dërgo adresën dhe të themi cilat nga këto kontrolle i kalon faqja jote, "
                  "me të njëjtat terma.",
        "related": [("/seo/", "SEO dhe kërkim lokal"), ("/audit/", "Një auditim falas")],
    },
]

# /blog/, the index over those records. The soft wraps are placed for this text
# and not copied from the English.
BLOG_INDEX = {
    "src": "f4e4a9e8",
    # "Shkrime" is what chrome_sq.NAV[2] and CRUMB_WRITING already call this
    # section, so the tab, the crumb and the nav say one word.
    "title": "Blog",
    "group_trade": "Gjej zanatin tënd",
    "group_work": "Shih çfarë kemi ndërtuar",
    # -- the filter bar -----------------------------------------------------
    # The five service pills are NOT here: they come from
    # chrome_sq.FOOT_LABELS[0], so the blog and the footer name a service
    # identically.
    "filter_label": "Filtro sipas temës",
    "filter_all": "Të gjitha",
    # "zanati yt" reuses group_trade's word two lines above: zanat is what a
    # tradesman calls his trade, and switching to "sektor" mid-page would make
    # them read as two different things.
    "filter_trade": "Zanati yt",
    "search_placeholder": "Kërko në artikuj",
    "search_hint": "Filtron listën ndërsa shkruan.",
    "search_empty": "Asgjë nuk përputhet. Pastro kërkimin, ose zgjidh një temë më lart.",
    "description": "Çfarë kemi mësuar duke bërë kërkim, kërkim me AI dhe "
                   "software me porosi për biznese të vogla në Durrës, "
                   "shkruar që ta kontrollosh vetë.",
    "og_desc": "Kërkim, kërkim me AI dhe software, shkruar që ta kontrollosh "
               "vetë.",
    "h1": "Shkruar që ta kontrollosh vetë.",
    "standfirst": "Çdo shkrim këtu përmend një biznes, një numër ose" + NL +
                  "një gabim që bëmë. Nëse jo, nuk ia vlen koha jote.",
    "band_h": "Nis me auditimin falas.",
    "band_note": "Lexojmë faqen tënde dhe të kthejmë atë që do të rregullonim "
                 "të parën.",
}

# The ink band on every post, written once, as in English.
#
# The note is byte-identical to chrome_sq.ERR_BAND_NOTE, and that is the
# language rather than a copy-paste: the English pair differs only by "your"
# against "the", and Albanian's definite "adresën" already carries both. They
# stay 2 strings because they are 2 pages' bands, and the day either English
# line changes only one of them moves.
POST_BAND = {
    "src": "95e776cf",
    "h": "Do të dish cila prej tyre po të kushton?",
    "note": "Na dërgo adresën dhe të kthejmë një auditim.",
}
