"""Copy for /it/systems/, /it/studio/ and /it/start/. It mirrors docs.py exactly.

Register is tu, everywhere: "il tuo sito", never "il Suo sito". glossary.BANNED
fails the build on "il Suo sito", "la Sua attività" and the polite imperatives,
and the rule is wider than its patterns.

THE SHAPE IS NOT NEGOTIABLE. i18n.same_shape() compares this file against
docs.py at import: same keys, same order, same list lengths, same tuple shapes.
A paragraph merged into the one above it is a crash naming the path, not a gap
somebody spots in a screenshot 3 weeks later.

The two conventions from docs.py hold here and are the only things a translator
has to remember about the markup:

- A newline is a soft wrap and nothing else. It says where the emitted line
  breaks; gen_docs.py adds every leading space. The wraps below are Italian
  wraps, not the English ones, because the sentences are different lengths now.
  Nothing breaks immediately after an elided apostrophe ("un'" + newline would
  render as "un' officina").
- A {token} names a fact stated once: {brand}, {turnaround},
  {email}, {email_delete}, {wa_href}. Written literally, never expanded, never
  moved into a different sentence than the English put it in. {turnaround} in
  particular is how /it/start/ promises one answer time in one place, and gate
  check 25 counts the 3 places it must appear: the standfirst, the offer and
  the confirmation panel.

The mail subjects and the brief are PLAIN TEXT with real accents. gen_docs.py
percent-encodes them, so "Cancella i miei dati" and "Ciao" arrive intact in a
stranger's mail client and nothing here is hand-encoded.

Terms come from glossary.TERMS and are not re-decided here: audit (never
"analisi del sito"), audit gratuito, software su misura (never
"personalizzato"), scheda Google, Durazzo. Where a string also exists in
chrome_it.py it is reused word for word, because the site has to read like one
person wrote it: "In sintesi", "Dettagli", "Vedi anche", "Le domande giuste",
"Siti web", "Scrivici su WhatsApp", "Home".
"""

# Stamps for the attributes that have no record to hold a "src" key.
# i18n.load() fails the build when the English is edited and this is not.
SRC = {
    "BRIEF": "c8537fba",
    "HOME_CRUMB": "8f3852d3",
}

NL = chr(10)

# The first crumb on every page, in the JSON-LD trail. "Home" is what an
# Italian breadcrumb says, and it matches chrome_it.CRUMB_HOME.
HOME_CRUMB = "Home"

# What each mailto: opens with. Plain text: the generator encodes it.
MAIL_SUBJECTS = {
    "src": "62a8f165",
    "delete": "Cancella i miei dati",
    "brief": "Richiesta per un progetto",
    "call": "Prenotare una chiamata",
}

# The prefilled email. The blank lines are the point: somebody answers under
# each heading and deletes the rest, which is a smaller ask than a blank page.
BRIEF = ("Ciao {brand}," + NL + NL +
         "Cosa vendiamo:" + NL + NL +
         "Dove sono i nostri clienti:" + NL + NL +
         "Il nostro sito:" + NL + NL +
         "Per cosa vogliamo farci trovare:" + NL + NL +
         "Cosa non funziona in questo momento:" + NL + NL +
         "Altro:" + NL + NL)

