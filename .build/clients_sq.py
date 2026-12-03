"""Client work, in Albanian. It mirrors clients.py record for record.

Three of these four are shops in Durrës, and their own sites are trilingual
with Albanian first. This page is read by the same customer those sites were
built for, and by the shopkeepers themselves, which is a shorter distance
between the copy and the people it describes than anywhere else on the site.

WHAT IS NOT COPY, and is byte-identical to clients.py: the 4 business names,
their domains, every filename and integer in `mark` and `plate`, and every
href in `services`. `slug` too. i18n.same_shape() checks the shape and
check_stamp() checks that the English has not moved under this file, but
neither of them can tell a translated filename from a translated sentence, so
the discipline is here rather than in the gate.

NUMBERS ARE REFORMATTED, NEVER RE-DERIVED, AND `stats` IS NOT REFORMATTED HERE
AT ALL. gen_cases.py runs that list through l10n.dec, which turns 82k into
82k and 8.8 into 8,8 on its own, so the figures in it stay in their English
form and this file owns only the labels. Writing 82k here as well gave the
number 2 owners and l10n.dec read the comma as a thousands separator, printing
82k on the Albanian page.

The figures inside `charts` are prose: they sit mid-sentence, where l10n.dec
cannot go without turning a full stop into a comma, so those are moved by hand.
Only Iglisi has published figures, they come from the client's own Search
Console with permission, and the two weak ones stay weak: position 8,8 is not
rounded to 9 and a 1,1% click rate is not described as anything other than 1,1%.
The other 3 clients have no numbers on purpose, and the Albanian must not
invent the impression of one.

Register is ti. The imperatives are singular: Kërko, Shto. There is no plural
of politeness anywhere in the file.

Every ë and ç is a real character and this file is UTF-8. None of them is ever
written as an HTML entity: the neighbouring watch.al carries both forms across
151 files and calls it its worst remaining legacy. Apostrophes are ASCII and
there are no em-dashes.
"""

NL = chr(10)

