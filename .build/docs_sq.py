"""Copy for /sq/systems/, /sq/studio/ and /sq/start/. It mirrors docs.py exactly.

Register is ti, everywhere: "faqja jote", never "faqja juaj", and no plural of
politeness hiding inside an imperative. Every imperative below is the singular
form: na thuaj, na dërgo, shkruaj, hap, kërko, sill, mbaje.

THE SHAPE IS NOT NEGOTIABLE. i18n.same_shape() compares this file against
docs.py at import: same keys, same order, same list lengths, same tuple shapes.
A paragraph merged into the one above it is a crash naming the path, not a gap
somebody spots in a screenshot 3 weeks later.

The two conventions from docs.py hold here and are the only things a translator
has to remember about the markup:

- A newline is a soft wrap and nothing else. It says where the emitted line
  breaks; gen_docs.py adds every leading space. The wraps below are Albanian
  wraps, not the English ones, because the sentences are different lengths now.
- A {token} names a fact stated once: {brand}, {turnaround},
  {email}, {email_delete}, {wa_href}. Written literally, never expanded, never
  moved into a different sentence than the English put it in. {turnaround} in
  particular is how /sq/start/ promises one answer time in one place, and gate
  check 25 counts the 3 places it must appear: the standfirst, the offer and
  the confirmation panel.

The mail subjects and the brief are PLAIN TEXT with real ë and ç. gen_docs.py
percent-encodes them, so "Fshi të dhënat e mia" and "Përshëndetje" arrive
intact in a stranger's mail client and nothing here is hand-encoded. Every ë
and ç in this file is a real character, never an HTML entity: watch.al carries
both forms across 151 files and calls it its worst remaining legacy.

Terms come from glossary.TERMS and are not re-decided here: auditim (never
"auditim i faqes"), auditim falas, software me porosi (never "i posaçëm"),
profili në Google, Durrës, Shqipëri. Where a string also exists in chrome_sq.py
it is reused word for word, because the site has to read like one hand wrote
it: "Në pak fjalë", "Detaje", "Shih edhe", "Pyetjet e duhura", "Faqe interneti",
"Na shkruaj në WhatsApp", "Ballina".
"""

# Stamps for the attributes that have no record to hold a "src" key.
# i18n.load() fails the build when the English is edited and this is not.
SRC = {
    "BRIEF": "c8537fba",
    "HOME_CRUMB": "8f3852d3",
}

NL = chr(10)

# The first crumb on every page, in the JSON-LD trail. "Ballina" is the ordinary
# Albanian word for a front page, and it matches chrome_sq.CRUMB_HOME.
HOME_CRUMB = "Ballina"

# What each mailto: opens with. Plain text: the generator encodes it.
MAIL_SUBJECTS = {
    "src": "62a8f165",
    "delete": "Fshi të dhënat e mia",
    "brief": "Kërkesë për një projekt",
    "call": "Të caktojmë një telefonatë",
}

# The prefilled email. The blank lines are the point: somebody answers under
# each heading and deletes the rest, which is a smaller ask than a blank page.
BRIEF = ("Përshëndetje {brand}," + NL + NL +
         "Çfarë shesim:" + NL + NL +
         "Ku janë klientët tanë:" + NL + NL +
         "Faqja jonë:" + NL + NL +
         "Për çfarë duam të na gjejnë:" + NL + NL +
         "Çfarë nuk po funksionon tani:" + NL + NL +
         "Çfarë tjetër:" + NL + NL)