PAGES = [
    # -------------------------------------------------------------- SYSTEMS --
    {
        "url": "/systems/",
     "src": "ae5b7678",
        "nav": "Software su misura",
        # 37 characters against the 52 the title budget leaves once shell.head
        # appends " · minarank studio".
        # Mirrors the English, which took the cities on 2026-10-23.
        "title": "Software su misura, Durazzo e Italia",
        "description": "Magazzino, lavori, clienti e soldi in un posto solo. "
                       "Costruiamo il software su cui piccoli negozi e artigiani "
                       "lavorano davvero, in Albania e in Italia.",
        "og_desc": "In questo momento il sistema è un quaderno.",
        "schema": {
            "name": "Software su misura per le attività",
            "type": "Sviluppo di software su misura",
            "description": "Magazzino, lavori, clienti, soldi e report mensili in "
                           "un solo sistema, costruito attorno a un mestiere "
                           "preciso. Pannelli per pubblicare da soli, collegamenti "
                           "tra cassa e sito, e sistemi gestionali completi per "
                           "piccole attività.",
        },
        "h1": "Costruiamo software per magazzino, lavori, clienti e soldi.",
        "standfirst": "Un posto solo che apri al bancone o dal telefono, dove i numeri del mese sono già sommati.",
        "blocks": [
            ("lead", "Ogni attività ha già un sistema. Regge fino al giorno in cui ti "
                     "serve" + NL +
                     "un numero in fretta e l'unico modo per averlo è fermarti e "
                     "contare. In questo" + NL +
                     "momento quel sistema è un quaderno accanto alla cassa, un foglio "
                     "di calcolo" + NL +
                     "che qualcuno ha impostato 3 anni fa, un cassetto di scontrini, e "
                     "tanto" + NL +
                     "tenere a mente."),
            ("p", "Quello che costruiamo è lo stesso sistema, solo che a contare ci "
                  "pensa" + NL +
                  "l'app. Tu continui a lavorare come lavori. La differenza è che il "
                  "primo del" + NL +
                  "mese i numeri sono già lì."),

            ("h2", "Quale di questi è il tuo?"),
            # 55 words against check 47's 40 to 60, which has no per-language
            # allowance. "va in cerca di" became "cerca" in both halves: it kept
            # the English echo across the 2 sentences and paid for the 2 facts
            # the last one now carries. glossary.TERMS: software su misura,
            # Durazzo.
            ("p", "Nessuno cerca software su misura. La gente cerca la fine di "
                  "una" + NL +
                  "seccatura, e queste sono le 5 che sentiamo di più. Ognuna è "
                  "una" + NL +
                  "domanda a cui rispondi fermandoti a contare. Il sistema che "
                  "abbiamo" + NL +
                  "costruito per Iglisi Watch a Durazzo conta al posto tuo, su "
                  "50" + NL +
                  "pannelli, e non costa niente al mese."),
            ("ledger", [
                ("\"Non so cosa ho in magazzino finché non lo conto.\"",
                 "Così riordini quello che hai già nel retro e resti senza quello" + NL +
                 "che vende."),
                ("\"Non so chi mi deve dei soldi, né quanto.\"",
                 "È sparso tra un quaderno, un telefono, e quello che" + NL +
                 "ricordano 2 persone."),
                ("\"I lavori sono su un quaderno, e il quaderno è a casa.\"",
                 "Qualsiasi cosa ti chieda un cliente al telefono aspetta finché" + NL +
                 "non torni al bancone."),
                ("\"Le paghe mi portano via una serata, ogni mese.\"",
                 "Ore, giorni liberi e anticipi, sommati a mano, da registri che" + NL +
                 "tieni già."),
                ("\"Il sito dice che ce l'abbiamo. L'abbiamo venduto 3 settimane fa.\"",
                 "Qualcuno passa una serata a far quadrare 2 elenchi, oppure lo" + NL +
                 "scopre prima il cliente."),
            ]),
            # 2026-12-03: the five, as toggles that write the WhatsApp message (gen_docs builder).
            ("p", "Spunta quello che ti riguarda; il messaggio WhatsApp qui sotto lo elenca."),
            ("builder", {
                "groups": [
                    ("Cosa ti ostacola", True, ["Il magazzino da contare", "Chi mi deve soldi, e quanto", "I lavori su un quaderno", "Le buste paga a mano", "Un sito non aggiornato"]),
                    ("Il tuo mestiere", False, ["Un negozio", "Un'officina o riparazioni", "Un ufficio o servizi", "Altro"]),
                    ("Chi lo userebbe", False, ["Solo io", "Da 2 a 5 persone", "Più di 5"]),
                ],
                "prefill": "WA_SYSTEMS",
                "out_h": "Il tuo messaggio",
                "empty": "Ancora niente di scelto.",
                "hi": "Ciao minarank studio, vorrei parlare di un software per la mia attività:",
                "note": "Ti rispondiamo con cosa servirebbe, e il prezzo arriva dopo che abbiamo guardato.",
                "wa": "Mandalo su WhatsApp",
                "mail": "oppure per email",
                "subject": "Un software per la mia attività",
            }),

            ("h2", "Cosa costruiamo"),
            ("p", "Parti da quell'elenco e il software smette di essere misterioso. La "
                  "gente lo" + NL +
                  "chiama CRM, che vuol dire solo un posto unico che tiene tutto quello "
                  "che" + NL +
                  "l'attività sa e fa i conti al posto tuo. Cosa ci finisce dentro "
                  "dipende dal tuo" + NL +
                  "mestiere. Questi sono i lavori che di solito finisce per fare:"),
            ("ul", [
                "<strong>Magazzino e ricambi.</strong> Cosa hai, quanto è costato, "
                "cosa sta" + NL +
                "finendo, e una lista di riordino che si scrive da sola.",
                "<strong>Lavori o ordini.</strong> Chi ha portato cosa, di cosa ha "
                "bisogno," + NL +
                "cosa è stato promesso e quando, e cosa è in ritardo.",
                "<strong>Clienti.</strong> Chi sono, cosa hanno comprato, cosa ti" + NL +
                "devono, e come raggiungerli senza cercare in 3 telefoni.",
                "<strong>Soldi.</strong> Incassi, costi e utile tenuti in righe" + NL +
                "separate, così vedi quale parte dell'attività guadagna davvero.",
                "<strong>Ore del personale e paghe.</strong> Ore, giorni liberi e "
                "anticipi," + NL +
                "sommati per te alla fine del mese.",
                "<strong>Fornitori.</strong> Ordini partiti, cosa è arrivato, e cosa "
                "stai" + NL +
                "ancora aspettando.",
                "<strong>Report.</strong> Il mese su una pagina, stampabile, "
                "senza" + NL +
                "che nessuno resti fino a tardi a costruirlo.",
                "<strong>Il tuo sito, collegato.</strong> Vendi qualcosa al "
                "bancone" + NL +
                "e il sito smette di offrirlo. Pubblichi un prodotto nuovo dal "
                "telefono.",
            ]),

            ("h2", "Quello che abbiamo costruito e quali parti sono tue"),
            ("p", "<a href=\"/work/iglisi-watch/\">Iglisi Watch</a> a Durazzo gira su "
                  "un sistema" + NL +
                  "che abbiamo costruito noi. Ha 50 pannelli, contiene 443 misure a "
                  "magazzino" + NL +
                  "raggruppate in 25 schede, tiene i soldi in 5 righe separate, e "
                  "funziona senza" + NL +
                  "segnale in un retro dai muri spessi. Farlo girare non costa niente "
                  "al mese."),
            ("p", "<strong>Le parti che servono a ogni attività</strong> sono quelle "
                  "qui sopra:" + NL +
                  "lavori, magazzino, clienti, soldi, personale, report. Lo scheletro è "
                  "lo stesso" + NL +
                  "sia che tu ripari orologi, monti cucine o gestisca un forno."),
            ("p", "<strong>Le parti che sono solo loro</strong> sono una libreria di "
                  "riferimento" + NL +
                  "da 450 movimenti e uno strumento che misura la precisione di un "
                  "orologio con il" + NL +
                  "microfono del telefono. Quelle a te non serviranno. Ti servirà "
                  "l'equivalente per" + NL +
                  "il tuo mestiere, ed è quella la parte che progettiamo insieme a te."),

            ("h2", "Sulle parti con l'AI"),
            ("p", "Alcune schermate usano l'AI per riassumere una giornata o "
                  "leggere la" + NL +
                  "fattura di un fornitore da una foto. I numeri sono la parte da "
                  "guardare:" + NL +
                  "ogni cifra prodotta dal modello viene confrontata con i tuoi "
                  "dati veri" + NL +
                  "prima di arrivare allo schermo, e la riga viene scartata se "
                  "non" + NL +
                  "corrisponde."),
            ("p", "Un modello dichiara un totale che si è inventato. Questo non può."),
        ],
        # Identical to chrome_it.QUESTIONS, as in English.
        "faq_h": "Le domande giuste",
        "faq": [
            ("Non è a questo che serve un foglio di calcolo?",
             "Per un po' sì, e se un foglio di calcolo funziona allora tienilo." + NL +
             "Smette di funzionare quando serve a 2 persone insieme, quando vive" + NL +
             "su un solo portatile, o quando la risposta che ti serve richiede 20 "
             "minuti di ordinamenti."),
            ("Quanto costa tenerlo acceso?",
             "Il sistema descritto qui sopra non costa niente al mese. Costruiamo" + NL +
             "su infrastruttura gratuita, e la rotta pubblica ha un limite di "
             "richieste" + NL +
             "nel codice, così uno script impazzito non può consumarti il piano "
             "gratuito." + NL +
             "Un sistema molto usato prima o poi costa qualcosa, e il numero lo saprai "
             "prima che costruiamo."),
            ("La mia attività non c'entra niente con un negozio di orologi.",
             "Quasi nessuna c'entra. Un forno con le specialità del giorno, una" + NL +
             "boutique con le taglie, un'officina con i lavori e un rivenditore" + NL +
             "con pezzi unici hanno tutti la stessa forma di problema: qualcosa" + NL +
             "cambia, e diversi altri posti devono saperlo."),
            ("È mio?",
             "Sì. Il codice è tuo, gira sui tuoi account, ed è documentato" + NL +
             "così che qualcun altro possa riprenderlo in mano."),
        ],
        # "In sintesi" and "Vedi anche" are chrome_it.ARIA_GLANCE and
        # chrome_it.SIDE_ALSO, word for word.
        "aside": ("In sintesi", [
            ("Attivo oggi", [
                ("p", "Un sistema gestionale completo in un negozio di orologi a "
                      "Durazzo." + NL +
                      "Due negozi che pubblicano il proprio sito dal telefono. Una "
                      "cassa" + NL +
                      "collegata a un sito. Tutto questo non costa niente al mese."),
            ]),
            ("Vedi anche", [
                ("links", [("/work/", "Dove sono in funzione"),
                           ("/web-design/", "Siti web"),
                           ("/audit/", "Cosa misura l'audit gratuito"),
                           ("/sap/", "Sviluppo SAP")]),
            ]),
        ]),
        "cta": "Quale di quelle 5 è la tua?",
        "cta_note": "Dicci quella che ti dà più fastidio e ti diciamo cosa serve per "
                    "sistemarla.",
    },

    # ------------------------------------------------------------------ SAP --
    {
        "url": "/sap/",
     "src": "69c0dc36",
        "nav": "Sviluppo SAP",
        "title": "Sviluppatore SAP ABAP per S/4HANA",
        "description": "Uno sviluppatore SAP ABAP per S/4HANA ed ECC: nuovi processi, conversioni, interfacce, report e supporto. Da remoto, in italiano o in inglese, 20 € l'ora.",
        "og_desc": "ABAP per S/4HANA ed ECC, dallo sviluppo al go-live, a 20 € l'ora.",
        "schema": {"name": "Sviluppo SAP ABAP", "type": "Sviluppo SAP ABAP",
                   "description": "Sviluppo ABAP per SAP S/4HANA ed ECC: CDS e RAP, servizi OData, interfacce IDoc, EDI e API, report ALV e moduli, enhancement in SD, MM, PP e FI, migrazione dati e supporto dopo il go-live."},
        "code_h": "ABAP come si scrive oggi",
        "code_cap": "Un esempio: una CDS view entity sulle posizioni standard dei documenti di vendita di S/4HANA.",
        "h1": "Sviluppo ABAP per SAP S/4HANA ed ECC, a 20 € l'ora.",
        "standfirst": "Nuovi processi S/4HANA, il passaggio da ECC, le interfacce con i sistemi intorno a SAP e i report che i tuoi utenti continuano a chiedere.",
        "hero_cta": "Prenota un incontro con il consulente",
        "tags_label": "Sistemi, moduli e strumenti",
        "tags": ["S/4HANA", "ECC", "SD", "FI", "MM", "PP", "CDS", "RAP", "OData", "IDoc", "EDI", "ALV", "ATC", "Clean ABAP"],
        "blocks": [
            ("lead", "minarank studio scrive ABAP per SAP S/4HANA ed ECC: nuovi processi con CDS e RAP, la conversione da ECC, interfacce IDoc, EDI e API, report ALV e moduli, enhancement in SD, MM, PP e FI, migrazione dati e supporto dopo il go-live. Il lavoro è da remoto, in italiano o in inglese, a 20 € l'ora."),
            ("p", "Quasi mai il lavoro su SAP è un sistema nuovo. È un report che l'ufficio vendite ha già chiesto due volte, un'interfaccia con un partner, o un processo standard che va quasi bene. Quel lavoro si scrive in ABAP, ed è il lavoro che prendiamo in carico."),
            ("h2", "Cosa costruiamo in SAP?"),
            ("ul", [
                "<strong>Nuovi processi S/4HANA.</strong> Modelli dati CDS e business object RAP, esposti come servizi OData per i front-end e per le app fuori da SAP.",
                "<strong>Il passaggio da ECC.</strong> Codice custom riscritto in ABAP moderno con ABAP SQL e viste CDS, controllato con ATC e corretto prima del go-live.",
                "<strong>Interfacce.</strong> IDoc in entrata e in uscita su ALE, EDI con i partner, RFC e BAPI, REST e OData, e file in XML o JSON.",
                "<strong>Report e schermate.</strong> Report ALV, upload e download da Excel, transazioni module pool, Smart Forms e SAPscript.",
                "<strong>Processi standard, adattati.</strong> BAdI, user exit, BTE ed enhancement in SD, MM, PP e FI, con sostituzioni e validazioni FI per le regole di registrazione.",
                "<strong>Migrazione dati.</strong> Dati anagrafici e transazionali caricati con l'S/4HANA Migration Cockpit, LSMW e batch input.",
                "<strong>Supporto dopo il go-live.</strong> Incident e change request risolti alla causa con il debug, con trasporti, job in background, log e autorizzazioni in ordine.",
            ]),
            ("h2", "Chi fa il lavoro?"),
            ("p", "Lo sviluppatore che segue questo lavoro ha realizzato implementazioni S/4HANA greenfield, conversioni brownfield e supporto applicativo per grandi aziende, anche per clienti italiani, dal primo sviluppo fino al go-live e all'hypercare. Lavora a fianco dei consulenti funzionali e degli utenti, scrive ABAP a oggetti secondo le regole Clean ABAP con test unitari, e controlla il codice custom con ATC prima che venga trasportato."),
            ("p", "I progetti del suo CV, senza i nomi dei clienti:"),
            ("cards", [
                ("Implementazione S/4HANA greenfield", "Nuovi processi e strumenti per gli utenti", [
                    "Modelli di viste CDS e business object RAP, esposti come servizi OData.",
                    "Report ALV e strumenti di upload e download da Excel per gli utenti SD e MM.",
                    "Campi custom con la key user extensibility, poi cutover, go-live e hypercare.",
                ]),
                ("Conversione a S/4HANA (brownfield)", "Interfacce e partner", [
                    "IDoc in entrata e in uscita su ALE, con EDI verso partner esterni.",
                    "Integrazioni RFC, BAPI e REST con sistemi di terze parti.",
                    "Processi SD, MM e FI estesi con BAdI, user exit e BTE.",
                ]),
                ("Implementazione S/4HANA greenfield", "Dati e servizi", [
                    "Dati anagrafici e transazionali caricati con il Migration Cockpit, LSMW e BDC.",
                    "Servizi OData in SAP Gateway per i front-end e per chi li usa da fuori.",
                    "Oggetti DDIC, e job in background con log per PP e FI.",
                ]),
                ("Conversione a S/4HANA (brownfield)", "Codice e regole contabili", [
                    "Report custom riscritti in ABAP moderno con ABAP SQL e viste CDS.",
                    "Sostituzioni e validazioni FI per le regole di registrazione.",
                    "Enhancement impliciti ed espliciti, e interfacce su file in XML e JSON.",
                ]),
                ("Supporto applicativo (AMS)", "Incident e modifiche", [
                    "Incident e change request su SD, MM, PP e FI, risolti alla radice.",
                    "Report, transazioni module pool e applicazioni ALV, e Smart Forms adattati.",
                    "Controlli di autorizzazione, log e pianificazione dei job, utenti, ruoli e trasporti.",
                ]),
                ("Supporto applicativo (AMS)", "Qualità del codice", [
                    "Programmi legacy riscritti in ABAP a oggetti con test ABAP Unit.",
                    "Rilievi di ATC e Code Inspector corretti secondo Clean ABAP.",
                    "Problemi nei dati trovati nelle tabelle dei documenti SD e MM, e corretti.",
                ]),
            ]),
            ("h2", "Il tuo sito e SAP, da un posto solo"),
            ("p", "Quasi tutti fanno l'uno o l'altro. Noi costruiamo anche siti, negozi online e app, così il servizio OData dentro SAP e la pagina o l'app che lo legge sono fatti per stare insieme, con un solo posto a cui chiedere."),
            ("h2", "Come si paga?"),
            ("p", "20 € l'ora, contando le ore lavorate davvero. Una giornata di 8 ore costa 160 €. Prima di iniziare ricevi la stima in ore, e i progetti più grandi si possono concordare a pacchetti di giornate."),
            ("h2", "Qual è il lavoro?"),
            ("p", "Spunta quello che ti riguarda, e il consulente legge il messaggio prima dell'incontro."),
            ("builder", {
                "groups": [
                    ("Sistema", False, ["S/4HANA", "ECC", "Conversione da ECC a S/4HANA"]),
                    ("Moduli", True, ["SD", "FI", "MM", "PP"]),
                    ("Il lavoro", True, ["Nuovo sviluppo", "Interfaccia (IDoc, EDI, API)", "Report o stampa", "Modifica a un processo standard", "Migrazione dati", "Supporto e incident"]),
                    ("Dimensione", False, ["Qualche ora", "Qualche giorno", "Qualche settimana", "Non lo so ancora"]),
                ],
                "prefill": "WA_MEETING",
                "out_h": "Il tuo messaggio",
                "empty": "Ancora niente di scelto.",
                "hi": "Ciao minarank studio, vorrei prenotare un incontro con il consulente SAP per questo lavoro:",
                "note": "La stima in ore arriva dopo l'incontro.",
                "wa": "Prenota l'incontro su WhatsApp",
                "mail": "oppure per email",
                "subject": "Lavoro SAP",
            }),
        ],
        "faq_h": "Domande prima di una call",
        "faq": [
            ("Potete lavorare nel nostro sistema da remoto?", "Sì, con l'accesso che ci dà il vostro team basis: una VPN o una connessione SAP GUI e un utente con i ruoli che servono al lavoro."),
            ("Quali versioni di SAP?", "S/4HANA ed ECC, compresa la conversione dall'una all'altra."),
            ("Quali moduli?", "SD, MM, PP e FI, con SD e FI i più approfonditi."),
            ("In quali lingue?", "Italiano e inglese, per scritto e nelle call, e ha già lavorato con clienti italiani."),
        ],
        "aside": ("In sintesi", [
            ("La tariffa", [("p", "20 € l'ora, da remoto. Una giornata di 8 ore costa 160 €.")]),
            ("Vedi anche", [("links", [("/systems/", "Software su misura"), ("/prices/", "Tutti i prezzi"), ("/blog/abap-code-after-sap-ecc/", "Il tuo codice ABAP dopo ECC"), ("/start/", "Inizia un progetto")])]),
        ]),
        "cta": "Raccontaci il tuo sistema SAP.",
        "cta_note": "La versione, i moduli e il lavoro da fare. Fissiamo una call, e dopo arriva la stima in ore.",
    },

    # --------------------------------------------------------------- STUDIO --
    {
        "url": "/studio/",
     "src": "efd08219",
        "nav": "Studio",
        "title": "Come lavoriamo",
        "description": "Come lavoriamo: prove prima delle opinioni, un documento "
                       "chiaro, fatto in casa, e le cose che ti diciamo gratis anche "
                       "quando ci costano il lavoro.",
        "og_desc": "Tutto quello che c'è qui è scritto per essere contestato.",
        "schema": {
            "knows_about": ["Ottimizzazione per i motori di ricerca",
                            "Ricerca locale",
                            "Ottimizzazione per i motori generativi", "Web design",
                            "Pubblicità su Meta", "Sviluppo di software su misura",
                            "Progettazione di loghi", "Impaginazione di cataloghi prodotti"],
        },
        # The comma the English keeps before "and" is dropped: Italian does not
        # need it, and check 20 has no Italian verb list, so a verbless-looking
        # heading with a comma in it would warn for a reason that is grammar.
        "facts_h": "Lo studio, in breve",
        "facts_more": "I lavori",
        "facts": [["Sede", "Durazzo, Albania"], ["Lavora in", "inglese, italiano e albanese"], ["Siti di clienti online", "{clients}"], ["Siti web", "da {site_from}"], ["Canone mensile per un sito", "Nessuno"]],
        "h1": "Come lavoriamo e cosa non facciamo.",
        "standfirst": "Tutto quello che c'è qui è scritto per essere" + NL +
                      "contestato. Se non sei d'accordo con qualcosa, probabilmente non "
                      "siamo lo" + NL +
                      "studio giusto per te.",
        "blocks": [
            ("lead", "{brand} lavora su ricerca, ricerca AI, siti, pubblicità e" + NL +
                     "il software dietro tutto questo, per piccole attività in Albania, "
                     "in Italia e" + NL +
                     "ovunque il lavoro abbia senso."),

            ("h2", "Le prove prima delle opinioni"),
            ("p", "Ogni lavoro parte dalla scansione del sito, dal codice, dai "
                  "concorrenti e da" + NL +
                  "quello che la gente digita davvero. Le opinioni costano poco e in "
                  "questo settore" + NL +
                  "ne ha diverse chiunque. Preferiamo mostrarti i dati che ci hanno "
                  "fatto cambiare idea."),

            ("h2", "Un documento, in parole semplici"),
            ("p", "Cosa cambieremmo, in che ordine, e perché conta. Se serve un "
                  "glossario per" + NL +
                  "leggerlo, è scritto male. Devi poterlo dare in mano a qualcuno che "
                  "non lavora" + NL +
                  "nel marketing e vedere che riesce a seguirlo."),

            ("h2", "Lo costruiamo noi"),
            ("p", "Pagine, schema, creatività, software. Niente passa a terzi che "
                  "perdono 3" + NL +
                  "settimane e metà dell'intenzione, e niente passa a un junior mentre "
                  "tu continui" + NL +
                  "a pagare tariffe da senior."),

            ("fig", {"src": "/assets/plates/vila-flamuri-home.webp", "w": 900, "h": 453,
                     "id": "",
                     "alt": "La homepage di Vila Flamuri, una fotografia della villa dietro cespugli fioriti accanto a una barra che chiede le date di arrivo",
                     "caption": "Il sito di Vila Flamuri: progettato, scritto e costruito da noi, in 3 lingue."}),
            ("h2", "Numeri che sono veri"),
            ("p", "Riportiamo cosa si è mosso e cosa no. Un mese in cui non è migliorato "
                  "niente" + NL +
                  "viene riportato come un mese in cui non è migliorato niente, con "
                  "quello che" + NL +
                  "stiamo cambiando per questo."),

            ("h2", "Cosa ti diciamo gratis"),
            ("p", "Se il tuo budget pubblicitario è troppo piccolo per valere la "
                  "gestione, lo" + NL +
                  "diciamo invece di prenderlo. Se la tua piattaforma rende impossibili "
                  "le" + NL +
                  "correzioni necessarie, lo senti prima di pagare un mese di "
                  "aggiramenti. E se la" + NL +
                  "risposta onesta è che ti serve un'offerta migliore e non un marketing "
                  "migliore," + NL +
                  "è quella la risposta che avrai. È quella che ci costa il lavoro "
                  "più" + NL +
                  "spesso."),

            ("h2", "Lingue"),
            ("p", "Inglese, italiano e albanese. Il lavoro arriva nella lingua in cui "
                  "cercano i" + NL +
                  "tuoi clienti, che per la maggior parte dei nostri clienti non è "
                  "l'inglese."),

            ("p", "Non devi crederci sulla parola. {brand} è presente "
                  "su {listings}," + NL +
                  "che gestisce qualcun altro, e un profilo che non "
                  "controlliamo vale" + NL +
                  "più di un distintivo disegnato da noi."),
            ("who", "Scritto e costruito a" + NL +
                    "Durazzo. Le domande vanno a {email}."),
        ],
        "faq_h": "Le domande che ci fanno",
        "faq": [
            ("Possiamo parlare con qualcuno per cui avete lavorato?",
             "Sì. Chiedi e ti presentiamo il cliente la cui situazione "
             "somiglia di" + NL +
             "più alla tua. Il lavoro è pubblico comunque: ognuno di loro ha "
             "una" + NL +
             "pagina qui che dice cosa è cambiato e cosa no."),
            ("Dobbiamo essere a Durazzo?",
             "No. Quasi tutto succede dentro un browser e un documento, e "
             "diversi" + NL +
             "clienti non sono mai stati nella stessa stanza con noi. Se sei "
             "vicino," + NL +
             "veniamo da te, perché vedere il posto di solito cambia il piano. "
             "<a href=\"/blog/hiring-a-studio-abroad/\">Assumere uno studio in "
             "un altro paese</a> è scritto per intero, compreso quando la "
             "scelta vicina è semplicemente quella giusta."),
            ("E se qualcuno se ne occupa già?",
             "Tienilo, e prendi l'audit come secondo parere. Se quello che sta" + NL +
             "facendo funziona, ne hai la prova per iscritto. Se non funziona, "
             "hai" + NL +
             "una lista su cui può lavorare. Nessuna delle due risposte ti "
             "obbliga" + NL +
             "a chiamarci."),
            ("Cosa succede se diventiamo troppo grandi per voi?",
             "Succede, ed è il tipo di problema buono. Quando a un'azienda "
             "serve" + NL +
             "specialisti che noi non abbiamo, lo diciamo "
             "invece" + NL +
             "di tirare la corda e sperare. Passare il lavoro con ordine fa "
             "parte" + NL +
             "del mestiere."),
        ],
        "cta": "Comincia da una conversazione.",
        "cta_note": "Niente slide, nessuna proposta finché non la vuoi.",
    },

    # ---------------------------------------------------------------- AUDIT --
    # "In sintesi" e "Vedi anche" sono chrome_it.ARIA_GLANCE e
    # chrome_it.SIDE_ALSO, parola per parola. "Minafy" e "PDF" restano in
    # inglese: sono nomi propri, elencati in glossary.KEEP_ENGLISH.
    {
        "url": "/audit/",
     "src": "9318d2dd",
        "nav": "L'audit",
        # 30 caratteri sui 52 che il budget lascia dopo " · minarank studio".
        "title": "Cosa misura l'audit gratuito",
        "description": "L'audit gratuito, spiegato: le 5 cose che misuriamo sul "
                       "sito che hai già, cosa torna indietro nel PDF, e quanto "
                       "costa chiederlo.",
        "og_desc": "Mandaci l'indirizzo. Nient'altro.",
        "schema": {
            "name": "Audit gratuito del sito",
            "type": "Audit di siti web",
            "description": "Un audit gratuito di un sito esistente: velocità e "
                           "sicurezza, cosa dicono le pagine, visibilità dentro "
                           "gli assistenti AI, presenza locale e chiarezza alla "
                           "prima visita, ognuna con un voto su 100 e un PDF con "
                           "le correzioni in ordine.",
        },
        "h1": "Misuriamo il sito che hai già.",
        "standfirst": "Mandaci l'indirizzo e nient'altro. L'audit torna" + NL +
                      "{turnaround}: cosa funziona nel sito, dove stai perdendo "
                      "clienti," + NL +
                      "e cosa sistemeremmo per primo.",
        # 4 campi contro i 6 di /start/. Nessun mestiere e nessuna citta: lo
        # dice l'aside di questa pagina, l'indirizzo e tutto quello che
        # chiediamo. Ogni frase e scritta da zero, non accorciata da /start/.
        "form": {
            "h": "Chiedi il tuo audit.",
            "lead": "L'indirizzo, il tuo nome, e dove mandare il PDF." + NL +
                    "Il modulo e tutto qui.",
            "done_h": "Inviato. Non serve altro.",
            "done": "Passa da una persona prima di arrivare a te." + NL +
                    "Aspetta il PDF {turnaround}.",
            "url_label": "Il tuo indirizzo web",
            "url_placeholder": "iltuonegozio.it",
            "url_title": "Il tuo indirizzo web, tipo iltuonegozio.it",
            "url_err": "Ci serve l'indirizzo." + NL +
                       "Tipo iltuonegozio.it.",
            "no_site_label": "Non ne ho ancora uno",
            "no_site_hint": "Allora ne progettiamo uno.",
            "owner_label": "Il tuo nome",
            "owner_err": "Dicci a chi va" + NL +
                         "intestato.",
            "email_label": "Email o WhatsApp",
            "email_err": "Dove arriva il PDF: email o WhatsApp.",
            "send": "Mandalo",
            "alt": "Preferisci scrivere? {email}," + NL +
                   "oppure <a href=\"{wa_href}\">WhatsApp</a>.",
            "fine": "Teniamo l'indirizzo, il tuo nome, la tua email o il tuo numero e la pagina da cui" + NL +
                    "sei arrivato, per fare l'audit e risponderti. Il modulo passa da Web3Forms, e" + NL +
                    "<a href=\"/privacy/\">l'informativa sulla privacy</a> dice chi altro li tratta. Una riga a {email_delete}" + NL +
                    "cancella tutto.",
        },
        "blocks": [
            ("lead", "È gratis e non ha nulla attaccato. Quasi tutto quello che "
                     "trova sta" + NL +
                     "dietro al design e non dentro: se chi nella tua città cerca "
                     "quello che" + NL +
                     "vendi arriva davvero, e se resta una volta arrivato."),

            ("h2", "Chiedilo prima tu"),
            # The visitor checks for themselves whether the assistants name them.
            # #T and #C are the two inputs; the links are navigation the visitor
            # chooses, so nothing is fetched (rule 30). The defaults are only an
            # example question, never a claim about any client.
            ("ask", {
                "lead": "Scrivi cosa vendi e la tua città. Ogni link apre l'assistente con la" + NL +
                        "domanda già fatta, e questa pagina resta aperta.",
                "trade_label": "Cosa vendi",
                "trade_default": "riparazione orologi",
                "city_label": "La tua città",
                "city_default": "Durazzo",
                "q": "Chi mi consigli per #T a #C?",
                "chatgpt": "Chiedi a ChatGPT",
                "perplexity": "Chiedi a Perplexity",
                "google": "Chiedi a Google",
                "maps": "Guarda la mappa",
                # Dated and self-checked (rule 23): the owner asked all 3 on this date.
                "proof": "Verificato il 7 ottobre 2026: ChatGPT, Perplexity e Google nominano tutti <a href=\"/work/iglisi-watch/\">Iglisi Watch</a>, un negozio che seguiamo. Provalo.",
                "after": "Non ti nomina, o nomina prima un concorrente? L'audit ti dice perché," + NL +
                         "e il modulo è in fondo alla pagina.",
            }),

            ("h2", "Cosa misuriamo"),
            ("ledger", [
                ("Velocità e sicurezza",
                 "Se il sito si apre in fretta da telefono con i dati mobili, se è "
                 "sicuro," + NL +
                 "e se qualcosa dentro è rotto. Quasi tutti i tuoi visitatori sono "
                 "al" + NL +
                 "telefono, sotto rete, fermi per strada."),
                ("Cosa dicono davvero le tue pagine",
                 "Se Google capisce cosa vendi e in che città sei dalla pagina "
                 "stessa, o se" + NL +
                 "deve indovinare. Titoli, intestazioni, le parole sulla pagina, e "
                 "la" + NL +
                 "descrizione sotto che legge solo una macchina."),
                ("Se gli assistenti ti trovano",
                 "Oggi la gente chiede a ChatGPT quello che prima scriveva su "
                 "Google. Noi" + NL +
                 "chiediamo del tuo mestiere nella tua città e guardiamo se esci "
                 "nella" + NL +
                 "risposta, e se il tuo sito è leggibile per chi quella risposta la "
                 "scrive."),
                ("La tua presenza nella tua città",
                 "La scheda sulla mappa, gli orari, il numero di telefono e le "
                 "recensioni, e" + NL +
                 "se tutti dicono la stessa cosa. Di solito no, ed è quel "
                 "disaccordo a tenere" + NL +
                 "un negozio fuori dal risultato sulla mappa."),
                ("I primi 5 secondi",
                 "Se chi arriva sul sito capisce cosa fai, dove sei e come "
                 "raggiungerti," + NL +
                 "prima di decidere di andarsene. Questa è quella che un titolare "
                 "può" + NL +
                 "controllare da solo, e quasi nessuno lo fa."),
            ]),

            ("h2", "Cosa torna indietro"),
            ("ul", [
                "<strong>Un voto su 100 per ognuna delle 5</strong>, con accanto "
                "quanta parte" + NL +
                "di quell'area siamo davvero riusciti a controllare.",
                "<strong>Le lacune, in parole semplici</strong>, ognuna con quanto "
                "ti sta" + NL +
                "costando. Se un audit ha bisogno di un glossario, è scritto male.",
                "<strong>Cosa sistemeremmo per primo</strong>, in ordine, con le "
                "cose da poco" + NL +
                "dette da poco. Un piano, non 60 problemi senza una priorità.",
                "<strong>Come stai rispetto alla concorrenza</strong>: le attività "
                "che escono" + NL +
                "quando qualcuno cerca quello che vendi, e cosa fanno loro che tu "
                "non fai.",
            ]),

            ("fig", {"src": "/assets/proof/sample-audit.webp", "w": 1200, "h": 1218,
                     "id": "sample",
                     "alt": "Una pagina di audit con 5 punteggi su 100: salute tecnica 80, SEO on-page 90, visibilità AI 90, presenza locale 87, UX e conversione 66, e una tabella che confronta ognuno con l'audit precedente",
                     "caption": "Una pagina dell'audit di un negozio che seguiamo, fatto il 30 agosto 2026: i 5 punteggi, e i 2 scesi rispetto all'audit precedente."}),
            ("h2", "I problemi che ti bruciano la pubblicità in silenzio"),
            ("p", "Puoi pagare il clic e perdere lo stesso il cliente appena "
                  "arriva. Una pagina" + NL +
                  "che ci mette 6 secondi ad aprirsi da telefono. Un pulsante di "
                  "contatto che" + NL +
                  "non porta da nessuna parte. 3 numeri di telefono diversi sparsi "
                  "per internet," + NL +
                  "così la mappa ne mostra uno e il sito un altro."),
            ("p", "Niente di tutto questo esce in un pannello di pubblicità. Esce "
                  "come soldi" + NL +
                  "spesi e nessuno che chiama. L'audit lo nomina, nell'ordine in "
                  "cui lo" + NL +
                  "sistemeremmo."),

            ("h2", "Il motore è nostro e si chiama Minafy"),
            ("p", "Non abbiamo comprato l'audit da uno scaffale per metterci sopra "
                  "il nostro" + NL +
                  "nome. Minafy è software scritto da noi. Legge il sito, lo "
                  "misura, controlla" + NL +
                  "dove si posiziona l'attività e come compare dentro gli "
                  "assistenti AI, poi" + NL +
                  "scrive la bozza del report. Ogni report lo legge una persona "
                  "prima che parta."),
            ("p", "Non ha il permesso di inventare un numero. Dove qualcosa non si "
                  "è potuto" + NL +
                  "misurare, una scheda che non siamo riusciti a raggiungere o un "
                  "controllo che" + NL +
                  "il sito ha rifiutato, il report scrive <strong>non "
                  "valutato</strong> invece di darti" + NL +
                  "zero, e ogni sezione stampa quanta parte abbiamo visto. Un voto "
                  "costruito su" + NL +
                  "metà delle prove deve dirlo."),

            ("h2", "Quanto costa"),
            ("p", "Niente. Il PDF resta tuo che tu ci assuma o no. Se la risposta "
                  "onesta è che" + NL +
                  "il sito va bene e i tuoi soldi servono da un'altra parte, è "
                  "quello che" + NL +
                  "ci troverai scritto."),
        ],
        "faq_h": "Prima di mandarlo",
        "faq": [
            ("Devo darvi accesso a qualcosa?",
             "No. Solo l'indirizzo del sito. Misuriamo tutto da fuori, come lo "
             "vedono un" + NL +
             "cliente e un motore di ricerca."),
            ("E se non ho ancora un sito?",
             "Allora diventa un piano per farne uno. Per cosa si posiziona la "
             "concorrenza," + NL +
             "cosa cerca la gente vicino a te, e cosa dovrebbe dire il sito per "
             "rispondere" + NL +
             "a quelle ricerche."),
            ("È lo stesso di un punteggio gratuito di uno strumento online?",
             "No. Quelli danno un voto a una pagina su una lista di controllo in "
             "20 secondi." + NL +
             "Questo legge tutto il sito, controlla le tue schede e la tua "
             "concorrenza, chiede" + NL +
             "agli assistenti del tuo mestiere, e lo legge una persona prima che "
             "parta."),
            ("Poi mi chiama qualcuno?",
             "No. Il report finisce con cosa faremmo e più o meno quanto costa. "
             "Se ne vuoi" + NL +
             "parlare scrivi tu a {email}," + NL +
             "non il contrario."),
        ],
        "aside": ("In sintesi", [
            ("Cosa non ci serve", [
                ("p", "Nessuna password, nessun accesso alle statistiche, "
                      "nessuna" + NL +
                      "telefonata prima. Ti chiediamo solo l'indirizzo."),
            ]),
            ("Vedi anche", [
                ("links", [("/start/", "Inizia invece un progetto"),
                           ("/systems/", "Software su misura"),
                           ("/work/", "Dove sono in funzione i nostri lavori")]),
            ]),
        ]),
        "cta": "Sei sceso oltre il modulo?",
        "cta_note": "Vuole l'indirizzo, un nome e un'email. Nient'altro.",
    },

    # --------------------------------------------------------------- PRICES --
    {
        "url": "/prices/",
     "src": "bdd38bad",
        "nav": "Prezzi",
        "title": "Prezzi 2027: siti web, SEO, loghi, cataloghi",
        "description": "I prezzi del 2027, in euro: siti web da 400 €, con funzioni su "
             "misura da 1.600 €, SEO 700 € una tantum, Meta ads da 400 € al "
             "mese, logo 120 €.",
        "og_desc": "Siti web da 400 €, SEO 700 € una tantum, Meta ads da 400 € al "
             "mese, un logo 120 €.",
        "h1": "Quanto costano siti, SEO, loghi e cataloghi nel 2027.",
        "standfirst": "Qui è tutto in euro. Scegli cosa ti serve e il prezzo si somma "
             "mentre scegli.",
        "board": {"h": "Cosa ti serve?",
              "site_h": "Un sito web",
              "tiers": [("Un sito semplice",
                         "Circa cinque pagine in una lingua: cosa vendi, dove "
                         "sei, quando sei aperto, e un pulsante che apre "
                         "WhatsApp.",
                         []),
                        ("Più pagine o più lingue",
                         "Una pagina per ogni servizio o prodotto. Albanese, "
                         "italiano e inglese sono scritti ognuno per chi cerca "
                         "in quella lingua.",
                         []),
                        ("Fatto per il tuo mestiere",
                         "Fino a tre lingue, con funzioni che abbiamo già "
                         "costruito per altri mestieri:",
                         ["un negozio con un pannello sul telefono",
                          "un sito immobiliare con ricerca e mappa",
                          "richieste di prenotazione per appartamenti",
                          "un sistema per riparazioni e magazzino",
                          "un profilo aziendale con un PDF",
                          "un'app per corsi con lezioni e test"])],
              "none": "Nessun sito",
              "add_h": "Da aggiungere",
              "adds": [("SEO",
                        "una volta",
                        "I difetti del sito, quello che dice ogni pagina, e la "
                        "tua scheda Google."),
                       ("SEO mensile",
                        "al mese",
                        "Difetti corretti appena compaiono, la scheda aggiornata, pagine "
                        "migliorate, e una nota ogni mese. 3.000 € per un anno."),
                       ("Scheda Google",
                        "una volta",
                        "Categorie, servizi, orari, foto e le domande che la "
                        "gente fa. La SEO la comprende già."),
                       ("Un logo",
                        "",
                        "File vettoriali per la stampa, e una versione piccola "
                        "per la scheda del browser."),
                       ("Un catalogo",
                        "a pagina",
                        "Impaginato dal tuo elenco prodotti e dalle tue foto, "
                        "per il tipografo e per il telefono."),
                       ("Meta ads",
                        "al mese",
                        "La gestione. Il budget va da te a Meta e non passa "
                        "mai da noi.")],
              "from": "da",
              "pages": "{n} pagine",
              "pages_l": "Numero di pagine",
              "sum_h": "Il tuo progetto",
              "empty": "Ancora niente.",
              "total": "Da {n}",
              "month": "e da {n} al mese",
              "month_only": "Da {n} al mese",
              "note": "La cifra esatta è per iscritto prima che inizi il "
                      "lavoro.",
              "wa": "Mandalo su WhatsApp",
              "mail": "oppure per email",
              "hi": "Ciao minarank studio, vorrei un prezzo per:",
              "subject": "Prezzo per un progetto"},
        "blocks": [("h2",
               "Cosa c'è in ogni prezzo?"),
              ("ul",
               ["<strong>La cifra per iscritto</strong> prima che inizi il "
                "lavoro.",
                "<strong>Tre giri di modifiche.</strong> Mandaci tutto quello "
                "che vuoi cambiare in un solo messaggio, per tre volte. Il "
                "quarto giro ha un prezzo prima che lo cominciamo.",
                "<strong>Nessun canone mensile</strong> per il sito. Il "
                "dominio si rinnova una volta l'anno.",
                "<strong>Modifiche dopo la consegna: 25 € l'ora,</strong> "
                "solo quando le chiedi. Nessun abbonamento.",
                "<strong>Un acconto stabilito per ogni progetto,</strong> "
                "scritto accanto al prezzo prima di iniziare.",
                "<strong>È tua proprietà.</strong> Il dominio, il codice e i "
                "contenuti sono tuoi."]),
              ("h2",
               "Cosa ci mandi tu?"),
              ("p",
               "La data di consegna si conta dal giorno in cui è arrivato "
               "tutto questo."),
              ("ul",
               ["<strong>I testi,</strong> o i fatti da cui li scriviamo: "
                "servizi, prezzi, orari, contatti.",
                "<strong>Le foto</strong> del tuo posto, del tuo lavoro e dei "
                "tuoi prodotti.",
                "<strong>Il file del logo,</strong> se ne hai uno.",
                "<strong>L'accesso al dominio,</strong> se è già tuo.",
                "<strong>Una persona che decide,</strong> così ogni modifica "
                "arriva da una parte sola."]),
              ("h2",
               "Quali funzioni su misura abbiamo già costruito?"),
              ("p",
               "Sono tutte online sui siti dei clienti, quindi puoi provarne "
               "una prima di chiederne una simile."),
              ("ul",
               ["<strong>Un pannello sul telefono del titolare.</strong> <a "
                "href=\"/work/victoria-boutique/\">Victoria Boutique</a> e <a "
                "href=\"/work/intimo-bruna/\">Intimo Bruna</a> aggiungono, "
                "cambiano e tolgono i capi da sole.",
                "<strong>Ordini su WhatsApp.</strong> Dalle pagine prodotto di "
                "Intimo Bruna la chat si apre con l'articolo già scritto.",
                "<strong>Richieste di prenotazione.</strong> <a "
                "href=\"/work/vila-flamuri/\">Vila Flamuri</a> chiede le date, "
                "gli ospiti e l'età dei bambini, poi scrive il messaggio al "
                "posto loro.",
                "<strong>Ricerca, mappa e preferiti.</strong> <a "
                "href=\"/work/census-properties/\">Census Properties</a> ha "
                "tutti e tre, con i prezzi in euro, lek o dollari.",
                "<strong>Calcolatori.</strong> Census Properties ne ha 4 per "
                "lingua, e ogni cifra al loro interno ha una data oppure è "
                "segnata come non confermata.",
                "<strong>Magazzino che segue il bancone.</strong> Un orologio "
                "venduto in negozio lascia il sito di <a "
                "href=\"/work/iglisi-watch/\">Iglisi Watch</a> circa un minuto "
                "dopo.",
                "<strong>Pagine progetto, video e presentazione "
                "aziendale.</strong> <a href=\"/work/toni-konstruksion/\">Toni "
                "Konstruksion</a> mostra i suoi edifici con le superfici, si "
                "apre sul proprio video dal drone e ha un PDF in ogni lingua."]),
              ("h2",
               "Quanto costa la SEO da noi?"),
              ("p",
               "La SEO costa 700 €, una volta sola. Comprende i difetti del "
               "sito, quello che dice ogni pagina, e la tua scheda Google con "
               "categorie, servizi, orari e foto. <a href=\"/seo/\">Come si fa "
               "quel lavoro</a> ha una pagina sua."),
              ("p",
               "La SEO mensile costa 300 €, con o senza il primo lavoro. Correggiamo quello che mostra "
               "Search Console, teniamo aggiornata la tua scheda Google e "
               "miglioriamo le pagine su cui la gente già ti trova. Ogni mese "
               "ricevi una breve nota su cosa si è mosso e cosa no, e puoi "
               "smettere in qualsiasi mese."),
              ("p",
               "Un contratto di un anno costa 3.000 €, due mesi in meno del "
               "pagamento mese per mese, e vale per tutto l'anno. Pagine nuove e altri testi hanno un "
               "preventivo quando li vuoi."),
              ("p",
               "La scheda Google da sola, senza il sito, parte da 80 €."),
              ("h2",
               "Quanto costa un logo?"),
              ("p",
               "Un logo costa 120 €. Ricevi i file vettoriali, nitidi in "
               "stampa a qualsiasi misura, e una versione più piccola che "
               "resta leggibile nella scheda del browser. <a "
               "href=\"/blog/what-a-small-business-logo-has-to-do/\">Le prove "
               "che un logo deve superare</a> sono scritte per esteso, con tre "
               "disegnati da noi."),
              ("h2",
               "Quanto costa un catalogo?"),
              ("p",
               "Un catalogo costa 40 € a pagina, impaginato dal tuo elenco "
               "prodotti e dalle tue foto. Ricevi un file per il tipografo e "
               "un PDF più leggero per il telefono."),
              ("ul",
               ["<strong>8 pagine:</strong> 320 €",
                "<strong>12 pagine:</strong> 480 €",
                "<strong>20 pagine:</strong> 800 €"]),
              ("p",
               "La stampa la paghi al tuo tipografo. <a "
               "href=\"/blog/a-product-catalogue-before-print/\">Cosa deve "
               "contenere l'elenco prodotti</a> prima di iniziare è la parte "
               "da leggere per prima."),
              ("h2",
               "Cos'altro costruiamo, e a quale prezzo?"),
              ("ul",
               ["<strong>Automazioni, da 400 € l'una.</strong> Una richiesta "
                "dal tuo sito arriva nella tua email, in un foglio o in un "
                "promemoria, e offerte, report o aggiornamenti del magazzino "
                "non si copiano più a mano.",
                "<strong>Un assistente AI, da 900 €.</strong> Risponde ai "
                "visitatori con i tuoi prezzi, orari e servizi, dice quando non "
                "lo sa, e passa la chat al tuo WhatsApp.",
                "<strong>Un CRM semplice, da 1.200 €.</strong> Ogni richiesta "
                "in un solo elenco sul telefono, ognuna con il suo stato e un "
                "promemoria per il passo successivo. Nessun canone mensile.",
                "<strong>Traduzioni che mantengono l'impaginazione, 8 € a "
                "pagina.</strong> Manuali, cataloghi, menu e listini in "
                "albanese, italiano o inglese, con l'aspetto di prima. Così "
                "abbiamo portato in albanese più di 100 manuali tecnici.",
                "<strong>Sviluppo SAP in ABAP, 20 € l'ora.</strong> Progetti "
                "S/4HANA, il passaggio da ECC, interfacce e report, da remoto. "
                "<a href=\"/sap/\">Cosa comprende</a>."]),
              ("h2",
               "Cosa ha un prezzo solo dopo aver guardato?"),
              ("p",
               "<a href=\"/geo/\">La ricerca AI</a> e il <a "
               "href=\"/systems/\">software su misura</a> dipendono da quello "
               "che esiste già, quindi una cifra unica sarebbe sbagliata per "
               "quasi tutti. Prima arriva <a href=\"/audit/\">l'audit "
               "gratuito</a>, e il prezzo con lui.")],
        "faq_h": "Domande sui prezzi",
        "faq": [("C'è un canone mensile?",
               "No, per il sito no. Il dominio si rinnova una volta l'anno, a "
               "tuo nome, e di solito è l'unico conto che torna."),
              ("Quando so il prezzo esatto?",
               "Prima di cominciare. Il piano e la cifra arrivano insieme su "
               "una pagina, e partiamo quando hai detto di sì a tutti e due."),
              ("Un'altra lingua fa salire il prezzo?",
               "Sì. Ogni lingua è scritta, non passata in un traduttore, e "
               "ognuna ha le sue pagine che Google può trovare."),
              ("Posso partire in piccolo e aggiungere funzioni dopo?",
               "Sì. Un sito di cinque pagine può ricevere più avanti una "
               "seconda lingua, un pannello o una richiesta di prenotazione, e "
               "allora paghi quello che si aggiunge.")],
        "aside": ("In sintesi",
              [("Vedi anche",
                [("links",
                  [("/blog/what-a-website-costs-in-albania/",
                    "Cosa sposta il prezzo di un sito"),
                   ("/work/",
                    "I lavori dietro questi prezzi"),
                   ("/start/",
                    "Inizia un progetto")])])]),
        "cta": "Di quale di queste cose hai bisogno?",
        "cta_note": "Dicci cosa deve fare, e il prezzo esatto torna insieme al piano.",
    },

    # ---------------------------------------------------------------- START --
    {
        "url": "/start/",
     "src": "14c4c46f",
        "nav": "Inizia un progetto",
        "title": "Audit gratuito del sito",
        # 159 characters, down from 171, which overflowed the snippet.
        "description": "Mandaci il sito e ricevi un audit gratuito: cosa ti "
                       "sta costando clienti, cosa sistemare per primo, e quanto "
                       "costerebbe. Oppure email, WhatsApp o una chiamata.",
        "og_desc": "Ti rispondiamo con un piano e un prezzo chiaro.",
        "h1": "Fatti trovare per quello che offri.",
        # {turnaround} 1 of 3. Gate check 25 counts them.
        "standfirst": "Comincia dall'audit gratuito, o scrivi e basta." + NL +
                      "Arriva tutto a noi, e l'audit torna indietro "
                      "{turnaround}.",
        # The long form, against the homepage hero's four fields. Somebody who
        # got this far will tell us more, so this one asks for more.
        "form": {
            "h": "Mandaci il tuo sito e ne facciamo l'audit gratis.",
            # {turnaround} 2 of 3.
            "lead": "Ricevi un PDF: cosa fa bene il sito, dove sono i buchi," + NL +
                    "e cosa sistemeremmo per primo, in ordine. È tuo che tu ci" + NL +
                    "assuma o no, è scritto in inglese con un breve riassunto in italiano o" + NL +
                    "in albanese se lo chiedi, e arriva {turnaround}.",
            "done_h": "Inviato. Il tuo audit è in arrivo.",
            # {turnaround} 3 of 3.
            # 5, perché il motore valuta 5 aree. Vedi la nota nell'inglese.
            "done": "Dà un voto a 5 aree, dalle basi tecniche a come stai" + NL +
                    "rispetto alle attività che ti fanno concorrenza, e finisce" + NL +
                    "con quello che sistemeremmo per primo. Il PDF arriva" + NL +
                    "{turnaround}. Se non è arrivato, scrivi a {email}" + NL +
                    "e te lo mandiamo di nuovo.",
            "url_label": "Il tuo sito",
            # An example, and read as one: the English "yourshop" is a word, so
            # the Italian is a word too. The .it is the TLD an Italian reader
            # types; the pattern in gen_docs.py takes any domain shape.
            "url_placeholder": "iltuonegozio.it",
            "url_title": "Il tuo indirizzo web, per esempio iltuonegozio.it",
            # The .field-err messages are read aloud when a field is invalid, so
            # every one of them says what to type, never what went wrong.
            "url_err": "Scrivi il tuo indirizzo web," + NL +
                       "tipo iltuonegozio.it.",
            "no_site_label": "Non ho ancora un sito",
            "no_site_hint": "Allora l'audit diventa un piano per costruirlo.",
            "name_label": "La tua attività",
            "name_err": "Il nome con cui ti" + NL +
                        "conoscono i clienti.",
            "optional": "facoltativo",
            "category_label": "Di cosa ti occupi",
            "category_hint": "Orologi," + NL +
                             "parrucchiere, riscaldamento. Ci dice con chi" + NL +
                             "confrontarti.",
            "city_label": "Città",
            "city_hint": "Così controlliamo la" + NL +
                         "mappa giusta e le schede giuste.",
            "owner_label": "Il tuo nome",
            "owner_err": "L'audit lo intestiamo" + NL +
                         "a qualcuno, quindi ci serve un nome.",
            "email_label": "Email o WhatsApp",
            "email_err": "Email o WhatsApp, così l'audit ti arriva.",
            "send": "Mandalo",
            "alt": "Preferisci non compilare un modulo? Scrivi a" + NL +
                   "{email} oppure" + NL +
                   "<a href=\"{wa_href}\">mandaci un messaggio su WhatsApp</a>.",
            "fine": "Teniamo il tuo nome, la tua email o il numero, il sito e la pagina da cui" + NL +
                    "sei arrivato, solo per fare questo audit e risponderti. Il modulo usa Web3Forms, e" + NL +
                    "<a href=\"/privacy/\">l'informativa sulla privacy</a> elenca chiunque altro li tratti. Una riga a" + NL +
                    "{email_delete}" + NL +
                    "li cancella.",
        },
        "blocks": [
            ("p", "L'audit misura 5 aree del sito e dà a ognuna un voto su "
                  "100." + NL +
                  "<a href=\"/audit/\">Ecco quali sono</a>, e cosa dice il PDF "
                  "sotto" + NL +
                  "ognuna di esse."),

            ("h2", "Oppure per email con le domande già scritte"),
            ("p", "Questo apre la tua app di posta con dentro un breve elenco di "
                  "domande." + NL +
                  "Rispondi a quelle che ti riguardano, cancella il resto. Più cose "
                  "scrivi," + NL +
                  "più precisa è la risposta."),
            ("cta", "Apri l'email", "brief"),
            ("p", "Oppure scrivi e basta a {email} con" + NL +
                  "parole tue. Un paragrafo basta e avanza."),

            ("h2", "WhatsApp"),
            ("p", "Più facile da scrivere di un'email. Rispondiamo {turnaround}, dal "
                  "lunedì al sabato."),
            # Word for word chrome_it.WA_LABEL, which labels the same action in
            # the header on all 51 pages.
            ("cta", "Scrivici su WhatsApp", "whatsapp"),

            ("h2", "Venti minuti al telefono"),
            ("p", "Niente slide. Porta il sito e il problema. Se la risposta onesta è "
                  "che non" + NL +
                  "ti serviamo, la senti durante la chiamata e non in una proposta "
                  "tre" + NL +
                  "settimane dopo."),
            ("cta", "Chiedi un orario", "call"),

            ("h2", "Cosa succede dopo"),
            ("p", "Guardiamo il tuo sito, i tuoi concorrenti e quello che la gente "
                  "cerca prima" + NL +
                  "di rispondere. È questo che porta via tempo, ed è per questo che la "
                  "risposta" + NL +
                  "vale la pena leggerla."),
            ("p", "Poi ricevi una risposta chiara: cosa faremmo, in che ordine, più o "
                  "meno" + NL +
                  "quanto costa, e se vale la pena farlo. Solo dopo, una proposta su "
                  "una" + NL +
                  "pagina. Nessun contratto continuativo da cui non puoi uscire."),
        ],
        # Same heading as /systems/ in this file: it is chrome_it.QUESTIONS.
        "faq_h": "Domande che vale la pena fare",
        "faq": [
            ("Da quanto tempo fate questo lavoro?",
             "{brand} è nuovo. Il lavoro è pubblico invece che raccontato: c'è "
             "una" + NL +
             "pagina per ogni attività per cui abbiamo lavorato, e per la prima "
             "l'export" + NL +
             "completo di Search Console, numeri deboli compresi. È la parte che "
             "puoi" + NL +
             "verificare, ed è più di quanto ti dica una data di fondazione."),
            ("Cosa succede al mio sito se smettiamo di lavorare insieme?",
             "Te lo tieni tutto. Il dominio, il codice, l'hosting e ogni account "
             "sono" + NL +
             "a tuo nome dal primo giorno, non al nostro. Non c'è nessun passaggio "
             "di" + NL +
             "consegne da trattare, perché non abbiamo mai tenuto niente per te."),
            ("Chi fa il lavoro, in concreto?",
             "La persona che risponde al tuo primo messaggio è la persona che "
             "scrive" + NL +
             "il codice. Nessun account manager che fa da tramite, e nessun junior "
             "che" + NL +
             "impara sul tuo sito."),
            ("Quanto costa?",
             "Un sito parte da 400 €, e da 1.600 € con funzioni su misura. La "
             "SEO costa 700 €, una volta sola, un logo 120 € e un catalogo 40 "
             "€ a pagina, e <a href=\"/prices/\">la pagina dei prezzi</a> dice "
             "cosa compri con ognuno. Quattro cose decidono dove cade un sito: "
             "quante pagine, quante lingue, se deve reggere magazzino, prenotazioni "
             "o pagamenti, e se le foto e i testi esistono già. Il prezzo esatto "
             "arriva con il piano, prima che inizi qualsiasi lavoro. Le Meta ads partono da 400 € al mese."),
        ],
        # "Dettagli" is chrome_it.ARIA_DETAILS.
        "aside": ("Dettagli", [
            ("Studio", [
                ("p", "{brand}, Durazzo, Albania<br>" + NL +
                      "{email}<br>" + NL +
                      "<a href=\"{wa_href}\">WhatsApp</a>"),
            ]),
            ("Lingue", [
                ("p", "Inglese, italiano, albanese."),
            ]),
            ("Prima di scrivere", [
                ("p", "Non serve niente. Se sai già la tua fascia di budget, dirlo" + NL +
                      "risparmia un giro di email."),
            ]),
        ]),
        "cta": "Oppure dicci solo ciao.",
        "cta_note": "Un paragrafo su cosa offri basta per cominciare.",
    },
    # -------------------------------------------------------------- PRIVACY --
    {
        "url": "/privacy/",
     "src": "8cb8602a",
        "nav": "Privacy",
        "title": "Informativa sulla privacy",
        "description": "Cosa raccoglie questo sito, perché, chi altro lo tratta, per "
                       "quanto lo conserviamo e come far cancellare i tuoi dati. Niente "
                       "cookie, nessun tracciamento.",
        "og_desc": "Niente cookie, nessun tracciamento, e una riga per far cancellare i tuoi dati.",
        "h1": "Cosa facciamo con i tuoi dati.",
        "standfirst": "Questo sito non usa cookie e non traccia nessuno. Teniamo solo "
                      "quello che ci mandi, e questa pagina dice dove va.",
        "blocks": [
            ("h2", "Chi è il titolare"),
            ("p", "{brand}, studio web e di ricerca con sede a Durazzo, in Albania, "
                  "decide come vengono usati i dati descritti qui. Per qualsiasi cosa "
                  "sui tuoi dati, scrivi a {email_delete} o su <a "
                  "href=\"{wa_href}\">WhatsApp</a>."),

            ("h2", "Cosa raccogliamo"),
            ("ul", ["<strong>Il modulo dell'audit:</strong> l'indirizzo del tuo sito, "
                    "il nome dell'attività, il settore e la città, il tuo nome, la tua "
                    "email o il numero WhatsApp, e la prima pagina che hai aperto su "
                    "questo sito.",
                    "<strong>I messaggi</strong> che ci mandi via email o WhatsApp, con "
                    "quello che ci scrivi.",
                    "<strong>I registri del server:</strong> come su ogni sito, il "
                    "nostro hosting e la nostra rete vedono il tuo indirizzo IP e il "
                    "browser quando si carica una pagina, per consegnarla e tenerla "
                    "sicura."]),
            ("p", "Nient'altro. Non ci sono cookie, statistiche o pixel pubblicitari, e "
                  "font e script si caricano da questo sito. La prima pagina che hai "
                  "aperto resta nella scheda del browser finché non la chiudi, e ci "
                  "arriva solo se invii il modulo."),

            ("h2", "Perché li usiamo"),
            ("ul", ["<strong>Per preparare l'audit che hai chiesto e risponderti.</strong> "
                    "È un passo che hai richiesto prima di qualsiasi accordo, e questa "
                    "è la base giuridica.",
                    "<strong>Per far funzionare il sito in sicurezza.</strong> È un "
                    "nostro legittimo interesse, e l'unico uso dei registri del server.",
                    "<strong>Per svolgere il lavoro,</strong> se poi ci incarichi."]),
            ("p", "Non vendiamo i tuoi dati, non li aggiungiamo a liste di contatti e "
                  "non li usiamo per la pubblicità."),

            ("h2", "Chi altro li tratta"),
            ("ul", ["<strong>Web3Forms</strong> (India) riceve il modulo e ce lo invia "
                    "per email. Il suo accordo sul trattamento dei dati le consente di "
                    "conservarne una copia fino a 3 anni.",
                    "<strong>Cloudflare</strong> (Stati Uniti) gestisce il nostro "
                    "dominio e la posta, tiene le richieste di audit in coda finché non "
                    "le avviamo, e serve il link all'audit finito.",
                    "<strong>GitHub</strong> (Stati Uniti) ospita questo sito.",
                    "<strong>Google e Groq</strong> (Stati Uniti) fanno girare i modelli "
                    "di AI che ci aiutano ad analizzare il tuo sito. Ricevono le sue "
                    "pagine pubbliche e il nome, il settore e la città della tua "
                    "attività, mai il tuo nome, la tua email o il tuo numero.",
                    "<strong>WhatsApp</strong> porta la conversazione se ci scrivi lì, "
                    "secondo le sue condizioni.",
                    "<strong>Il nostro fornitore di posta</strong> conserva i messaggi "
                    "che ci scambiamo."]),
            ("p", "Alcuni si trovano fuori dall'UE e dall'Albania. Ognuno tratta i tuoi "
                  "dati secondo le proprie condizioni sul trattamento, e se ce lo chiedi "
                  "ti mandiamo le garanzie che valgono per ciascuno."),

            ("h2", "Per quanto li conserviamo"),
            ("ul", ["<strong>Una richiesta di audit e il suo audit:</strong> fino a 12 "
                    "mesi se non segue nessun lavoro. Poi vengono cancellati entrambi e "
                    "il link all'audit smette di funzionare.",
                    "<strong>Il lavoro fatto insieme:</strong> finché dura, e dopo solo "
                    "ciò che la legge ci obbliga a conservare.",
                    "<strong>I messaggi:</strong> cancellati con la richiesta a cui "
                    "appartengono, a meno che non siano diventati parte di un lavoro "
                    "fatto insieme.",
                    "<strong>I registri del server:</strong> conservati dal nostro "
                    "hosting e dalla nostra rete per i loro brevi periodi di "
                    "sicurezza."]),

            ("h2", "I tuoi diritti"),
            ("p", "Puoi chiedere di vedere cosa conserviamo su di te, di correggerlo, di "
                  "cancellarlo, di limitarne o opporti all'uso, e di riceverne una copia "
                  "da portare altrove. Scrivi a {email_delete}. Rispondiamo entro un "
                  "mese, e una riga basta per cancellare tutto."),
            ("p", "Se pensi che abbiamo sbagliato qualcosa, puoi rivolgerti all'autorità "
                  "per la protezione dei dati del paese in cui vivi o lavori: in Italia "
                  "il <a href=\"https://www.garanteprivacy.it/\" target=\"_blank\" "
                  "rel=\"noopener\">Garante per la protezione dei dati personali</a>, in "
                  "Albania il <a href=\"https://idp.al/\" target=\"_blank\" "
                  "rel=\"noopener\">Commissario per il diritto all'informazione e la "
                  "protezione dei dati personali</a>."),

            ("h2", "Minori"),
            ("p", "Questo sito e i suoi audit sono pensati per le attività. Non "
                  "raccogliamo consapevolmente dati di persone con meno di 16 anni."),

            ("h2", "Modifiche a questa informativa"),
            ("p", "Quando cambia ciò che facciamo con i tuoi dati, questa pagina cambia "
                  "per prima, e la data in fondo si aggiorna."),
        ],
        "aside": ("Dettagli", [
            ("Contatti", [
                ("p", "{brand}, Durazzo, Albania<br>" + NL +
                      "{email}<br>" + NL +
                      "<a href=\"{wa_href}\">WhatsApp</a>"),
            ]),
            ("Vedi anche", [
                ("links", [("/terms/", "Termini d'uso e di lavoro"), ("/start/", "Contatti")]),
            ]),
        ]),
        "cta": "Qualcosa non è chiaro?",
        "cta_note": "Chiedici. Lo stesso indirizzo risponde alle domande sui tuoi dati e "
                    "sul tuo sito.",
    },
    # ---------------------------------------------------------------- TERMS --
    {
        "url": "/terms/",
     "src": "960da7ff",
        "nav": "Termini",
        "title": "Termini d'uso e di lavoro",
        "description": "I termini per usare questo sito e lavorare con noi: per chi "
                       "lavoriamo, cos'è l'audit gratuito, come si concorda un progetto e "
                       "di chi è il risultato.",
        "og_desc": "Per chi lavoriamo, cos'è l'audit e di chi è il risultato.",
        "h1": "Le condizioni con cui lavoriamo.",
        "standfirst": "Brevi di proposito. Quello che qui non c'è va nel piano scritto "
                      "del tuo progetto, e quel piano è l'accordo.",
        "blocks": [
            ("h2", "Chi gestisce questo sito"),
            ("p", "{brand}, studio web e di ricerca con sede a Durazzo, in Albania, "
                  "raggiungibile a {email} e su <a href=\"{wa_href}\">WhatsApp</a>. Gli "
                  "stessi contatti rispondono a ogni domanda su questi termini."),

            ("h2", "Per chi lavoriamo"),
            ("p", "Attività e professionisti, per il loro lavoro. I nostri servizi sono "
                  "offerti solo alle imprese, non ai consumatori."),

            ("h2", "L'audit gratuito"),
            ("p", "L'audit è la nostra opinione sul tuo sito e su come viene trovato, "
                  "basata su ciò che è pubblico il giorno in cui lo facciamo. È "
                  "gratuito, non ti impegna a nulla e non promette posizioni, visite o "
                  "vendite. Possiamo rifiutare una richiesta, per esempio per un sito "
                  "che non è di un'attività."),

            ("h2", "Come si concorda un progetto"),
            ("p", "Prima che inizi qualsiasi lavoro ricevi un piano scritto con il "
                  "prezzo, cosa include, i giri di modifiche e le date. Il lavoro parte "
                  "quando lo accetti per iscritto, e se il piano e questi termini non "
                  "coincidono, vale il piano."),
            ("p", "Le cifre della <a href=\"/prices/\">pagina dei prezzi</a> sono prezzi "
                  "di partenza. Conta il prezzo scritto nel tuo piano."),

            ("h2", "Modifiche e lavoro extra"),
            ("p", "I giri di modifiche del piano sono inclusi. Quello che va oltre, o che "
                  "chiedi dopo la consegna, ti viene preventivato prima e fatto solo se "
                  "sei d'accordo, alla tariffa oraria della pagina dei prezzi."),

            ("h2", "Di chi è cosa"),
            ("ul", ["<strong>Tuo:</strong> il dominio, i contenuti e il codice scritto "
                    "per il tuo progetto, dal giorno della consegna.",
                    "<strong>Nostro:</strong> gli strumenti e i componenti che avevamo "
                    "prima del tuo progetto o che usiamo in più progetti. Mantieni un "
                    "diritto permanente di usarli in ciò che abbiamo costruito per te.",
                    "<strong>Di terzi:</strong> font, librerie e servizi restano sotto le "
                    "loro licenze, che scegliamo in modo che tu possa continuare a "
                    "usarli.",
                    "<strong>Il nostro portfolio:</strong> possiamo mostrare i lavori "
                    "finiti su questo sito. Chiedicelo e togliamo il tuo."]),

            ("h2", "SEO mensile"),
            ("p", "La SEO mensile si ferma alla fine di qualsiasi mese, se ce lo dici "
                  "prima che inizi il successivo. Un contratto annuale dura tutto "
                  "l'anno, ed è per questo che costa meno."),

            ("h2", "Cosa non possiamo promettere"),
            ("p", "Google, Meta e gli assistenti AI sono gestiti da altre aziende e "
                  "cambiano senza preavviso. Promettiamo il lavoro del piano, fatto con "
                  "cura, non una posizione nei loro risultati. La nostra responsabilità "
                  "per un progetto è limitata a quanto pagato per esso, salvo dove la "
                  "legge non consente questo limite."),

            ("h2", "Quello che ci mandi"),
            ("p", "Confermi di poter usare i testi, le foto e i loghi che ci dai, e che i "
                  "fatti sulla tua attività sono veri. Controlliamo le affermazioni prima "
                  "di pubblicarle, e possiamo rifiutarne una che non possiamo "
                  "sostenere."),

            ("h2", "Usare questo sito"),
            ("p", "Testi e immagini di questo sito sono nostri, salvo dove è indicata una "
                  "fonte. Citare un breve passaggio con un link è benvenuto. Gli articoli "
                  "sono informazione generale, datata quando è scritta, e non consulenza "
                  "legale, fiscale o finanziaria."),

            ("h2", "Legge e controversie"),
            ("p", "Questi termini seguono la legge albanese. Se qualcosa va storto "
                  "proviamo prima a risolverlo parlandone, e se non basta decide il "
                  "tribunale di Durazzo."),
        ],
        "aside": ("Dettagli", [
            ("Contatti", [
                ("p", "{brand}, Durazzo, Albania<br>" + NL +
                      "{email}<br>" + NL +
                      "<a href=\"{wa_href}\">WhatsApp</a>"),
            ]),
            ("Vedi anche", [
                ("links", [("/privacy/", "Informativa sulla privacy"), ("/prices/", "Tutti i prezzi")]),
            ]),
        ]),
        "cta": "Vuoi questi termini con le tue cifre?",
        "cta_note": "Ogni piano che mandiamo li ripete con il prezzo e le date del tuo "
                    "progetto. Si parte dall'audit gratuito o da un messaggio.",
    },
]