CLIENTS = [
    {
        "slug": "iglisi-watch",
        "src": "0aa78cde",
        "ask": ("riparim orësh", "Durrës"),
        # Not copy: the file and its 2 dimensions.
        "mark": [("iglisi-watch.png", 195, 22)],
        "name": "Iglisi Watch",
        # glossary.BANNED fails on "Durres" and on "Shqiperi". Both keep the ë.
        "where": "Durrës, Shqipëri",
        "trade": "Shitje dhe riparim orësh",
        "site": "watch.al",
        "title": "Faqe për orëndreqës, Durrës",
        # The window is the English one, 2 June to 30 August 2026. Every 900 on
        # the site carries it, because the shop's traffic fell from September.
        "description": "Një dyqan orësh familjar në Durrës pa asnjë faqe "
                       "interneti. Nga 2 qershori deri më 30 gusht 2026 Google i "
                       "dërgoi 900 klikime, nga zero.",
        "og_desc": "Nga asnjë faqe interneti te 900 klikime, nga qershori në "
                   "gusht 2026.",
        "summary": "Në maj asnjë faqe interneti. Nga 2 qershori deri më 30 gusht "
                   "2026, 900 klikime nga Google, në 3 gjuhë.",
        "started": [
            # "Rruga Aleksander Goga" is a street name and is left exactly as
            # it is, undeclined, rather than becoming "Rrugën Aleksander Goga".
            "Një dyqan orësh familjar në Rruga Aleksander Goga. Riparojnë orë, "
            "dhe i shesin. Të dyja anët ishin të padukshme jashtë Durrësit, sepse "
            "nuk kishte asnjë faqe interneti.",
            "Pra numri i nisjes është vërtet zero. Asgjë për të migruar, asgjë "
            "për të rregulluar, asnjë histori në Google për të trashëguar.",
        ],
        "built": [
            "Një faqe dyqani dhe riparimesh në anglisht, italisht dhe shqip, me "
            "88 orë dhe një faqe për secilën.",
            "Faqja kujdeset vetë për vete. Shto një orë dhe faqet e produkteve, "
            "lista e dyqanit, sitemap-i dhe çdo numër i shkruar në tekst "
            "përditësohen bashkë, në të tria gjuhët.",
            "Një sistem për bankën e punës dhe për banakun: punët e riparimit, "
            "stoku, paratë e mbajtura në 5 linja të veçanta, dhe një bibliotekë "
            "referimi që punon pa sinjal në një dhomë të pasme.",
            "Një lidhje mes të dyve, kështu që një orë e shitur në banak nuk "
            "ofrohet më në faqe rreth një minutë më vonë, pa e prekur askush një "
            "kompjuter.",
            "Logoja: IGLISI dhe WATCH me kapitale serif dhe një romb i vogël i artë "
            "mes tyre, e vizatuar që të lexohet e bardhë mbi kokën e errët të faqes "
            "së dyqanit.",
        ],
        # A heading with a verb and no comma, as rule 36 requires in all 3.
        "changed": "Ku shfaqet tani dyqani",
        "changed_blocks": [
            "Kërko riparim orësh në Durrës, pastaj dyqan orësh në Durrës, në "
            "anglisht, shqip ose italisht. Pastaj bëji ChatGPT-së të njëjtat "
            "pyetje. Duam më mirë ta kontrollosh vetë sesa të na besosh në fjalë.",
            "Konkurrenca këtu janë listimet në direktori online dhe faqet e "
            "Facebook-ut. Hapësira ishte aty dhe askush nuk e kishte zënë.",
        ],
        "gsc": True,
        # The 4 numbers are the English strings, untouched: l10n.dec moves the
        # separator at render time. Only the labels are this file's, and 3 of
        # the 4 are fixed by glossary.TERMS.
        "stats": [("900", "klikime nga Google"), ("82k", "herë e shfaqur"),
                  ("8.8", "pozicioni mesatar"), ("1.1%", "përqindja e klikimeve")],
        # File, width and height are not copy. The alt and the caption are, and
        # the figures inside them are moved by hand because they sit inside a
        # sentence: 82k, 33,7k, 9,7.
        #
        # "pershtypje" is banned by glossary.py, so the alt says "herët e
        # shfaqura", the plural of the glossary's "herë e shfaqur".
        # home_sq.py's fig_alt makes the same move for the same sentence.
        "charts": [
            ("watch-al-3-months.webp", 1440, 571,
             "Google Search Console për watch.al gjatë 3 muajve. Klikimet dhe "
             "herët e shfaqura nisin të dyja afër zeros në fillim të qershorit 2026 "
             "dhe ngjiten gjatë gushtit.",
             "Tre muaj: 2 qershor deri më 30 gusht 2026. 900 klikime, 82k herë "
             "e shfaqur, përqindje klikimesh 1,1%."),
            ("watch-al-28-days.webp", 1440, 560,
             "Google Search Console për watch.al gjatë 28 ditëve të fundit, "
             "me klikimet dhe herët e shfaqura që qëndrojnë njësoj gjatë "
             "gushtit 2026.",
             "28 ditët e fundit më vete: 3 gusht deri më 30 gusht. 458 klikime, 33,7k herë e shfaqur, pozicion mesatar 9,7. Më shumë "
             "se gjysma e klikimeve të tremujorit erdhën në 4 javët e fundit."),
        ],
        # Rule 23. It is deliberately not home_sq.py's version of this line:
        # check 11 fails any sentence of 9 words or more that appears on 2
        # pages, and the English keeps the 2 apart for the same reason.
        "taken": "Marrë në gusht 2026. Renditja lëviz, ndaj do të duket "
                 "ndryshe kur ta kontrollosh.",
        "profile": {
            "h": "Çfarë dëgjon vërtet dyqani",
            "blocks": [
                "Numrat më sipër janë kërkimi. Këta janë skeda Google e të njëjtit "
                "dyqan, dhe numërojnë çfarë bëri dikush në vend të asaj që iu "
                "shfaq.",
                "Del një telefonatë çdo 3 ditë, dhe 3 veta në ditë që e pyesin "
                "telefonin si të arrijnë te një dyqan për të cilin në maj nuk kishin "
                "dëgjuar.",
            ],
            "stats": [("52", "telefonata nga skeda"),
                      ("461", "kërkuan rrugën"),
                      ("554", "veprime mbi skedën")],
            "taken": "Marrë më 6 tetor 2026, duke numëruar nga maji. Muaji i fundit "
                     "është i pjesshëm, prandaj vijat bien në fund, dhe do të duket "
                     "ndryshe kur ta shohësh.",
        },
        "payoff": "Nga asgjë te 900 klikime në tremujorin nga 2 qershori deri më "
                  "30 gusht 2026.",
        # Only index 3 is copy. The alt says what is in the screenshot: the
        # cards carry a price in euro and the same price in lek beside it.
        "plate": ("iglisi-home.webp", 900, 453,
                  "Ballina e Iglisi Watch, një titull mbi sfond blu të errët pranë dy "
                  "orëve në shitje, një për burra dhe një për gra, secila me çmimin në "
                  "euro dhe në lekë"),
        # Labels are the footer's words for the same 3 services, so the sidebar
        # and the footer cannot disagree. The hrefs are never touched.
        "services": [("/seo/", "SEO dhe kërkim lokal"), ("/geo/", "Kërkimi me AI"),
                     ("/systems/", "Software me porosi")],
    },
    {
        "slug": "victoria-boutique",
        "src": "6b7d2ed8",
        "mark": [("victoria-boutique.svg", 204, 22)],
        "name": "Victoria Boutique",
        "where": "Durrës, Shqipëri",
        "trade": "Modë",
        "site": "victoriaboutique.org",
        "title": "Faqe butiku që pronarja e përditëson vetë",
        "description": "Një butik në Durrës që sjell marka greke në Shqipëri. "
                       "Pronarja shton veshjet e reja nga telefoni, në tri gjuhë, "
                       "pa tarifë mujore dhe pa i telefonuar askujt.",
        "og_desc": "Pronarja e mban vetë faqen, nga telefoni.",
        "summary": "Pronarja vendos një veshje të re në faqe nga telefoni, dhe "
                   "nuk i paguan askujt një tarifë mujore për këtë.",
        "started": [
            "Një butik që sjell marka greke në Shqipëri, duke ndërruar stokun me "
            "stinën. Rrobat ishin i gjithë biznesi dhe asnjëra prej tyre nuk "
            "ishte online.",
            "Çdo gjë e ndërtuar këtu duhej t'i mbijetonte pronares që shton "
            "veshje çdo javë pa na telefonuar, ose do të vjetrohej brenda muajit "
            "të dytë.",
        ],
        "built": [
            "Një faqe e ndërtuar rreth rrobave dhe vetë dyqanit, të fotografuara, "
            "në vend se rreth fotove nga arkivi.",
            "Shqip, anglisht dhe italisht, me një ndërrim gjuhe që punon edhe me "
            "JavaScript të fikur.",
            "Një panel ku ajo shton, ndryshon dhe heq veshjet nga telefoni. Asnjë "
            "sistem përmbajtjeje me licencë, asnjë tarifë mujore, askush për të "
            "telefonuar.",
        ],
        "changed": "Kush e mban faqen tani",
        "changed_blocks": [
            # "faqen e vet" and not "faqen tuaj": the register is ti, and
            # glossary.BANNED fails on the plural of politeness.
            "E bën ajo. Dyqani kujdeset vetë për faqen e vet, që do të thotë se "
            "faqja mban hapin me stokun në vend që të mbetet një stinë pas.",
            "Është edhe ndërtimi ku një gjë e bërë vetëm një herë u kthye në "
            "diçka që mund t'ia jepnim klientit të radhës.",
        ],
        "gsc": False,
        "stats": [],
        "payoff": "Dyqani e përditëson vetë faqen.",
        # The screenshot is the hero: the wordmark in a serif, a photograph of
        # the shop with the mannequins in the window, and 2 buttons.
        "plate": ("victoria-home.webp", 900, 453,
                  "Ballina e Victoria Boutique, marka mbi sfond gëlqereje pranë një bluze "
                  "greke të qëndisur, me një meandër që i ndan"),
        "services": [("/web-design/", "Faqe interneti"),
                     ("/systems/", "Software me porosi")],
    },
    {
        "slug": "intimo-bruna",
        "src": "62dcdd3d",
        "mark": [("intimo-bruna.svg", 200, 26)],
        "name": "Intimo Bruna",
        "where": "Durrës, Shqipëri",
        # "Të brendshme" is what the shop's own Albanian homepage calls the
        # category, in its headline. Using the loan "lingeri" here would name
        # the trade in a word the business itself keeps for one shelf of it.
        "trade": "Të brendshme",
        "site": "intimobruna.com",
        "title": "Faqe lingerie, porosi në WhatsApp",
        "description": "Një dyqan të brendshmesh në Durrës që shet përmes "
                       "WhatsApp, në shqip, italisht dhe anglisht, në një faqe të "
                       "bërë me dorë me fontet e veta dhe pa skripte të huaja.",
        "og_desc": "Ndërtuar për mënyrën si blen vërtet ky treg: WhatsApp.",
        "summary": "Çdo porosi nis si mesazh në WhatsApp, sepse kështu blen "
                   "vërtet ky treg.",
        "started": [
            "Një dyqan të brendshmesh ku klientët shkruanin tashmë në vend që të "
            "plotësonin formularë. T'i çoje te një arkë online do të ishte "
            "projektim për një zakon që nuk e kanë.",
            "Pra puna e faqes nuk ishte kurrë të merrte pagesën. Ishte të fuste "
            "dikë në një bisedë me produktin e duhur përpara.",
        ],
        "built": [
            "Një faqe e bërë me dorë në shqip, italisht dhe anglisht, me fontet e "
            "shërbyera nga domeni i vet, që asgjë të mos presë askënd tjetër.",
            # The English says "the owner" and never says which one, so the
            # Albanian says "kush e mban dyqanin" rather than picking a gender
            # the source does not give.
            "Faqe produkti që kalojnë te WhatsApp me artikullin tashmë të shkruar "
            "në mesazh, që kush e mban dyqanin të mos pyesë se cilin ke "
            "parasysh.",
            "I njëjti panel nga telefoni, që stoku dhe çmimet të qëndrojnë të "
            "përditësuara.",
        ],
        "changed": "Ku ndodh shitja",
        "changed_blocks": [
            "Në WhatsApp, me qëllim. Puna e faqes është të çojë dikë atje me "
            "artikullin e duhur tashmë në mesazh.",
            "Ngarkohet shpejt edhe në telefon me të dhëna celulare, që është "
            "mënyra si do ta hapin shumica e këtyre klientëve.",
        ],
        "gsc": False,
        "stats": [],
        "payoff": "Ndërtuar për mënyrën si blen ky treg.",
        # The English used to claim this screenshot showed product categories
        # and it does not. What is in it: a photograph taken inside the shop,
        # the logo on a dark card over it, and a headline. "brenda dyqanit"
        # rather than "e brendshme", which is this shop's own word for what it
        # sells and would read as a photograph of the underwear.
        "plate": ("bruna-home.webp", 900, 453,
                  "Ballina e Intimo Bruna, një titull mbi sfond liri pranë fotografisë së "
                  "një gruaje me sytjena dhe mbathje pambuku"),
        "services": [("/web-design/", "Faqe interneti"),
                     ("/systems/", "Software me porosi")],
    },
    {
        "slug": "pro-affy",
        "src": "9cdf57fd",
        "mark": [("pro-affy.png", 28, 28), ("pro-affy-word.svg", 108, 28)],
        "name": "ProAffy",
        # Not a city. The English uses this field to say the market is the
        # English language rather than a place, and the Albanian says the same.
        "where": "Gjuha angleze",
        "trade": "Ngrohje dhe ftohje",
        "site": "proaffy.com",
        "title": "Faqe për kontakte, ngrohje dhe ftohje",
        "description": "Gjenerim kontaktesh për firmat e ngrohjes dhe ftohjes. "
                       "Një faqe e ndërtuar rreth shpejtësisë së përgjigjes dhe "
                       "jo pamjes, sepse është ajo që vendos kush e merr punën.",
        "og_desc": "Firmat e ngrohjes i humbin punët te ai që përgjigjet i pari.",
        "summary": "Firmat e ngrohjes nuk i humbin punët sepse faqja është e "
                   "shëmtuar. I humbin sepse dikush tjetër u përgjigj i pari.",
        "started": [
            "Ngrohja dhe ftohja është një zanat ku puna zakonisht i shkon atij që "
            "përgjigjet i pari. Një pronar shtëpie pa ngrohje merr në telefon tre "
            "numra dhe rezervon atë që ia ngre.",
            "Kjo e bën një problem të ndryshëm nga tre të tjerët këtu. Asgjë në "
            "këtë rast nuk ka të bëjë me fotografinë.",
        ],
        "built": [
            "Një faqe që shet një sistem në vend të një shërbimi, që firma të mos "
            "konkurrojë me tarifën për orë.",
            "Një garanci e thënë qartë në faqe, në vend që të fshihet te kushtet.",
            "Një rrugë nga kërkesa te vizita e rezervuar, aq e shkurtër sa t'i "
            "mbijetojë një klienti të ftohtë dhe të mërzitur.",
        ],
        "changed": "Çfarë argumenton faqja",
        "changed_blocks": [
            "Argumenton për kohën e përgjigjes, jo për mjeshtërinë, sepse kjo "
            "është ajo për të cilën vendos vërtet klienti.",
            "Kjo është punë tekstesh dhe konvertimi më shumë se punë dizajni, dhe "
            "është këtu sepse tregon gjysmën tjetër të asaj që bëjmë.",
        ],
        "gsc": False,
        "stats": [],
        "payoff": "Shkruar për ta fituar telefonatën e kthimit.",
        "plate": ("proaffy-home.webp", 900, 453,
                  "Ballina e ProAffy, një titull për t'iu përgjigjur çdo kërkese "
                  "brenda 60 sekondash mbi një fotografi në muzg të një tekniku te "
                  "dera e hapur e një furgoni pune"),
        "services": [("/meta-ads/", "Meta ads"),
                     ("/web-design/", "Faqe interneti")],
    },
    {
        "slug": "census-properties",
        "src": "61923e11",
        "mark": [("census-properties.svg", 160, 22)],
        "name": "Census Properties",
        "where": "Durrës, Shqipëri",
        "trade": "Agjenci imobiliare",
        "site": "censusproperties.com",
        "title": "Faqe për agjenci imobiliare, Durrës",
        "description": "Një agjenci imobiliare në Durrës ku çdo shpallje tregon "
                       "cilat dokumente pronësie dhe lejesh janë kontrolluar, në 24 "
                       "regjistra lagjesh dhe 3 gjuhë.",
        "og_desc": "Shpallje që i tregojnë letrat, lagje për lagje.",
        "summary": "Çdo shpallje thotë cilat dokumente u kontrolluan dhe cilat "
                   "mungojnë ende.",
        "started": [
            "Një agjenci e re në një treg ku shpallja e zakonshme është një çmim, "
            "një fotografi dhe një numër telefoni. Asgjë për atë që e zotëron "
            "pronën, ose nëse lejet ekzistojnë.",
            "Pra detyra ishte t'i bënim letrat produktin. Nëse blerësi sheh çfarë "
            "është kontrolluar para se të marrë në telefon, biseda nis nga një vend "
            "më i mirë se çmimi i kërkuar.",
        ],
        "built": [
            "Një regjistër me 24 lagje mes Durrësit dhe Kavajës, secila me faqen e "
            "vet në shqip, anglisht dhe italisht, dhe dy prej tyre të vëna përballë "
            "njëra-tjetrës.",
            "Një hartë e gjirit e vizatuar brenda faqes në vend që të merret nga "
            "një shërbim hartash, që një faqe për pronat e zonës të mos i detyrohet "
            "askujt tjetër për t'u shfaqur.",
            "Një kërkim që e mban gjendjen në shiritin e adresës, një listë e "
            "shkurtër që niset si mesazh WhatsApp, dhe çmime të lexueshme në euro, "
            "lekë ose dollarë me kurse të datuara.",
            "4 llogaritëse dhe 5 udhëzues blerjeje për çdo gjuhë, ku çdo shifër ose "
            "mban një burim me datë ose shfaqet si e pakonfirmuar dhe mbahet jashtë "
            "totalit.",
            "Një sistem zyre ku ruajtja e një shpalljeje shkruan një commit, kështu "
            "gjurma se kush e ndryshoi cilin çmim, dhe kur, është vetë depoja.",
            "Logoja: CENSUS me shkronja kapitale të rralluara mbi një vijë të hollë, "
            "me PROPERTIES dhe DURRËS të vogla në të dy skajet e saj, e ruajtur në "
            "skedarë vektorialë që në letër të dalë po aq e mprehtë sa në ekran.",
        ],
        "changed": "Çfarë duhet të tregojë një shpallje",
        "changed_blocks": [
            "Secila shtyp dokumentet që ka pas: çfarë u kontrollua dhe çfarë "
            "mungon ende. Boshllëqet lexohen po aq lehtë sa pohimet, dhe pikërisht "
            "për këtë publikohen.",
            "Fotografitë dhe çmimi janë ato që çdo agjenci në qytet i tregon "
            "tashmë. Letrat janë ato që pothuajse asnjë nuk i tregon.",
        ],
        "gsc": False,
        "stats": [],
        "payoff": "Letrat, të shtypura pranë çmimit.",
        "plate": ("census-properties-home.webp", 900, 453,
                  "Ballina e Census Properties, një titull për prona në shitje dhe "
                  "me qira pranë një harte të vizatuar të Durrësit dhe gjirit të "
                  "tij, mbi një panel kërkimi për zonën, tipin dhe buxhetin"),
        "services": [("/web-design/", "Faqe interneti"),
                     ("/systems/", "Software me porosi")],
    },
    {
        "slug": "vila-flamuri",
        "src": "bb0858f2",
        "mark": [("vila-flamuri.svg", 244, 22)],
        "name": "Vila Flamuri",
        "where": "Golem, Shqipëri",
        "trade": "Apartamente pushimi",
        "site": "vilaflamuri.com",
        "title": "Faqe rezervimi apartamentesh, Golem",
        "description": "15 apartamente me kuzhinë pranë plazhit në Golem. Kërkesa "
                       "niset si mesazh WhatsApp, kështu familja mban atë që do ta "
                       "merrte një portal.",
        "og_desc": "Rezervime të drejtpërdrejta, pa komisionin.",
        "summary": "Mysafirët i kërkojnë datat drejtpërdrejt, dhe familja mban atë "
                   "që do ta kishte marrë një portal.",
        "started": [
            "Një shtëpi familjare me 15 apartamente nja dyqind metra nga deti, që i "
            "mbushte dhomat me portalet e mëdha dhe paguante një pjesë për secilën.",
            "I njëjti mysafir kushton më pak kur vjen drejtpërdrejt. Pra faqja "
            "duhej më parë të ia vlente të gjendej, dhe pastaj të merrte një "
            "mesazh.",
        ],
        "built": [
            "Një faqe në anglisht, italisht dhe shqip, ku fjalët e çdo adrese janë "
            "në atë gjuhë në vend të një adrese angleze me një flamur pranë.",
            "Një kalendar i shkruar për këtë faqe në vend që të merrej nga një "
            "bibliotekë, sepse kalendari është ca kilobajt punë dhe biblioteka ca "
            "dhjetëra.",
            "Një kërkesë që mbledh datat, mysafirët dhe moshën e çdo fëmije, pastaj "
            "hap WhatsApp me gjithë mesazhin tashmë të shkruar.",
            "Një shteg në këmbë deri te plazhi i vizatuar nga të dhënat e hartave "
            "kur faqja ndërtohet, dhe një hartë rrugësh që nuk ngarkon asgjë derisa "
            "dikush ta kërkojë.",
            "Një kufi peshe që ndërtimi nuk pranon ta kalojë, dhe asnjë kërkesë te "
            "askush tjetër në asnjë faqe.",
            "Logoja: një çati mbi V-në, shtylla e F-së që zgjatet lart si shtizë "
            "flamuri, dhe dy dallgë nën emër. Një version më i vogël, pa çati dhe pa "
            "dallgë, mbetet i lexueshëm si ikonë shfletuesi në 16 px.",
        ],
        "changed": "Nga nis tani një rezervim",
        "changed_blocks": [
            "Nga një mesazh që e shkruan vetë mysafiri, me datat tashmë brenda. "
            "Asgjë nuk zihet vetvetiu, sepse një familje me 15 apartamente përgjigjet "
            "më shpejt se sa do të qëndronte i vërtetë një sistem disponueshmërie.",
            "Faqja nuk shtiret si portal. I jep mysafirit një arsye të shkruajë "
            "drejtpërdrejt, dhe familjes një arsye të përgjigjet shpejt.",
        ],
        "gsc": False,
        "stats": [],
        "payoff": "Një rezervim nga i cili nuk merr pjesë askush.",
        "plate": ("vila-flamuri-home.webp", 900, 453,
                  "Ballina e Vila Flamuri, një fotografi e vilës pas shkurreve me "
                  "lule pranë një shiriti që kërkon datat e mbërritjes"),
        "services": [("/web-design/", "Faqe interneti"),
                     ("/seo/", "SEO dhe kërkim lokal")],
    },
    {
        "slug": "toni-konstruksion",
        "src": "c37ddfe9",
        "mark": [
            ("toni-konstruksion.svg", 205, 22),
        ],
        "name": "Toni Konstruksion",
        "where": "Durrës, Shqipëri",
        "trade": "Ndërtime metalike dhe prerje me lazer",
        "site": "tonikonstruksion.al",
        "title": "Faqe për ndërtime metalike, Durrës",
        "description": "Një ndërtues konstruksionesh metalike pranë Durrësit, faqja e "
        "vjetër e të cilit kishte dalë jashtë linje. Tani projektet e "
        "tij, çeliku i tyre dhe videot e lazerit tregojnë çfarë ndërton, "
        "në 3 gjuhë.",
        "og_desc": "Kapanone, tonë çeliku dhe një lazer, para telefonatës së parë.",
        "summary": "Kapanonet që ka ndërtuar, çeliku që kanë marrë dhe lazeri që e "
        "pret, në 3 gjuhë.",
        "started": [
            "Një kompani që projekton, prodhon dhe ngre ndërtesa metalike, "
            "nga magazinat te kapanonet me vinç ure, me punishten e vet dhe "
            "një lazer të madh CNC. Faqja e vjetër, vetëm në shqip, doli "
            "jashtë linje kur skadoi domeni.",
            "Kush zgjedh një ndërtues metalik do të shohë kapanone të "
            "përfunduara dhe punishten para telefonatës së parë, dhe një "
            "blerës në Itali lexon italisht.",
        ],
        "built": [
            "Një faqe në anglisht, italisht dhe shqip, me fjalët e çdo adrese "
            "në atë gjuhë.",
            "8 faqe projektesh nga portofoli i vetë kompanisë, secila me "
            "sipërfaqen dhe, kur portofoli e jep, tonët e çelikut.",
            "Një faqe për lazerin e bërë me videot e vetë kompanisë, 4 klipe "
            "dhe 5 fotografi, me përmasat e makinës nga tabela e pronarit.",
            "Një video hapëse nga fluturimi me dron i pronarit, e prerë dhe e "
            "kompresuar për telefonin.",
            "Një prezantim i kompanisë në PDF në çdo gjuhë.",
            "Faqet e sajtit të vjetër e çojnë vizitorin te faqja përkatëse e "
            "së resë.",
        ],
        "changed": "Nga nis tani një ofertë",
        "changed_blocks": [
            "Nga vetë puna: kapanonet, sipërfaqja e tyre dhe çeliku në to, në "
            "gjuhën e blerësit, para se dikush të marrë telefonin.",
            "Një blerës në Itali lexon të njëjtat prova si një në Durrës, dhe "
            "lazeri ka faqen e vet në vend të një rreshti në një listë.",
        ],
        "gsc": False,
        "stats": [],
        "payoff": "Një ndërtues që e verifikon para se ta telefonosh.",
        "plate": ("toni-konstruksion-home.webp", 900, 453, "Ballina e Toni Konstruksion, një titull për ndërtesat metalike "
                "mbi një pamje nga droni të punishtes dhe kapanoneve të saj"),
        "services": [
            ("/web-design/", "Faqe interneti"),
            ("/seo/", "SEO dhe kërkim lokal"),
        ],
    },
]