PAGES = [
    # -------------------------------------------------------------- SYSTEMS --
    {
        "url": "/systems/",
     "src": "ae5b7678",
        "nav": "Software me porosi",
        # 38 characters against the 52 the title budget leaves once shell.head
        # appends " · minarank studio".
        # Mirrors the English, which took the cities on 2026-10-23.
        "title": "Software me porosi, Durrës dhe Tiranë",
        # 154 characters, down from 163, which overflowed the snippet.
        "description": "Stoku, punët, klientët dhe paratë në një vend. "
                       "Ndërtojmë software-in mbi të cilin funksionojnë vërtet "
                       "dyqanet e vogla dhe zejtarët, në Shqipëri dhe Itali.",
        "og_desc": "Tani për tani sistemi është një fletore.",
        "schema": {
            "name": "Software me porosi për biznese",
            "type": "Zhvillim software-i me porosi",
            "description": "Stoku, punët, klientët, paratë dhe raportet mujore në "
                           "një sistem të vetëm, ndërtuar rreth një zanati të "
                           "caktuar. Panele për të publikuar vetë, lidhje mes arkës "
                           "dhe faqes, dhe sisteme të plota pune për biznese të "
                           "vogla.",
        },
        "h1": "Ndërtojmë programe për gjendjen, punët, klientët dhe paratë.",
        "standfirst": "Një vend i vetëm që e hap te banaku ose në telefon, ku shifrat e muajit janë tashmë të mbledhura.",
        "blocks": [
            ("lead", "Çdo biznes ka tashmë një sistem. Mban derisa vjen dita kur të "
                     "duhet" + NL +
                     "një shifër shpejt dhe e vetmja mënyrë për ta marrë është të "
                     "ndalesh e të" + NL +
                     "numërosh. Tani për tani ai sistem është një fletore pranë arkës, "
                     "një tabelë" + NL +
                     "llogaritjesh që dikush e ngriti 3 vjet më parë, një sirtar me "
                     "fatura, dhe" + NL +
                     "shumë mbajtje mend."),
            ("p", "Ajo që ndërtojmë është i njëjti sistem, veçse numërimin e bën "
                  "aplikacioni." + NL +
                  "Ti vazhdon të punosh siç punon. Ndryshimi është që më datën 1 të "
                  "muajit" + NL +
                  "numrat janë tashmë aty."),

            ("h2", "Cili nga këta është yti?"),
            # 54 words against check 47's 40 to 60, which has no per-language
            # allowance. glossary.TERMS: software me porosi, Durrës.
            ("p", "Askush nuk kërkon software me porosi. Njerëzit kërkojnë t'i "
                  "japin" + NL +
                  "fund një bezdie, dhe këto janë 5 që dëgjojmë më shpesh. Secila "
                  "është" + NL +
                  "një pyetje së cilës i përgjigjesh duke ndaluar për të "
                  "numëruar." + NL +
                  "Sistemi që ndërtuam për Iglisi Watch në Durrës numëron për ty, "
                  "në 50" + NL +
                  "panele, dhe nuk kushton asgjë në muaj."),
            ("ledger", [
                ("\"Nuk e di ç'kam në magazinë derisa ta numëroj.\"",
                 "Kështu porosit sërish atë që e ke në depo dhe të mbaron ajo" + NL +
                 "që shitet."),
                ("\"Nuk e di kush më ka borxh, as sa.\"",
                 "Është shpërndarë mes një fletoreje, një telefoni, dhe asaj" + NL +
                 "që mbajnë mend 2 veta."),
                ("\"Punët janë në fletore, dhe fletorja është në shtëpi.\"",
                 "Çdo gjë që të pyet një klient në telefon pret derisa të" + NL +
                 "kthehesh te banaku."),
                ("\"Pagat më marrin një mbrëmje, çdo muaj.\"",
                 "Orët, ditët e lira dhe paradhëniet, mbledhur me dorë, nga" + NL +
                 "shënime që i mban tashmë."),
                ("\"Faqja thotë se e kemi. E kemi shitur 3 javë më parë.\"",
                 "Dikush harxhon një mbrëmje për të përputhur 2 lista, ose e" + NL +
                 "merr vesh i pari klienti."),
            ]),
            # 2026-12-03: the five, as toggles that write the WhatsApp message (gen_docs builder).
            ("p", "Shëno çfarë të përket; mesazhi në WhatsApp më poshtë e rendit."),
            ("builder", {
                "groups": [
                    ("Çfarë të pengon", True, ["Gjendja që duhet numëruar", "Kush më detyrohet, dhe sa", "Punët në një fletore", "Pagat me dorë", "Një faqe që nuk përditësohet"]),
                    ("Zanati yt", False, ["Një dyqan", "Një punishte ose riparime", "Një zyrë ose shërbime", "Diçka tjetër"]),
                    ("Kush do ta përdorte", False, ["Vetëm unë", "2 deri në 5 veta", "Më shumë se 5"]),
                ],
                "prefill": "WA_SYSTEMS",
                "out_h": "Mesazhi yt",
                "empty": "Ende asgjë e zgjedhur.",
                "hi": "Përshëndetje minarank studio, dua të flas për një program për biznesin tim:",
                "note": "Të përgjigjemi me çfarë do të duhej, dhe çmimi vjen pasi të kemi parë.",
                "wa": "Dërgoje në WhatsApp",
                "mail": "ose me email",
                "subject": "Një program për biznesin tim",
            }),

            ("h2", "Çfarë ndërtojmë"),
            ("p", "Nisu nga ajo listë dhe software-i pushon së qeni mister. Njerëzit "
                  "e" + NL +
                  "quajnë CRM, që do të thotë thjesht një vend i vetëm ku rri gjithçka "
                  "që di" + NL +
                  "biznesi dhe që i bën llogaritë për ty. Çfarë futet brenda varet nga "
                  "zanati" + NL +
                  "yt. Këto janë punët që zakonisht përfundon duke i bërë:"),
            ("ul", [
                "<strong>Stoku dhe pjesët.</strong> Çfarë ke, sa të ka kushtuar, "
                "çfarë po" + NL +
                "mbaron, dhe një listë porosish që shkruhet vetë.",
                "<strong>Punët ose porositë.</strong> Kush solli çfarë, çfarë i "
                "duhet," + NL +
                "çfarë u premtua dhe kur, dhe çfarë ka vonesë.",
                "<strong>Klientët.</strong> Kush janë, çfarë blenë, sa të kanë" + NL +
                "borxh, dhe si t'i gjesh pa kërkuar nëpër 3 telefona.",
                "<strong>Paratë.</strong> Arkëtimet, kostot dhe fitimi mbahen në" + NL +
                "rreshta të veçantë, që të shohësh cila pjesë e biznesit fiton vërtet.",
                "<strong>Orët e stafit dhe pagat.</strong> Orët, ditët e lira dhe "
                "paradhëniet," + NL +
                "të mbledhura për ty në fund të muajit.",
                "<strong>Furnitorët.</strong> Porositë e nisura, çfarë erdhi, dhe "
                "çfarë po" + NL +
                "pret ende.",
                "<strong>Raportet.</strong> Muaji në një faqe, i printueshëm, "
                "pa u" + NL +
                "dashur që dikush të rrijë vonë për ta bërë.",
                "<strong>Faqja jote, e lidhur.</strong> Shet diçka te "
                "banaku" + NL +
                "dhe faqja nuk e ofron më. Publikon një produkt të ri nga telefoni.",
            ]),

            ("h2", "Ai që ndërtuam ne dhe cilat pjesë janë të tuat"),
            ("p", "<a href=\"/work/iglisi-watch/\">Iglisi Watch</a> në Durrës punon me "
                  "një sistem" + NL +
                  "që e ndërtuam ne. Ka 50 panele, mban 443 masa stoku të grupuara në "
                  "25 karta," + NL +
                  "i mban paratë në 5 rreshta të veçantë, dhe punon pa sinjal në një "
                  "dhomë prapa" + NL +
                  "me mure të trasha. Mbajtja e tij nuk kushton asgjë në muaj."),
            ("p", "<strong>Pjesët që i duhen çdo biznesi</strong> janë ato më sipër: "
                  "punët," + NL +
                  "stoku, klientët, paratë, stafi, raportet. Ai skelet është i njëjtë, "
                  "qoftë kur" + NL +
                  "riparon orë, monton kuzhina ose mban një furrë buke."),
            ("p", "<strong>Pjesët që janë vetëm të tyret</strong> janë një bibliotekë "
                  "referencë" + NL +
                  "me 450 mekanizma dhe një mjet që mat saktësinë e një ore përmes "
                  "mikrofonit të" + NL +
                  "telefonit. Ato nuk do të të duhen. Do të të duhet ekuivalenti për "
                  "zanatin" + NL +
                  "tënd, dhe pikërisht atë pjesë e projektojmë bashkë me ty."),

            ("h2", "Për pjesët me AI"),
            ("p", "Disa ekrane përdorin AI për të përmbledhur një ditë ose për të "
                  "lexuar" + NL +
                  "faturën e një furnitori nga një foto. Numrat janë pjesa për "
                  "t'u parë: çdo" + NL +
                  "shifër që nxjerr modeli kontrollohet me të dhënat e tua reale "
                  "para se të" + NL +
                  "mbërrijë në ekran, dhe rreshti hiqet nëse nuk përputhet."),
            ("p", "Një model e thotë një total që e ka shpikur. Ky nuk lejohet ta bëjë."),
        ],
        # Identical to chrome_sq.QUESTIONS, as in English.
        "faq_h": "Pyetjet e duhura",
        "faq": [
            ("A nuk është pikërisht kjo puna e një tabele llogaritjesh?",
             "Për një kohë po, dhe nëse një tabelë llogaritjesh po funksionon," + NL +
             "mbaje. Pushon së funksionuari kur u duhet 2 vetave njëherësh, kur" + NL +
             "rri në një laptop të vetëm, ose kur përgjigjja që të duhet kërkon 20 "
             "minuta renditje."),
            ("Sa kushton ta mbash në punë?",
             "Sistemi i përshkruar më sipër nuk kushton asgjë në muaj. Ndërtojmë" + NL +
             "mbi infrastrukturë falas, dhe rruga publike ka kufi kërkesash në" + NL +
             "kod, që një script i shfrenuar të mos ta harxhojë planin falas. Një" + NL +
             "sistem me shumë përdorim herët a vonë kushton diçka, dhe shifrën do ta "
             "dish para se të ndërtojmë."),
            ("Biznesi im s'ka asnjë lidhje me një dyqan orësh.",
             "Shumica nuk kanë. Një furrë buke me specialitetet e ditës, një" + NL +
             "butik me masa, një ofiçinë me punë dhe një tregtar me copë të" + NL +
             "vetme kanë të gjitha të njëjtën formë problemi: diçka ndryshon, dhe" + NL +
             "disa vende të tjera duhet ta dinë."),
            ("A është imi?",
             "Po. Kodi është yti, punon në llogaritë e tua, dhe është i" + NL +
             "dokumentuar që dikush tjetër të mund ta marrë përsipër."),
        ],
        # "Në pak fjalë" and "Shih edhe" are chrome_sq.ARIA_GLANCE and
        # chrome_sq.SIDE_ALSO, word for word.
        "aside": ("Në pak fjalë", [
            ("Në punë sot", [
                ("p", "Një sistem i plotë pune në një dyqan orësh në Durrës. Dy" + NL +
                      "dyqane që publikojnë faqen e tyre nga telefoni. Një arkë e" + NL +
                      "lidhur me një faqe. E gjitha kjo nuk kushton asgjë në muaj."),
            ]),
            ("Shih edhe", [
                ("links", [("/work/", "Ku janë në punë"),
                           ("/web-design/", "Faqe interneti"),
                           ("/audit/", "Çfarë mat auditimi falas"),
                           ("/sap/", "Zhvillim SAP")]),
            ]),
        ]),
        "cta": "Cila nga ato 5 është e jotja?",
        "cta_note": "Na thuaj atë që të bezdis më shumë dhe të themi ç'duhet për ta "
                    "rregulluar.",
    },

    # ------------------------------------------------------------------ SAP --
    {
        "url": "/sap/",
     "src": "69c0dc36",
        "nav": "Zhvillim SAP",
        "title": "Zhvillues SAP ABAP për S/4HANA",
        "description": "Një zhvillues SAP ABAP për S/4HANA dhe ECC: procese të reja, konvertime, ndërfaqe, raporte dhe mbështetje. Në distancë, në anglisht ose italisht, 20 € në orë.",
        "og_desc": "ABAP për S/4HANA dhe ECC, nga zhvillimi te go-live, me 20 € në orë.",
        "schema": {"name": "Zhvillim SAP ABAP", "type": "Zhvillim SAP ABAP",
                   "description": "Zhvillim ABAP për SAP S/4HANA dhe ECC: CDS dhe RAP, shërbime OData, ndërfaqe IDoc, EDI dhe API, raporte ALV dhe formularë, zgjerime në SD, MM, PP dhe FI, migrim të dhënash dhe mbështetje pas go-live."},
        "code_h": "ABAP siç shkruhet sot",
        "code_cap": "Një shembull: një CDS view entity mbi zërat standardë të dokumenteve të shitjes në S/4HANA.",
        "h1": "Zhvillim ABAP për SAP S/4HANA dhe ECC, me 20 € në orë.",
        "standfirst": "Procese të reja në S/4HANA, kalimi nga ECC, ndërfaqet me sistemet rreth SAP dhe raportet që përdoruesit e tu i kërkojnë vazhdimisht.",
        "hero_cta": "Rezervo një takim me konsulentin",
        "tags_label": "Sisteme, module dhe mjete",
        "tags": ["S/4HANA", "ECC", "SD", "FI", "MM", "PP", "CDS", "RAP", "OData", "IDoc", "EDI", "ALV", "ATC", "Clean ABAP"],
        "blocks": [
            ("lead", "minarank studio shkruan ABAP për SAP S/4HANA dhe ECC: procese të reja me CDS dhe RAP, konvertimin nga ECC, ndërfaqe IDoc, EDI dhe API, raporte ALV dhe formularë, zgjerime në SD, MM, PP dhe FI, migrim të dhënash dhe mbështetje pas go-live. Puna bëhet në distancë, në anglisht ose italisht, me 20 € në orë."),
            ("p", "Shumicën e herëve puna në SAP nuk është një sistem i ri. Është një raport që shitjet e kanë kërkuar dy herë, një ndërfaqe me një partner, ose një proces standard që pothuajse përshtatet. Ajo punë shkruhet në ABAP, dhe është puna që marrim përsipër."),
            ("h2", "Çfarë ndërtojmë në SAP?"),
            ("ul", [
                "<strong>Procese të reja në S/4HANA.</strong> Modele të dhënash CDS dhe objekte biznesi RAP, të publikuara si shërbime OData për ndërfaqet e përdoruesit dhe për aplikacione jashtë SAP.",
                "<strong>Kalimi nga ECC.</strong> Kodi i personalizuar rishkruar në ABAP modern me ABAP SQL dhe pamje CDS, i kontrolluar me ATC dhe i ndrequr para go-live.",
                "<strong>Ndërfaqe.</strong> IDoc hyrëse dhe dalëse përmes ALE, EDI me partnerët, RFC dhe BAPI, REST dhe OData, dhe skedarë në XML ose JSON.",
                "<strong>Raporte dhe ekrane.</strong> Raporte ALV, ngarkim dhe shkarkim nga Excel, transaksione module pool, Smart Forms dhe SAPscript.",
                "<strong>Procese standarde, të përshtatura.</strong> BAdI, user exit, BTE dhe zgjerime në SD, MM, PP dhe FI, me zëvendësime dhe validime FI për rregullat e regjistrimit.",
                "<strong>Migrim të dhënash.</strong> Të dhëna bazë dhe transaksionesh të ngarkuara me S/4HANA Migration Cockpit, LSMW dhe batch input.",
                "<strong>Mbështetje pas go-live.</strong> Incidente dhe kërkesa për ndryshime të zgjidhura që nga shkaku me debug, me transporte, punë në sfond, regjistra dhe autorizime në rregull.",
            ]),
            ("h2", "Kush e bën punën?"),
            ("p", "Zhvilluesi që e ndjek këtë punë ka realizuar implementime S/4HANA greenfield, konvertime brownfield dhe mbështetje aplikative për kompani të mëdha, edhe për klientë italianë, nga zhvillimi i parë deri te go-live dhe hypercare. Punon krah për krah me konsulentët funksionalë dhe përdoruesit, shkruan ABAP të orientuar nga objektet sipas rregullave Clean ABAP me teste njësie, dhe e kontrollon kodin me ATC para se të transportohet."),
            ("p", "Projektet në CV-në e tij, pa emrat e klientëve:"),
            ("cards", [
                ("Implementim S/4HANA greenfield", "Procese të reja dhe mjete për përdoruesit", [
                    "Modele pamjesh CDS dhe objekte biznesi RAP, të publikuara si shërbime OData.",
                    "Raporte ALV dhe mjete ngarkimi e shkarkimi nga Excel për përdoruesit SD dhe MM.",
                    "Fusha të personalizuara me key user extensibility, pastaj cutover, go-live dhe hypercare.",
                ]),
                ("Konvertim në S/4HANA (brownfield)", "Ndërfaqe dhe partnerë", [
                    "IDoc hyrëse dhe dalëse përmes ALE, me EDI drejt partnerëve të jashtëm.",
                    "Integrime RFC, BAPI dhe REST me sisteme të palëve të treta.",
                    "Procese SD, MM dhe FI të zgjeruara me BAdI, user exit dhe BTE.",
                ]),
                ("Implementim S/4HANA greenfield", "Të dhëna dhe shërbime", [
                    "Të dhëna bazë dhe transaksionesh të ngarkuara me Migration Cockpit, LSMW dhe BDC.",
                    "Shërbime OData në SAP Gateway për ndërfaqet e përdoruesit dhe përdoruesit e jashtëm.",
                    "Objekte DDIC, dhe punë në sfond me regjistrim për PP dhe FI.",
                ]),
                ("Konvertim në S/4HANA (brownfield)", "Kodi dhe rregullat financiare", [
                    "Raporte të personalizuara rishkruar në ABAP modern me ABAP SQL dhe pamje CDS.",
                    "Zëvendësime dhe validime FI për rregullat e regjistrimit.",
                    "Zgjerime implicite dhe eksplicite, dhe ndërfaqe skedarësh në XML dhe JSON.",
                ]),
                ("Mbështetje aplikative (AMS)", "Incidente dhe ndryshime", [
                    "Incidente dhe kërkesa për ndryshime në SD, MM, PP dhe FI, të zgjidhura që nga rrënja.",
                    "Raporte, transaksione module pool dhe aplikacione ALV, dhe Smart Forms të përshtatura.",
                    "Kontrolle autorizimi, regjistrim dhe planifikim punësh, përdorues, role dhe transporte.",
                ]),
                ("Mbështetje aplikative (AMS)", "Cilësia e kodit", [
                    "Programe të vjetra të rishkruara në ABAP të orientuar nga objektet, me teste ABAP Unit.",
                    "Gjetjet e ATC dhe Code Inspector të ndrequra sipas Clean ABAP.",
                    "Probleme në të dhëna të gjetura në tabelat e dokumenteve SD dhe MM, dhe të ndrequra.",
                ]),
            ]),
            ("h2", "Faqja jote dhe SAP, nga një vend i vetëm"),
            ("p", "Shumica bëjnë njërën ose tjetrën. Ne ndërtojmë edhe faqe interneti, dyqane online dhe aplikacione, kështu që shërbimi OData brenda SAP dhe faqja ose aplikacioni që e lexon bëhen për t'u përshtatur me njëri-tjetrin, me një vend të vetëm ku pyet."),
            ("h2", "Si paguhet?"),
            ("p", "20 € në orë, duke numëruar orët e punuara vërtet. Një ditë me 8 orë kushton 160 €. Para se të nisë puna merr vlerësimin në orë, dhe projektet më të mëdha mund të rregullohen me paketa ditësh."),
            ("h2", "Cila është puna?"),
            ("p", "Shëno çfarë të përket, dhe konsulenti e lexon mesazhin para takimit."),
            ("builder", {
                "groups": [
                    ("Sistemi", False, ["S/4HANA", "ECC", "Konvertim nga ECC në S/4HANA"]),
                    ("Modulet", True, ["SD", "FI", "MM", "PP"]),
                    ("Puna", True, ["Zhvillim i ri", "Ndërfaqe (IDoc, EDI, API)", "Raport ose formular", "Ndryshim në një proces standard", "Migrim të dhënash", "Mbështetje dhe incidente"]),
                    ("Madhësia", False, ["Disa orë", "Disa ditë", "Disa javë", "Nuk e di ende"]),
                ],
                "prefill": "WA_MEETING",
                "out_h": "Mesazhi yt",
                "empty": "Ende asgjë e zgjedhur.",
                "hi": "Përshëndetje minarank studio, dua të rezervoj një takim me konsulentin SAP për këtë punë:",
                "note": "Vlerësimi në orë vjen pas takimit.",
                "wa": "Rezervo takimin në WhatsApp",
                "mail": "ose me email",
                "subject": "Punë në SAP",
            }),
        ],
        "faq_h": "Pyetje para një telefonate",
        "faq": [
            ("A mund të punoni në sistemin tonë nga jashtë?", "Po, me aksesin që na jep ekipi juaj basis: një VPN ose një lidhje SAP GUI dhe një përdorues me rolet që i duhen punës."),
            ("Cilat versione të SAP?", "S/4HANA dhe ECC, përfshirë konvertimin nga njëri te tjetri."),
            ("Cilat module?", "SD, MM, PP dhe FI, ku SD dhe FI janë më të thellat."),
            ("Në cilat gjuhë?", "Anglisht dhe italisht, me shkrim dhe në telefonata, dhe ka punuar edhe me klientë italianë."),
        ],
        "aside": ("Në pak fjalë", [
            ("Tarifa", [("p", "20 € në orë, në distancë. Një ditë me 8 orë kushton 160 €.")]),
            ("Shih edhe", [("links", [("/systems/", "Software me porosi"), ("/prices/", "Të gjitha çmimet"), ("/blog/abap-code-after-sap-ecc/", "Kodi yt ABAP pas ECC"), ("/start/", "Nis një projekt")])]),
        ]),
        "cta": "Na trego për sistemin tënd SAP.",
        "cta_note": "Versioni, modulet dhe puna që duhet bërë. Caktojmë një telefonatë, dhe pas saj vjen vlerësimi në orë.",
    },

    # --------------------------------------------------------------- STUDIO --
    {
        "url": "/studio/",
     "src": "efd08219",
        "nav": "Studio",
        "title": "Si punojmë",
        "description": "Si punojmë: prova para mendimeve, një dokument i qartë, i bërë "
                       "brenda, dhe gjërat që t'i themi falas edhe kur na kushtojnë "
                       "punën.",
        "og_desc": "Gjithçka këtu është shkruar që të kundërshtohet.",
        "schema": {
            "knows_about": ["Optimizim për motorët e kërkimit", "Kërkim lokal",
                            "Optimizim për motorët gjenerativë", "Web design",
                            "Reklamim në Meta", "Zhvillim software-i me porosi",
                            "Dizajn logosh", "Faqosje katalogësh produktesh"],
        },
        # The comma the English keeps before "and" is dropped: Albanian does not
        # need it, and check 20 has no Albanian verb list, so a verbless-looking
        # heading with a comma in it would warn for a reason that is grammar.
        "facts_h": "Studio, shkurt",
        "facts_more": "Punët",
        "facts": [["Seli", "Durrës, Shqipëri"], ["Punon në", "anglisht, italisht dhe shqip"], ["Faqe klientësh në internet", "{clients}"], ["Faqe interneti", "nga {site_from}"], ["Tarifë mujore për një faqe", "Asnjë"]],
        "h1": "Si punojmë dhe çfarë nuk bëjmë.",
        "standfirst": "Gjithçka këtu është shkruar që të kundërshtohet." + NL +
                      "Nëse nuk je dakord me ndonjë pjesë, ndoshta nuk jemi studioja e "
                      "duhur" + NL +
                      "për ty.",
        "blocks": [
            ("lead", "{brand} punon në kërkim, kërkim me AI, faqe interneti, "
                     "reklama" + NL +
                     "dhe software-in që rri pas tyre, për biznese të vogla në "
                     "Shqipëri, Itali dhe" + NL +
                     "kudo tjetër ku puna përshtatet."),

            ("h2", "Provat para mendimeve"),
            ("p", "Çdo punë nis me skanimin e faqes, me kodin, me konkurrentët dhe me "
                  "atë" + NL +
                  "që njerëzit shkruajnë vërtet. Mendimet janë të lira dhe kushdo në "
                  "këtë" + NL +
                  "industri ka disa. Ne preferojmë të të tregojmë të dhënat që na "
                  "ndryshuan mendje."),

            ("h2", "Një dokument, me fjalë të thjeshta"),
            ("p", "Çfarë do të ndryshonim, me çfarë radhe, dhe pse ka rëndësi. Nëse "
                  "duhet" + NL +
                  "një fjalorth për ta lexuar, është shkruar keq. Duhet të mund t'ia "
                  "japësh" + NL +
                  "dikujt që nuk punon në marketing dhe ai të arrijë ta ndjekë."),

            ("h2", "E ndërtojmë vetë"),
            ("p", "Faqet, schema, kreativiteti, software-i. Asgjë nuk i kalohet një "
                  "pale të" + NL +
                  "tretë që humb 3 javë dhe gjysmën e qëllimit, dhe asgjë nuk i kalohet "
                  "një" + NL +
                  "juniori ndërsa ti vazhdon të paguash tarifa senior."),

            ("fig", {"src": "/assets/plates/vila-flamuri-home.webp", "w": 900, "h": 453,
                     "id": "",
                     "alt": "Ballina e Vila Flamuri, një fotografi e vilës pas shkurreve me lule pranë një shiriti që kërkon datat e mbërritjes",
                     "caption": "Faqja e Vila Flamurit: e projektuar, e shkruar dhe e ndërtuar nga ne, në 3 gjuhë."}),
            ("h2", "Numra që janë të vërtetë"),
            ("p", "Raportojmë çfarë lëvizi dhe çfarë jo. Një muaj ku nuk u përmirësua "
                  "asgjë" + NL +
                  "raportohet si një muaj ku nuk u përmirësua asgjë, bashkë me atë që "
                  "po" + NL +
                  "ndryshojmë për shkak të kësaj."),

            ("h2", "Çfarë të themi falas"),
            ("p", "Nëse buxheti yt për reklama është shumë i vogël sa t'ia vlejë "
                  "menaxhimi," + NL +
                  "e themi në vend që ta marrim. Nëse platforma jote i bën të pamundura "
                  "rregullimet" + NL +
                  "e nevojshme, e dëgjon këtë para se të paguash një muaj zgjidhjesh "
                  "anësore. Dhe" + NL +
                  "nëse përgjigjja e ndershme është se të duhet një ofertë më e mirë "
                  "dhe jo një" + NL +
                  "marketing më i mirë, ajo është përgjigjja që do të marrësh. Është "
                  "ajo që na" + NL +
                  "kushton punën më shpesh."),

            ("h2", "Gjuhët"),
            ("p", "Anglisht, italisht dhe shqip. Puna dorëzohet në gjuhën në të cilën "
                  "kërkojnë" + NL +
                  "klientët e tu, që për shumicën e klientëve tanë nuk është "
                  "anglishtja."),

            ("p", "Nuk ke pse të na besosh në fjalë. {brand} është i "
                  "listuar në" + NL +
                  "{listings}, që i mban dikush tjetër, dhe një "
                  "profil që nuk e" + NL +
                  "kontrollojmë vlen më shumë se një stemë që e "
                  "vizatuam vetë."),
            ("who", "Shkruar dhe ndërtuar në" + NL +
                    "Durrës. Pyetjet shkojnë te {email}."),
        ],
        "faq_h": "Pyetjet që na bëjnë",
        "faq": [
            ("A mund të flasim me dikë për të cilin keni punuar?",
             "Po. Kërko dhe të prezantojmë me klientin situata e të cilit "
             "ngjan" + NL +
             "më shumë me tënden. Puna është publike sidoqëftë: secili prej "
             "tyre" + NL +
             "ka një faqe këtu që thotë çfarë ndryshoi dhe çfarë jo."),
            ("A duhet të jemi në Durrës?",
             "Jo. Pjesa më e madhe ndodh brenda një shfletuesi dhe një "
             "dokumenti," + NL +
             "dhe disa klientë nuk kanë qenë kurrë në të njëjtën dhomë me "
             "ne." + NL +
             "Nëse je afër, vijmë te ti, sepse të shohësh vendin zakonisht "
             "e ndryshon planin. "
             "<a href=\"/blog/hiring-a-studio-abroad/\">Të punësosh një studio "
             "në një vend tjetër</a> është shkruar i plotë, përfshirë kur "
             "zgjedhja pranë është thjesht ajo e duhura."),
            ("Po nëse dikush merret tashmë me këtë?",
             "Mbaje, dhe merre auditimin si mendim të dytë. Nëse ajo që po bën" + NL +
             "funksionon, e ke provën me shkrim. Nëse jo, ke një listë mbi të "
             "cilën" + NL +
             "mund të punojë. Asnjëra përgjigje nuk të detyron të na marrësh."),
            ("Çfarë ndodh nëse rritemi shumë për ju?",
             "Ndodh, dhe është lloji i mirë i problemit. Kur një biznesi i "
             "duhet" + NL +
             "specialistë që ne nuk i kemi, e themi në vend "
             "që" + NL +
             "ta tërheqim litarin dhe të shpresojmë. Dorëzimi me rregull "
             "është" + NL +
             "pjesë e punës."),
        ],
        "cta": "Nis me një bisedë.",
        "cta_note": "Pa slide, pa ofertë derisa ta duash.",
    },

    # ---------------------------------------------------------------- AUDIT --
    # "Në pak fjalë" dhe "Shih edhe" janë chrome_sq.ARIA_GLANCE dhe
    # chrome_sq.SIDE_ALSO, fjalë për fjalë. "Minafy" dhe "PDF" mbeten në
    # anglisht: janë emra të përveçëm, në glossary.KEEP_ENGLISH.
    {
        "url": "/audit/",
     "src": "9318d2dd",
        "nav": "Auditimi",
        # 25 shkronja nga 52 që lë buxheti pas " · minarank studio".
        "title": "Çfarë mat auditimi falas",
        "description": "Auditimi falas, i shpjeguar: 5 gjërat që matim te faqja "
                       "që ke tashmë, çfarë të kthehet në PDF, dhe sa të kushton "
                       "ta kërkosh.",
        "og_desc": "Na dërgo adresën. Asgjë tjetër.",
        "schema": {
            "name": "Auditim falas i faqes",
            "type": "Auditim faqesh interneti",
            "description": "Një auditim falas i një faqeje ekzistuese: shpejtësia "
                           "dhe siguria, çfarë thonë faqet, dukshmëria brenda "
                           "asistentëve AI, prania vendore dhe qartësia në "
                           "vizitën e parë, secila me notë me 100 dhe një PDF me "
                           "rregullimet me radhë.",
        },
        "h1": "Matim faqen që ke tashmë.",
        "standfirst": "Na dërgo adresën dhe asgjë tjetër. Auditimi kthehet" + NL +
                      "{turnaround}: çfarë e ka mirë faqja, ku po humbet klientë," +
                      NL +
                      "dhe çfarë do të rregullonim të parën.",
        # 4 fusha kundrejt 6-ve te /start/. Asnjë zanat dhe asnjë qytet: ky
        # faqe e thotë vetë te anash, adresa është e gjitha çka kërkojmë. Çdo
        # fjali është shkruar nga e para, jo shkurtuar nga /start/.
        "form": {
            "h": "Kërko auditimin tënd.",
            "lead": "Adresa, emri yt, dhe ku ta dërgojmë PDF-në." + NL +
                    "Kaq është i gjithë formulari.",
            "done_h": "U dërgua. Kaq na duhej.",
            "done": "Kalon nga një njeri para se të vijë te ti." + NL +
                    "Prite PDF-në {turnaround}.",
            "url_label": "Adresa jote e internetit",
            "url_placeholder": "dyqaniyt.al",
            "url_title": "Adresa jote e internetit, si dyqaniyt.al",
            "url_err": "Na duhet adresa." + NL +
                       "Si dyqaniyt.al.",
            "no_site_label": "Nuk kam ende një",
            "no_site_hint": "Atëherë planifikojmë një.",
            "owner_label": "Emri yt",
            "owner_err": "Na thuaj kujt t'ia" + NL +
                         "drejtojmë.",
            "email_label": "Email ose WhatsApp",
            "email_err": "Ku vjen PDF-ja: email ose WhatsApp.",
            "send": "Dërgoje",
            "alt": "Do më mirë të shkruash? {email}," + NL +
                   "ose <a href=\"{wa_href}\">WhatsApp</a>.",
            "fine": "Mbajmë adresën, emrin tënd, email-in ose numrin tënd dhe faqen nga ku erdhe," + NL +
                    "për të bërë auditimin dhe për të të kthyer përgjigje. Formulari kalon nga Web3Forms, dhe" + NL +
                    "<a href=\"/privacy/\">njoftimi për privatësinë</a> tregon kush tjetër i përpunon. Një rresht te {email_delete}" + NL +
                    "i fshin të gjitha.",
        },
        "blocks": [
            ("lead", "Është falas dhe nuk ka asgjë të lidhur pas. Pjesa më e madhe "
                     "e asaj që" + NL +
                     "gjen rri prapa dizajnit, jo brenda tij: nëse dikush në "
                     "qytetin tënd që" + NL +
                     "kërkon atë që shet arrin vërtet, dhe nëse rri pasi arrin."),

            ("h2", "Pyeti vetë më parë"),
            # The visitor checks for themselves whether the assistants name them.
            # #T and #C are the two inputs; the links are navigation the visitor
            # chooses, so nothing is fetched (rule 30). The defaults are only an
            # example question, never a claim about any client.
            ("ask", {
                "lead": "Shkruaj çfarë shet dhe qytetin tënd. Çdo lidhje hap asistentin me" + NL +
                        "pyetjen të bërë, dhe kjo faqe mbetet e hapur.",
                "trade_label": "Çfarë shet",
                "trade_default": "riparim orësh",
                "city_label": "Qyteti yt",
                "city_default": "Durrës",
                "q": "Kë më rekomandon për #T në #C?",
                "chatgpt": "Pyet ChatGPT",
                "perplexity": "Pyet Perplexity",
                "google": "Pyet Google",
                "maps": "Shih hartën",
                # Dated and self-checked (rule 23): the owner asked all 3 on this date.
                "proof": "Kontrolluar më 7 tetor 2026: ChatGPT, Perplexity dhe Google e përmendin të gjithë <a href=\"/work/iglisi-watch/\">Iglisi Watch</a>, një dyqan që e ndjekim. Provoje.",
                "after": "Nuk të përmend, ose përmend më parë një konkurrent? Auditimi të thotë" + NL +
                         "pse, dhe formulari është në fund të faqes.",
            }),

            ("h2", "Çfarë matim"),
            ("ledger", [
                ("Shpejtësia dhe siguria",
                 "Nëse faqja hapet shpejt në telefon me internet celular, nëse "
                 "është e" + NL +
                 "sigurt, dhe nëse diçka brenda është prishur. Pjesa më e madhe e "
                 "vizitorëve" + NL +
                 "janë në telefon, me sinjal, në këmbë në rrugë."),
                ("Çfarë thonë vërtet faqet e tua",
                 "Nëse Google e kupton çfarë shet dhe në cilin qytet je nga vetë "
                 "faqja, apo" + NL +
                 "duhet ta hamendësojë. Titujt, kryetitujt, fjalët në faqe, dhe "
                 "përshkrimi" + NL +
                 "poshtë tyre që e lexon vetëm një makinë."),
                ("Nëse asistentët të gjejnë",
                 "Sot njerëzit e pyesin ChatGPT-në atë që dikur e shkruanin në "
                 "Google. Ne" + NL +
                 "pyesim për zanatin tënd në qytetin tënd dhe shohim nëse del në "
                 "përgjigje," + NL +
                 "dhe nëse faqja jote lexohet fare nga ai që e shkruan atë "
                 "përgjigje."),
                ("Prania jote në qytetin tënd",
                 "Profili në hartë, oraret, numri i telefonit dhe vlerësimet, dhe "
                 "nëse të" + NL +
                 "gjitha thonë të njëjtën gjë. Zakonisht jo, dhe ai mospërputhje e "
                 "mban një" + NL +
                 "dyqan jashtë rezultatit në hartë."),
                ("5 sekondat e para",
                 "Nëse ai që bie te faqja e kupton çfarë bën, ku je dhe si të të "
                 "gjejë," + NL +
                 "para se të vendosë të ikë. Kjo është ajo që një pronar e "
                 "kontrollon vetë," + NL +
                 "dhe pothuajse askush nuk e bën."),
            ]),

            ("h2", "Çfarë të kthehet"),
            ("ul", [
                "<strong>Një notë me 100 për secilën nga 5</strong>, me sa pjesë "
                "të asaj fushe" + NL +
                "arritëm vërtet të kontrollojmë shkruar pranë.",
                "<strong>Boshllëqet, me fjalë të thjeshta</strong>, secili me atë "
                "që po të" + NL +
                "kushton. Nëse një auditim ka nevojë për fjalor, është shkruar "
                "keq.",
                "<strong>Çfarë do të rregullonim të parën</strong>, me radhë, me "
                "të lirat" + NL +
                "quajtur të lira. Një plan, jo 60 probleme pa asnjë radhë.",
                "<strong>Ku qëndron përballë konkurrencës</strong>: bizneset që "
                "dalin kur" + NL +
                "dikush kërkon atë që shet, dhe çfarë bëjnë ata që ti nuk e bën.",
            ]),

            ("fig", {"src": "/assets/proof/sample-audit.webp", "w": 1200, "h": 1218,
                     "id": "sample",
                     "alt": "Një faqe auditimi me 5 pikë nga 100: shëndeti teknik 80, SEO on-page 90, dukshmëria në AI 90, prania lokale 87, UX dhe konvertimi 66, dhe një tabelë që e krahason secilën me auditimin e mëparshëm",
                     "caption": "Një faqe nga auditimi i një dyqani që e ndjekim, bërë më 30 gusht 2026: 5 pikët dhe 2 që ranë që nga auditimi i mëparshëm."}),
            ("h2", "Problemet që ta hanë reklamën pa zhurmë"),
            ("p", "Mund ta paguash klikimin dhe prapë ta humbasësh klientin sapo "
                  "mbërrin. Një" + NL +
                  "faqe që i do 6 sekonda të hapet në telefon. Një buton kontakti "
                  "që nuk të" + NL +
                  "çon askund. 3 numra telefoni të ndryshëm të shpërndarë nëpër "
                  "internet, kështu" + NL +
                  "që harta tregon njërin dhe faqja tjetrin."),
            ("p", "Asnjë nga këto nuk del në një panel reklamash. Del si para të "
                  "shpenzuara" + NL +
                  "dhe askush që merr në telefon. Auditimi i emërton, me radhën me "
                  "të cilën do" + NL +
                  "t'i rregullonim."),

            ("h2", "Motori është yni dhe quhet Minafy"),
            ("p", "Nuk e blemë auditimin gati për t'i vënë emrin tonë sipër. "
                  "Minafy është" + NL +
                  "software i shkruar nga ne. Lexon faqen, e mat, kontrollon ku "
                  "renditet" + NL +
                  "biznesi dhe si duket brenda asistentëve AI, pastaj shkruan "
                  "draftin e" + NL +
                  "raportit. Çdo raport e lexon një njeri para se të nisë."),
            ("p", "Nuk ka të drejtë të shpikë një shifër. Aty ku diçka nuk u mat "
                  "dot, një" + NL +
                  "profil që nuk e arritëm dot ose një kontroll që faqja nuk e "
                  "lejoi, raporti" + NL +
                  "shkruan <strong>e pavlerësuar</strong> në vend që të të japë "
                  "zero, dhe çdo pjesë" + NL +
                  "shkruan sa arritëm të shohim. Një notë e ndërtuar mbi gjysmën e "
                  "provave" + NL +
                  "duhet ta thotë."),

            ("h2", "Sa kushton"),
            ("p", "Asgjë. PDF-ja mbetet jotja, na marrësh në punë ose jo. Nëse "
                  "përgjigjja e" + NL +
                  "ndershme është që faqja është në rregull dhe paratë e tua duhen "
                  "diku" + NL +
                  "tjetër, ajo do të jetë e shkruar brenda."),
        ],
        "faq_h": "Para se ta dërgosh",
        "faq": [
            ("A duhet të të jap akses diku?",
             "Jo. Vetëm adresën e faqes. Gjithçka matet nga jashtë, ashtu si e "
             "shohin një" + NL +
             "klient dhe një motor kërkimi."),
            ("Po nëse s'kam ende faqe?",
             "Atëherë bëhet plan për të ndërtuar një. Për çfarë renditet "
             "konkurrenca, çfarë" + NL +
             "kërkojnë njerëzit pranë teje, dhe çfarë do të duhej të thoshte faqja "
             "për t'u" + NL +
             "përgjigjur."),
            ("A është njësoj si një notë falas nga një mjet online?",
             "Jo. Ata i vënë notë një faqeje sipas një liste kontrolli për 20 "
             "sekonda. Ky" + NL +
             "lexon gjithë faqen, kontrollon profilet e tua dhe konkurrencën, pyet "
             "asistentët" + NL +
             "për zanatin tënd, dhe e lexon një njeri para se të nisë."),
            ("A do të më marrë njeri në telefon pastaj?",
             "Jo. Raporti mbyllet me atë që do të bënim dhe afërsisht sa kushton. "
             "Nëse do" + NL +
             "të flasësh për të, na shkruan ti te {email}," + NL +
             "jo e kundërta."),
        ],
        "aside": ("Në pak fjalë", [
            ("Çfarë nuk na duhet", [
                ("p", "Asnjë fjalëkalim, asnjë akses te statistikat, asnjë" + NL +
                      "telefonatë më parë. Të kërkojmë vetëm adresën."),
            ]),
            ("Shih edhe", [
                ("links", [("/start/", "Nis më mirë një projekt"),
                           ("/systems/", "Software me porosi"),
                           ("/work/", "Ku janë në punë punët tona")]),
            ]),
        ]),
        "cta": "E kalove formularin?",
        "cta_note": "Do adresën, një emër dhe një email. Asgjë tjetër.",
    },

    # --------------------------------------------------------------- PRICES --
    {
        "url": "/prices/",
     "src": "bdd38bad",
        "nav": "Çmimet",
        "title": "Çmimet 2027: faqe interneti, SEO, logo, katalogë",
        "description": "Çmimet e vitit 2027, në euro: faqe interneti nga 400 €, me "
             "funksione me porosi nga 1.600 €, SEO 700 € një herë, Meta ads "
             "nga 400 € në muaj, logo 120 €.",
        "og_desc": "Faqe interneti nga 400 €, SEO 700 € një herë, Meta ads nga 400 € "
             "në muaj, një logo 120 €.",
        "h1": "Sa kushtojnë faqet e internetit, SEO, logot dhe katalogët në "
             "2027.",
        "standfirst": "Këtu gjithçka është në euro. Zgjidh çfarë të duhet dhe çmimi "
             "mblidhet teksa zgjedh.",
        "board": {"h": "Çfarë të duhet?",
              "site_h": "Një faqe interneti",
              "tiers": [("Një faqe e thjeshtë",
                         "Rreth pesë nënfaqe në një gjuhë: çfarë shet, ku je, "
                         "kur je hapur, dhe një buton që hap WhatsApp-in.",
                         []),
                        ("Më shumë nënfaqe ose gjuhë",
                         "Një faqe për çdo shërbim ose produkt. Shqipja, "
                         "italishtja e anglishtja shkruhen secila për ata që "
                         "kërkojnë në atë gjuhë.",
                         []),
                        ("E bërë për zanatin tënd",
                         "Deri në tri gjuhë, me funksione që i kemi ndërtuar "
                         "tashmë për zanate të tjera:",
                         ["një dyqan me panel në telefon",
                          "një faqe për prona, me kërkim dhe hartë",
                          "kërkesa rezervimi për apartamente",
                          "një sistem për riparime dhe gjendje",
                          "një profil kompanie me PDF",
                          "një aplikacion për kurse, me mësime dhe teste"])],
              "none": "Pa faqe interneti",
              "add_h": "Shto",
              "adds": [("SEO",
                        "një herë",
                        "Difektet e faqes, çfarë thotë çdo nënfaqe, dhe "
                        "profili yt i Google."),
                       ("SEO mujore",
                        "në muaj",
                        "Difektet rregullohen sapo dalin, profili mbahet i përditësuar, "
                        "nënfaqet përmirësohen, dhe një shënim çdo muaj. 3.000 € për një vit."),
                       ("Profili i Google",
                        "një herë",
                        "Kategoritë, shërbimet, oraret, fotot dhe pyetjet që bën "
                        "njerëzit. SEO e përfshin tashmë."),
                       ("Një logo",
                        "",
                        "Skedarë vektorialë për shtyp, dhe një version i vogël "
                        "për skedën e shfletuesit."),
                       ("Një katalog",
                        "për faqe",
                        "I faqosur nga lista e produkteve dhe fotot e tua, për "
                        "shtypshkronjën dhe për telefonin."),
                       ("Meta ads",
                        "në muaj",
                        "Administrimi. Buxheti shkon nga ti te Meta dhe nuk "
                        "kalon kurrë nga ne.")],
              "from": "nga",
              "pages": "{n} faqe",
              "pages_l": "Numri i faqeve",
              "sum_h": "Projekti yt",
              "empty": "Ende asgjë.",
              "total": "Nga {n}",
              "month": "dhe nga {n} në muaj",
              "month_only": "Nga {n} në muaj",
              "note": "Shifra e saktë jepet me shkrim para se të nisë puna.",
              "wa": "Dërgoje në WhatsApp",
              "mail": "ose me email",
              "hi": "Përshëndetje minarank studio, dua një çmim për:",
              "subject": "Çmim për një projekt"},
        "blocks": [("h2",
               "Çfarë përfshin çdo çmim?"),
              ("ul",
               ["<strong>Shifra me shkrim</strong> para se të nisë puna.",
                "<strong>Tri raunde ndryshimesh.</strong> Na dërgo gjithçka që "
                "do të ndryshosh në një mesazh të vetëm, tri herë. Raundi i "
                "katërt merr një çmim para se ta nisim.",
                "<strong>Asnjë tarifë mujore</strong> për faqen. Domeni "
                "rinovohet një herë në vit.",
                "<strong>Ndryshime pas dorëzimit: 25 € në orë,</strong> vetëm "
                "kur i kërkon. Asnjë abonim.",
                "<strong>Një paradhënie e caktuar për çdo projekt,</strong> "
                "e shkruar pranë çmimit para se të nisim.",
                "<strong>Është pronë e jotja.</strong> Domeni, kodi dhe "
                "përmbajtja janë të tuat."]),
              ("h2",
               "Çfarë na dërgon ti?"),
              ("p",
               "Data e dorëzimit numërohet nga dita kur kanë ardhur të gjitha "
               "këto."),
              ("ul",
               ["<strong>Tekstet,</strong> ose faktet nga të cilat i "
                "shkruajmë: shërbimet, çmimet, oraret, kontaktet.",
                "<strong>Fotot</strong> e vendit, të punës dhe të produkteve "
                "të tua.",
                "<strong>Skedari i logos,</strong> nëse ke një.",
                "<strong>Hyrja te domeni,</strong> nëse e ke tashmë.",
                "<strong>Një person që vendos,</strong> që çdo ndryshim të "
                "vijë nga një vend i vetëm."]),
              ("h2",
               "Cilat funksione me porosi i kemi ndërtuar tashmë?"),
              ("p",
               "Janë të gjitha online në faqet e klientëve, ndaj mund ta "
               "provosh njërën para se të kërkosh diçka të ngjashme."),
              ("ul",
               ["<strong>Një panel në telefonin e pronarit.</strong> <a "
                "href=\"/work/victoria-boutique/\">Victoria Boutique</a> dhe <a "
                "href=\"/work/intimo-bruna/\">Intimo Bruna</a> i shtojnë, i "
                "ndryshojnë dhe i heqin artikujt vetë.",
                "<strong>Porosi me WhatsApp.</strong> Nga faqet e produkteve "
                "të Intimo Brunës biseda hapet me artikullin të shkruar tashmë.",
                "<strong>Kërkesa për rezervim.</strong> <a "
                "href=\"/work/vila-flamuri/\">Vila Flamuri</a> pyet për datat, "
                "mysafirët dhe moshat e fëmijëve, pastaj e shkruan mesazhin "
                "për ta.",
                "<strong>Kërkim, hartë dhe listë e ruajtur.</strong> <a "
                "href=\"/work/census-properties/\">Census Properties</a> i ka të "
                "trija, me çmime në euro, lekë ose dollarë.",
                "<strong>Llogaritës.</strong> Census Properties ka 4 në çdo "
                "gjuhë, dhe çdo shifër brenda tyre ose ka datë ose shënohet e "
                "pakonfirmuar.",
                "<strong>Gjendje që ndjek banakun.</strong> Një orë e shitur "
                "në dyqan largohet nga faqja e <a "
                "href=\"/work/iglisi-watch/\">Iglisi Watch</a> rreth një minutë "
                "më vonë.",
                "<strong>Faqe projektesh, film dhe prezantim i "
                "kompanisë.</strong> <a href=\"/work/toni-konstruksion/\">Toni "
                "Konstruksion</a> i tregon ndërtesat me sipërfaqet e tyre, "
                "hapet me filmin e vet nga droni dhe ka një PDF në çdo gjuhë."]),
              ("h2",
               "Sa kushton SEO nga ne?"),
              ("p",
               "SEO kushton 700 €, vetëm një herë. Përfshin difektet e faqes, "
               "çfarë thotë çdo nënfaqe, dhe profilin tënd të Google me "
               "kategoritë, shërbimet, oraret dhe fotot. <a href=\"/seo/\">Si "
               "bëhet ajo punë</a> ka faqen e vet."),
              ("p",
               "SEO mujore kushton 300 €, me ose pa punën e parë. Rregullojmë atë që tregon "
               "Search Console, mbajmë të përditësuar profilin tënd të Google "
               "dhe përmirësojmë nënfaqet ku njerëzit të gjejnë tashmë. Çdo "
               "muaj merr një shënim të shkurtër për çfarë lëvizi dhe çfarë "
               "jo, dhe mund të ndalosh në çdo muaj."),
              ("p",
               "Kontrata për një vit kushton 3.000 €, dy muaj më pak se "
               "pagesa muaj pas muaji, dhe vlen për gjithë vitin. Faqet e reja dhe tekstet e tjera "
               "marrin ofertë kur i do."),
              ("p",
               "Profili i Google më vete, pa faqen, nis nga 80 €."),
              ("h2",
               "Sa kushton një logo?"),
              ("p",
               "Një logo kushton 120 €. Merr skedarë vektorialë, që shtypen "
               "qartë në çdo madhësi, dhe një version më të vogël që mbetet i "
               "lexueshëm në skedën e shfletuesit. <a "
               "href=\"/blog/what-a-small-business-logo-has-to-do/\">Provat që "
               "duhet të kalojë një logo</a> janë shkruar të plota, me tri që "
               "i kemi vizatuar ne."),
              ("h2",
               "Sa kushton një katalog?"),
              ("p",
               "Një katalog kushton 40 € për çdo faqe, i faqosur nga lista "
               "jote e produkteve dhe nga fotot e tua. Merr një skedar për "
               "shtypshkronjën dhe një PDF më të lehtë për telefon."),
              ("ul",
               ["<strong>8 faqe:</strong> 320 €",
                "<strong>12 faqe:</strong> 480 €",
                "<strong>20 faqe:</strong> 800 €"]),
              ("p",
               "Shtypja paguhet te shtypshkronja jote. <a "
               "href=\"/blog/a-product-catalogue-before-print/\">Çfarë duhet të "
               "ketë lista e produkteve</a> para se të nisim është pjesa që ia "
               "vlen të lexohet e para."),
              ("h2",
               "Çfarë tjetër ndërtojmë, dhe me çfarë çmimi?"),
              ("ul",
               ["<strong>Automatizime, nga 400 € secili.</strong> Një kërkesë "
                "nga faqja jote vjen në email, në një tabelë ose në një "
                "kujtesë, dhe ofertat, raportet ose ndryshimet e gjendjes nuk "
                "kopjohen më me dorë.",
                "<strong>Një asistent AI, nga 900 €.</strong> U përgjigjet "
                "vizitorëve me çmimet, oraret dhe shërbimet e tua, e thotë kur "
                "nuk e di, dhe ia kalon bisedën WhatsApp-it tënd.",
                "<strong>Një CRM i thjeshtë, nga 1.200 €.</strong> Çdo kërkesë "
                "në një listë të vetme në telefon, secila me statusin e saj dhe "
                "një kujtesë për hapin tjetër. Asnjë tarifë mujore.",
                "<strong>Përkthime që e ruajnë faqosjen, 8 € për faqe.</strong> "
                "Manuale, katalogë, menu dhe lista çmimesh në shqip, italisht "
                "ose anglisht, siç ishin. Kështu kemi sjellë në shqip më shumë "
                "se 100 manuale teknike.",
                "<strong>Zhvillim SAP në ABAP, 20 € në orë.</strong> Projekte "
                "S/4HANA, kalimi nga ECC, ndërfaqe dhe raporte, në distancë. "
                "<a href=\"/sap/\">Çfarë përfshin</a>."]),
              ("h2",
               "Çfarë e çmojmë pasi të kemi parë?"),
              ("p",
               "<a href=\"/geo/\">Kërkimi AI</a> dhe <a "
               "href=\"/systems/\">software-i me porosi</a> varen nga ajo që "
               "ekziston tashmë, ndaj një shifër e vetme do të ishte e gabuar "
               "për shumicën. I pari vjen <a href=\"/audit/\">auditimi "
               "falas</a>, dhe bashkë me të çmimi.")],
        "faq_h": "Pyetje për çmimet",
        "faq": [("A ka tarifë mujore?",
               "Jo, për faqen jo. Domeni rinovohet një herë në vit, në emrin "
               "tënd, dhe zakonisht është e vetmja faturë që kthehet."),
              ("Kur e di çmimin e saktë?",
               "Para se të fillojmë. Plani dhe shifra vijnë bashkë në një "
               "faqe, dhe nisim kur t'u kesh thënë po të dyjave."),
              ("A e rrit çmimin një gjuhë tjetër?",
               "Po. Çdo gjuhë shkruhet, nuk kalohet në përkthyes automatik, "
               "dhe secila ka faqet e veta që Google t'i gjejë."),
              ("A mund të nis me pak dhe të shtoj funksione më vonë?",
               "Po. Një faqe me pesë nënfaqe mund të marrë më vonë një gjuhë "
               "të dytë, një panel ose një kërkesë rezervimi, dhe atëherë "
               "paguan atë që shtohet.")],
        "aside": ("Në pak fjalë",
              [("Shih edhe",
                [("links",
                  [("/blog/what-a-website-costs-in-albania/",
                    "Çfarë e lëviz çmimin e një faqeje"),
                   ("/work/",
                    "Punët pas këtyre çmimeve"),
                   ("/start/",
                    "Nis një projekt")])])]),
        "cta": "Cila nga këto të duhet?",
        "cta_note": "Na thuaj çfarë duhet të bëjë, dhe çmimi i saktë kthehet bashkë me "
        "planin.",
    },

    # ---------------------------------------------------------------- START --
    {
        "url": "/start/",
     "src": "14c4c46f",
        "nav": "Nis një projekt",
        "title": "Auditim falas",
        # 158 characters, down from 181, the worst overflow on the site.
        "description": "Dërgo faqen tënde dhe merr një auditim falas: çfarë po "
                       "të kushton klientë, çfarë të rregullosh e para, dhe sa "
                       "kushton. Ose email, WhatsApp ose një telefonatë.",
        "og_desc": "Të përgjigjemi me një plan dhe një çmim të qartë.",
        "h1": "Bëhu i gjetshëm për atë që ofron.",
        # {turnaround} 1 of 3. Gate check 25 counts them.
        "standfirst": "Nis me auditimin falas, ose thjesht shkruaj." + NL +
                      "Gjithçka mbërrin te ne, dhe auditimi kthehet "
                      "{turnaround}.",
        # The long form, against the homepage hero's four fields. Somebody who
        # got this far will tell us more, so this one asks for more.
        "form": {
            "h": "Na dërgo faqen tënde dhe ta bëjmë auditimin falas.",
            # {turnaround} 2 of 3.
            "lead": "Merr një PDF: çfarë e bën mirë faqja, ku janë boshllëqet," + NL +
                    "dhe çfarë do të rregullonim të parën, me radhë. Është yti" + NL +
                    "nëse na merr në punë ose jo, është shkruar në anglisht me një" + NL +
                    "përmbledhje të shkurtër në italisht ose në shqip po ta kërkosh, dhe" + NL +
                    "mbërrin {turnaround}.",
            "done_h": "U dërgua. Auditimi yt është rrugës.",
            # {turnaround} 3 of 3.
            # 5, sepse motori vlerëson 5 fusha. Shih shënimin në anglisht.
            "done": "Vlerëson 5 fusha, nga bazat teknike te mënyra si" + NL +
                    "qëndron përballë bizneseve që konkurrojnë me ty, dhe mbyllet" + NL +
                    "me atë që do të rregullonim të parën. PDF-ja mbërrin" + NL +
                    "{turnaround}. Nëse nuk ka mbërritur, shkruaj te {email}" + NL +
                    "dhe ta dërgojmë sërish.",
            "url_label": "Faqja jote",
            # An example, and read as one: the English "yourshop" is a word, so
            # the Albanian is a word too. The .al stays, because it is the TLD
            # an Albanian reader types.
            "url_placeholder": "dyqaniyt.al",
            "url_title": "Adresa jote e internetit, për shembull dyqaniyt.al",
            # The .field-err messages are read aloud when a field is invalid, so
            # every one of them says what to type, never what went wrong.
            "url_err": "Shkruaj adresën tënde të" + NL +
                       "internetit, si dyqaniyt.al.",
            "no_site_label": "Nuk kam ende një faqe",
            "no_site_hint": "Atëherë auditimi bëhet një plan për ta ndërtuar.",
            "name_label": "Biznesi yt",
            "name_err": "Emri me të cilin të" + NL +
                        "njohin klientët.",
            "optional": "opsionale",
            "category_label": "Me çfarë merresh",
            "category_hint": "Orë," + NL +
                             "parukeri, ngrohje. Na tregon me kë të të" + NL +
                             "krahasojmë.",
            "city_label": "Qyteti",
            "city_hint": "Që të kontrollojmë hartën" + NL +
                         "e duhur dhe profilet e duhura.",
            "owner_label": "Emri yt",
            "owner_err": "Auditimin ia drejtojmë" + NL +
                         "dikujt, prandaj na duhet një emër.",
            "email_label": "Email ose WhatsApp",
            "email_err": "Email ose WhatsApp, që auditimi të vijë.",
            "send": "Dërgoje",
            "alt": "Nuk të pëlqen të plotësosh formularë? Shkruaj te" + NL +
                   "{email} ose" + NL +
                   "<a href=\"{wa_href}\">na dërgo mesazh në WhatsApp</a>.",
            "fine": "I mbajmë emrin, email-in ose numrin, faqen dhe adresën nga ku" + NL +
                    "erdhe, vetëm për të bërë këtë auditim dhe për t'u përgjigjur. Formulari punon me" + NL +
                    "Web3Forms, dhe <a href=\"/privacy/\">njoftimi për privatësinë</a> rendit këdo tjetër që i përpunon. Një rresht te" + NL +
                    "{email_delete}" + NL +
                    "i fshin.",
        },
        "blocks": [
            ("p", "Auditimi mat 5 fusha të faqes dhe secilës i vë një notë me "
                  "100." + NL +
                  "<a href=\"/audit/\">Ja cilat janë</a>, dhe çfarë thotë PDF-ja "
                  "nën" + NL +
                  "secilën prej tyre."),

            ("h2", "Ose me email që i ka pyetjet tashmë të shkruara"),
            ("p", "Kjo hap aplikacionin tënd të email-it me një listë të shkurtër "
                  "pyetjesh" + NL +
                  "brenda. Përgjigju atyre që të përkasin, fshi pjesën tjetër. Sa më "
                  "shumë të" + NL +
                  "plotësosh, aq më e saktë është përgjigjja."),
            ("cta", "Hap email-in", "brief"),
            ("p", "Ose thjesht shkruaj te {email} me" + NL +
                  "fjalët e tua. Një paragraf mjafton."),

            ("h2", "WhatsApp"),
            ("p", "Më e lehtë për t'u shkruar se një email. Përgjigjemi {turnaround}, nga "
                  "e hëna në të shtunën."),
            # Word for word chrome_sq.WA_LABEL, which labels the same action in
            # the header on all 51 pages.
            ("cta", "Na shkruaj në WhatsApp", "whatsapp"),

            ("h2", "Njëzet minuta në telefon"),
            ("p", "Pa slide. Sill faqen dhe problemin. Nëse përgjigjja e ndershme është "
                  "se" + NL +
                  "nuk të duhemi, e merr gjatë telefonatës dhe jo në një ofertë tre "
                  "javë" + NL +
                  "më vonë."),
            ("cta", "Kërko një orar", "call"),

            ("h2", "Çfarë ndodh më pas"),
            ("p", "Shikojmë faqen tënde, konkurrentët e tu dhe çfarë kërkojnë njerëzit "
                  "para" + NL +
                  "se të përgjigjemi. Kjo është ajo që merr kohë, dhe prandaj përgjigjja "
                  "ia" + NL +
                  "vlen të lexohet."),
            ("p", "Pastaj merr një përgjigje të qartë: çfarë do të bënim, me çfarë "
                  "radhe, sa" + NL +
                  "kushton afërsisht, dhe nëse ia vlen fare. Vetëm pas kësaj, një ofertë "
                  "në" + NL +
                  "një faqe. Pa kontratë mujore nga e cila nuk del dot."),
        ],
        # Same heading as /systems/ in this file: it is chrome_sq.QUESTIONS.
        "faq_h": "Pyetje që ia vlen t'i bësh",
        "faq": [
            ("Prej sa kohësh e bëni këtë punë?",
             "{brand} është i ri. Puna është publike në vend që të tregohet: ka "
             "një" + NL +
             "faqe për çdo biznes për të cilin kemi punuar, dhe për të parin "
             "eksportin e" + NL +
             "plotë të Search Console, përfshirë shifrat e dobëta. Kjo është pjesa "
             "që" + NL +
             "mund ta verifikosh, dhe të thotë më shumë se një datë themelimi."),
            ("Çfarë i ndodh faqes sime nëse ndalojmë së punuari bashkë?",
             "E mban të gjithën. Domeni, kodi, hostimi dhe çdo llogari janë në "
             "emrin" + NL +
             "tënd që nga dita e parë, jo në tonin. Nuk ka asnjë dorëzim për t'u "
             "negociuar," + NL +
             "sepse asgjë nuk u mbajt ndonjëherë në emrin tonë për ty."),
            ("Kush e bën punën në të vërtetë?",
             "Personi që i përgjigjet mesazhit tënd të parë është personi që "
             "shkruan" + NL +
             "kodin. Asnjë account manager që bën ndërmjetësin, dhe asnjë i ri që "
             "mëson" + NL +
             "mbi faqen tënde."),
            ("Sa kushton?",
             "Një faqe interneti nis nga 400 €, dhe nga 1.600 € me funksione "
             "me porosi. SEO kushton 700 €, vetëm një herë, një logo 120 € dhe "
             "një katalog 40 € për çdo faqe, dhe <a href=\"/prices/\">faqja e "
             "çmimeve</a> thotë çfarë merr me secilin. Katër gjëra vendosin ku "
             "bie një faqe: sa faqe, sa gjuhë, nëse duhet të mbajë "
             "gjendje, rezervime ose pagesa, dhe nëse fotot dhe tekstet ekzistojnë "
             "tashmë. Çmimi i saktë vjen me planin, para se të nisë çdo punë. Meta ads nisin nga 400 € në muaj."),
        ],
        # "Detaje" is chrome_sq.ARIA_DETAILS.
        "aside": ("Detaje", [
            ("Studio", [
                ("p", "{brand}, Durrës, Shqipëri<br>" + NL +
                      "{email}<br>" + NL +
                      "<a href=\"{wa_href}\">WhatsApp</a>"),
            ]),
            ("Gjuhët", [
                ("p", "Anglisht, italisht, shqip."),
            ]),
            ("Para se të shkruash", [
                ("p", "Nuk kërkohet asgjë. Nëse e di tashmë sa buxhet ke, po ta "
                      "thuash" + NL +
                      "kursen një shkuarje-ardhje."),
            ]),
        ]),
        "cta": "Ose thjesht përshëndet.",
        "cta_note": "Një paragraf për atë që ofron mjafton për të nisur.",
    },
    # -------------------------------------------------------------- PRIVACY --
    {
        "url": "/privacy/",
     "src": "8cb8602a",
        "nav": "Privatësia",
        "title": "Njoftimi për privatësinë",
        "description": "Çfarë mbledh kjo faqe, pse, kush tjetër i përpunon, sa kohë i "
                       "mbajmë dhe si t'i fshish të dhënat e tua. Pa cookie, pa gjurmim.",
        "og_desc": "Pa cookie, pa gjurmim, dhe një rresht mjafton për t'i fshirë të dhënat e tua.",
        "h1": "Çfarë bëjmë me të dhënat e tua.",
        "standfirst": "Kjo faqe nuk vendos cookie dhe nuk gjurmon askënd. Mbajmë vetëm "
                      "atë që na dërgon, dhe kjo faqe tregon ku shkon.",
        "blocks": [
            ("h2", "Kush është përgjegjës"),
            ("p", "{brand}, studio për faqe interneti dhe kërkim me seli në Durrës, "
                  "Shqipëri, vendos si përdoren të dhënat e përshkruara këtu. Për çdo "
                  "gjë që lidhet me të dhënat e tua, shkruaj te {email_delete} ose në <a "
                  "href=\"{wa_href}\">WhatsApp</a>."),

            ("h2", "Çfarë mbledhim"),
            ("ul", ["<strong>Formulari i auditimit:</strong> adresa e faqes tënde, "
                    "emri i biznesit, zanati dhe qyteti, emri yt, email-i ose numri i "
                    "WhatsApp-it, dhe faqja e parë që hape në këtë sit.",
                    "<strong>Mesazhet</strong> që na dërgon me email ose në WhatsApp, "
                    "me çfarëdo që shkruan në to.",
                    "<strong>Regjistrat e serverit:</strong> si në çdo faqe interneti, "
                    "hostimi dhe rrjeti ynë shohin adresën IP dhe shfletuesin tënd kur "
                    "ngarkohet një faqe, për ta dërguar dhe për ta mbajtur të "
                    "sigurt."]),
            ("p", "Asgjë tjetër. Nuk ka cookie, statistika apo piksela reklamash, dhe "
                  "shkronjat e skriptet ngarkohen nga vetë kjo faqe. Faqja e parë që "
                  "hape qëndron në skedën e shfletuesit derisa ta mbyllësh, dhe na vjen "
                  "vetëm nëse e dërgon formularin."),

            ("h2", "Pse i përdorim"),
            ("ul", ["<strong>Për të bërë auditimin që kërkove dhe për të të "
                    "përgjigjur.</strong> Është një hap që e kërkove ti para çdo "
                    "marrëveshjeje, dhe kjo është baza ligjore.",
                    "<strong>Për ta mbajtur faqen në punë dhe të sigurt.</strong> Ky "
                    "është interesi ynë i ligjshëm, dhe i vetmi përdorim i regjistrave "
                    "të serverit.",
                    "<strong>Për të bërë punën,</strong> nëse pastaj na e beson."]),
            ("p", "Nuk i shesim të dhënat e tua, nuk i shtojmë në lista postare dhe nuk "
                  "i përdorim për reklama."),

            ("h2", "Kush tjetër i përpunon"),
            ("ul", ["<strong>Web3Forms</strong> (Indi) e merr formularin dhe na e "
                    "dërgon me email. Marrëveshja e saj për përpunimin e të dhënave i "
                    "lejon të mbajë një kopje deri në 3 vjet.",
                    "<strong>Cloudflare</strong> (Shtetet e Bashkuara) drejton domenin "
                    "dhe email-in tonë, i mban kërkesat për auditim në radhë derisa t'i "
                    "nisim, dhe shërben lidhjen te auditimi i përfunduar.",
                    "<strong>GitHub</strong> (Shtetet e Bashkuara) e hoston këtë faqe.",
                    "<strong>Google dhe Groq</strong> (Shtetet e Bashkuara) drejtojnë "
                    "modelet e AI që na ndihmojnë të analizojmë faqen tënde. Marrin "
                    "faqet e saj publike dhe emrin, zanatin e qytetin e biznesit, kurrë "
                    "emrin, email-in apo numrin tënd.",
                    "<strong>WhatsApp</strong> e bart bisedën nëse na shkruan atje, "
                    "sipas kushteve të veta.",
                    "<strong>Ofruesi ynë i email-it</strong> ruan mesazhet që "
                    "shkëmbejmë."]),
            ("p", "Disa prej tyre janë jashtë BE-së dhe Shqipërisë. Secili i përpunon "
                  "të dhënat e tua sipas kushteve të veta për përpunimin, dhe nëse na "
                  "pyet, të dërgojmë garancitë që vlejnë për secilin."),

            ("h2", "Sa kohë i mbajmë"),
            ("ul", ["<strong>Një kërkesë për auditim dhe auditimi i saj:</strong> deri "
                    "në 12 muaj nëse nuk vijon asnjë punë. Pastaj fshihen të dyja dhe "
                    "lidhja te auditimi nuk punon më.",
                    "<strong>Puna që bëjmë bashkë:</strong> sa të zgjasë, dhe më pas "
                    "vetëm ajo që ligji na detyron të mbajmë.",
                    "<strong>Mesazhet:</strong> fshihen bashkë me kërkesën ku bëjnë "
                    "pjesë, përveç nëse u bënë pjesë e një pune që bëmë bashkë.",
                    "<strong>Regjistrat e serverit:</strong> i mbajnë hostimi dhe rrjeti "
                    "ynë për periudhat e tyre të shkurtra të sigurisë."]),

            ("h2", "Të drejtat e tua"),
            ("p", "Mund të kërkosh të shohësh çfarë mbajmë për ty, ta korrigjosh, ta "
                  "fshish, të kufizosh ose të kundërshtosh përdorimin, dhe të marrësh "
                  "një kopje që ta çosh gjetiu. Shkruaj te {email_delete}. Përgjigjemi "
                  "brenda një muaji, dhe një rresht yti mjafton për të fshirë "
                  "gjithçka."),
            ("p", "Nëse mendon se kemi gabuar diçka, mund të ankohesh te autoriteti për "
                  "mbrojtjen e të dhënave ku jeton ose punon: në Shqipëri te <a "
                  "href=\"https://idp.al/\" target=\"_blank\" rel=\"noopener\">Komisioneri "
                  "për të Drejtën e Informimit dhe Mbrojtjen e të Dhënave Personale</a>, "
                  "në Itali te <a href=\"https://www.garanteprivacy.it/\" "
                  "target=\"_blank\" rel=\"noopener\">Garante per la protezione dei dati "
                  "personali</a>."),

            ("h2", "Fëmijët"),
            ("p", "Kjo faqe dhe auditimet e saj janë për biznese. Nuk mbledhim me "
                  "dijeni të dhëna për askënd nën 16 vjeç."),

            ("h2", "Ndryshimet në këtë njoftim"),
            ("p", "Kur ndryshon ajo që bëjmë me të dhënat e tua, ndryshon së pari kjo "
                  "faqe, dhe data në fund lëviz bashkë me të."),
        ],
        "aside": ("Detaje", [
            ("Kontakt", [
                ("p", "{brand}, Durrës, Shqipëri<br>" + NL +
                      "{email}<br>" + NL +
                      "<a href=\"{wa_href}\">WhatsApp</a>"),
            ]),
            ("Shih edhe", [
                ("links", [("/terms/", "Kushtet e përdorimit dhe të punës"), ("/start/", "Kontakt")]),
            ]),
        ]),
        "cta": "Diçka nuk është e qartë?",
        "cta_note": "Na pyet. E njëjta adresë u përgjigjet pyetjeve për të dhënat e tua "
                    "dhe për faqen tënde.",
    },
    # ---------------------------------------------------------------- TERMS --
    {
        "url": "/terms/",
     "src": "960da7ff",
        "nav": "Kushtet",
        "title": "Kushtet e përdorimit dhe të punës",
        "description": "Kushtet për përdorimin e kësaj faqeje dhe për punën me ne: për "
                       "kë punojmë, çfarë është auditimi falas, si bihet dakord për një "
                       "projekt dhe kujt i përket rezultati.",
        "og_desc": "Për kë punojmë, çfarë është auditimi dhe kujt i përket rezultati.",
        "h1": "Kushtet me të cilat punojmë.",
        "standfirst": "Të shkurtra me qëllim. Çdo gjë që nuk mbulohet këtu shkon në "
                      "planin e shkruar të projektit tënd, dhe ai plan është marrëveshja.",
        "blocks": [
            ("h2", "Kush e drejton këtë faqe"),
            ("p", "{brand}, studio për faqe interneti dhe kërkim me seli në Durrës, "
                  "Shqipëri, që e gjen te {email} dhe në <a "
                  "href=\"{wa_href}\">WhatsApp</a>. Të njëjtat kontakte u përgjigjen të "
                  "gjitha pyetjeve për këto kushte."),

            ("h2", "Për kë punojmë"),
            ("p", "Për biznese dhe profesionistë, për punën e tyre. Shërbimet tona u "
                  "ofrohen vetëm bizneseve, jo konsumatorëve."),

            ("h2", "Auditimi falas"),
            ("p", "Auditimi është mendimi ynë për faqen tënde dhe si gjendet ajo, "
                  "bazuar në atë që është publike ditën kur e bëjmë. Është falas, nuk "
                  "të detyron për asgjë dhe nuk premton pozicione, vizita apo shitje. "
                  "Mund ta refuzojmë një kërkesë, për shembull për një faqe që nuk "
                  "është biznes."),

            ("h2", "Si bihet dakord për një projekt"),
            ("p", "Para se të nisë çdo punë, merr një plan të shkruar me çmimin, çfarë "
                  "përfshin, raundet e ndryshimeve dhe datat. Puna nis kur e pranon me "
                  "shkrim, dhe nëse plani e këto kushte nuk përputhen, vlen plani."),
            ("p", "Shifrat në <a href=\"/prices/\">faqen e çmimeve</a> janë çmime "
                  "fillestare. Vlen çmimi i shkruar në planin tënd."),

            ("h2", "Ndryshimet dhe puna shtesë"),
            ("p", "Raundet e ndryshimeve në plan janë të përfshira. Çdo gjë përtej "
                  "tyre, ose e kërkuar pas dorëzimit, të ofertohet më parë dhe bëhet "
                  "vetëm kur bie dakord, me tarifën për orë në faqen e çmimeve."),

            ("h2", "Kujt i përket çfarë"),
            ("ul", ["<strong>Yti:</strong> domeni, përmbajtja dhe kodi i shkruar për "
                    "projektin tënd, nga dita e dorëzimit.",
                    "<strong>Yni:</strong> mjetet dhe pjesët që kishim para projektit "
                    "tënd ose që përdorim në shumë projekte. Ti ruan të drejtën e "
                    "përhershme t'i përdorësh në atë që ndërtuam për ty.",
                    "<strong>Të palëve të treta:</strong> shkronjat, libraritë dhe "
                    "shërbimet mbeten nën licencat e tyre, që i zgjedhim që ti të "
                    "vazhdosh t'i përdorësh.",
                    "<strong>Portofoli ynë:</strong> mund ta tregojmë punën e përfunduar "
                    "në këtë faqe. Na thuaj dhe e heqim tëndën."]),

            ("h2", "SEO mujore"),
            ("p", "SEO mujore ndalet në fund të çdo muaji, nëse na thua para se të nisë "
                  "muaji tjetër. Një kontratë vjetore zgjat gjithë vitin, prandaj kushton "
                  "më pak."),

            ("h2", "Çfarë nuk mund të premtojmë"),
            ("p", "Google, Meta dhe asistentët e AI drejtohen nga kompani të tjera dhe "
                  "ndryshojnë pa njoftim. Premtojmë punën e planit, të bërë me kujdes, jo "
                  "një pozicion në rezultatet e tyre. Përgjegjësia jonë për një projekt "
                  "kufizohet te shuma e paguar për të, përveç kur ligji nuk e lejon këtë "
                  "kufi."),

            ("h2", "Ajo që na dërgon"),
            ("p", "Konfirmon se tekstet, fotot dhe logot që na jep ke të drejtë t'i "
                  "përdorësh, dhe se faktet për biznesin tënd janë të vërteta. I "
                  "kontrollojmë pretendimet para se t'i publikojmë, dhe mund të "
                  "refuzojmë një që nuk e mbështesim dot."),

            ("h2", "Përdorimi i kësaj faqeje"),
            ("p", "Tekstet dhe figurat në këtë faqe janë tonat, përveç kur përmendet një "
                  "burim. Citimi i një pjese të shkurtër me lidhje kthimi është i "
                  "mirëpritur. Artikujt janë informacion i përgjithshëm, me datën kur u "
                  "shkruan, dhe jo këshillë ligjore, tatimore apo financiare."),

            ("h2", "Ligji dhe mosmarrëveshjet"),
            ("p", "Këto kushte ndjekin ligjin shqiptar. Nëse diçka shkon keq, përpiqemi "
                  "ta zgjidhim fillimisht duke folur, dhe nëse kjo nuk mjafton, vendos "
                  "gjykata e Durrësit."),
        ],
        "aside": ("Detaje", [
            ("Kontakt", [
                ("p", "{brand}, Durrës, Shqipëri<br>" + NL +
                      "{email}<br>" + NL +
                      "<a href=\"{wa_href}\">WhatsApp</a>"),
            ]),
            ("Shih edhe", [
                ("links", [("/privacy/", "Njoftimi për privatësinë"), ("/prices/", "Të gjitha çmimet")]),
            ]),
        ]),
        "cta": "I do këto kushte me shifrat e tua?",
        "cta_note": "Çdo plan që dërgojmë i përsërit me çmimin dhe datat e projektit "
                    "tënd. Fillon me auditimin falas ose me një mesazh.",
    },
]