# /work/, the index over those 4 records. The soft wraps are placed for this
# text and not copied from the English: a newline here says where the emitted
# line breaks and carries no meaning.
WORK_INDEX = {
    "src": "a19b005f",
    # "Punët" is what chrome_sq.FOOT_HEADINGS[1] and CRUMB_WORK already call
    # this section, so the tab, the crumb and the footer say one word.
    "title": "Faqe që ndërtuam, dhe çfarë ndryshoi",
    "description": "Shtatë biznese në Shqipëri e më gjerë, çfarë ndërtuam për "
                   "secilin, dhe i vetmi rezultat me numra të publikuar pas "
                   "tij.",
    "og_desc": "Shtatë biznese, dhe çfarë ndryshoi.",
    # The same sentence as og_desc, as in English.
    "h1": "Shtatë biznese, dhe çfarë ndryshoi.",
    "standfirst": "Njëri është një dyqan orësh në Durrës që askush" + NL +
                  "jashtë qytetit nuk e gjente dot. Në 3 muajt nga 2 qershori" + NL +
                  "deri më 30 gusht 2026, Google i dërgoi 900 klikime.",
    # "Gjashtë të tjerët" spells the number out because the English spells it out.
    # A translation answers the English; tidying it here and nowhere else is
    # how one page ends up disagreeing with its own twin.
    "proof": "Gjashtë të tjerët janë më të rinj, ndaj aty ajo që merr është "
             "vetë faqja" + NL +
             "dhe çfarë bën, të cilën mund të shkosh ta shohësh. Llogaritë e "
             "reklamave" + NL +
             "dhe analitika mbeten te klienti, por gjithçka në këtë faqe "
             "është publike dhe e verifikueshme.",
    "band_h": "Biznesi yt, më i lehtë për t'u gjetur.",
    "band_note": "Na thuaj çfarë ofron dhe ku do të të gjejnë.",
}

# The ink band on all 4 client pages, written once, as in English.
CLIENT_BAND = {
    "src": "26791b40",
    "h": "Do të njëjtën gjë për dyqanin tënd?",
    "note": "Na thuaj çfarë ofron dhe ku do të të gjejnë. Të përgjigjemi me "
            "një plan.",
}
