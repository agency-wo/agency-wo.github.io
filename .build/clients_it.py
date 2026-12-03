"""Client work, in Italian. It mirrors clients.py record for record.

Three of these four are trilingual sites we built for shops in Durazzo, and
Italian is one of the three. This page is therefore read by the same customer
the client's own site is written for, so a sentence that reads like a machine
here is a sentence that contradicts what it is describing.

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
82k on the Italian page.

The figures inside `charts` are prose: they sit mid-sentence, where l10n.dec
cannot go without turning a full stop into a comma, so those are moved by hand.
Only Iglisi has published figures, they come from the client's own Search
Console with permission, and the two weak ones stay weak: position 8,8 is not
rounded to 9 and a 1,1% click rate is not described as anything other than 1,1%.
The other 3 clients have no numbers on purpose, and the Italian must not invent
the impression of one.

Register is tu, and the only second person in the file is the imperative in
Iglisi's "Cerca riparazione orologi a Durazzo": the reader is being told to go
and check, which is the point of that paragraph.

Accented letters are literal ("attività", "perché", "è"), never HTML entities.
The apostrophes are ASCII and there are no em-dashes.
"""

NL = chr(10)

CLIENTS = [
    {
        "slug": "iglisi-watch",
        "src": "0aa78cde",
        "ask": ("riparazione orologi", "Durazzo"),
        # Not copy: the file and its 2 dimensions.
        "mark": [("iglisi-watch.png", 195, 22)],
        "name": "Iglisi Watch",
        # glossary.BANNED fails on "Durres". The country keeps its Italian
        # spelling, which happens to be the English one.
        "where": "Durazzo, Albania",
        "trade": "Vendita e riparazione di orologi",
        "site": "watch.al",
        "title": "Sito per un orologiaio, Durazzo",
        # The window is the English one, 2 June to 30 August 2026, in the
        # Italian form the chart caption below already uses. Every 900 on the
        # site carries it, because the shop's traffic fell from September.
        "description": "Un negozio di orologi di famiglia a Durazzo senza nessun "
                       "sito. Dal 2 giugno al 30 agosto 2026 Google gli ha mandato "
                       "900 clic, partendo da zero.",
        "og_desc": "Da nessun sito a 900 clic, da giugno ad agosto 2026.",
        "summary": "A maggio nessun sito. Dal 2 giugno al 30 agosto 2026, 900 "
                   "clic da Google, in 3 lingue.",
        "started": [
            # "Rruga Aleksander Goga" is a street name and stays exactly as it
            # is, after the preposition Italian uses for a street.
            "Un negozio di orologi di famiglia in Rruga Aleksander Goga. Riparano "
            "orologi, e li vendono. Tutte e due le metà erano invisibili fuori da "
            "Durazzo, perché non c'era nessun sito.",
            "Quindi il numero di partenza è davvero zero. Niente da migrare, "
            "niente da sistemare, nessuno storico in Google da ereditare.",
        ],
        "built": [
            "Un sito di negozio e riparazioni in inglese, italiano e albanese, con "
            "88 orologi e una pagina per ognuno.",
            "Il sito si mantiene da solo. Aggiungi un orologio e le pagine "
            "prodotto, l'elenco del negozio, la sitemap e ogni numero scritto nel "
            "testo si aggiornano insieme, in tutte e tre le lingue.",
            "Un sistema per il banco da lavoro e per il bancone: le riparazioni, "
            "il magazzino, i soldi tenuti su 5 linee separate, e una biblioteca "
            "di consultazione che funziona senza segnale in un retrobottega.",
            "Un collegamento tra i due, così un orologio venduto al bancone smette "
            "di essere offerto sul sito circa un minuto dopo, senza che nessuno "
            "tocchi un computer.",
            "Il logo: IGLISI e WATCH in maiuscole con grazie e un piccolo rombo "
            "dorato tra le due parole, disegnato per leggersi in bianco sull'intestazione "
            "scura del negozio.",
        ],
        # A heading with a verb and no comma, as rule 36 requires in all 3.
        "changed": "Dove compare ora il negozio",
        "changed_blocks": [
            "Cerca riparazione orologi a Durazzo, poi negozio di orologi a "
            "Durazzo, in inglese, albanese o italiano. Poi fai le stesse domande "
            "a ChatGPT. Preferiamo che tu controlli, invece di crederci sulla "
            "parola.",
            "Qui la concorrenza sono le schede negli elenchi online e le pagine "
            "Facebook. Lo spazio c'era e nessuno l'aveva preso.",
        ],
        "gsc": True,
        # The 4 numbers are the English strings, untouched: l10n.dec moves the
        # separator at render time. Only the labels are this file's, and 3 of
        # the 4 are fixed by glossary.TERMS.
        "stats": [("900", "clic da Google"), ("82k", "volte mostrato"),
                  ("8.8", "posizione media"), ("1.1%", "percentuale di clic")],
        # File, width and height are not copy. The alt and the caption are, and
        # the figures inside them are moved by hand because they sit inside a
        # sentence: 82k, 33,7k, 9,7.
        #
        # "impressioni" is banned by glossary.py, so the alt says "le volte in
        # cui il sito è stato mostrato": the label form works as a label and
        # needs a verb to work in prose. home_it.py's fig_alt makes the same
        # move for the same sentence.
        "charts": [
            ("watch-al-3-months.webp", 1440, 571,
             "Google Search Console per watch.al su 3 mesi. I clic e le volte "
             "in cui il sito è stato mostrato partono entrambi quasi da zero "
             "a inizio giugno 2026 e salgono per tutto agosto.",
             "Tre mesi: dal 2 giugno al 30 agosto 2026. 900 clic, 82k volte "
             "mostrato, percentuale di clic dell'1,1%."),
            ("watch-al-28-days.webp", 1440, 560,
             "Google Search Console per watch.al negli ultimi 28 giorni, con "
             "i clic e le volte in cui il sito è stato mostrato che restano "
             "stabili per tutto agosto 2026.",
             "Gli ultimi 28 giorni da soli: dal 3 agosto al 30 agosto. 458 clic, 33,7k volte mostrato, posizione media 9,7. Più della metà "
             "dei clic del trimestre è arrivata nelle ultime 4 settimane."),
        ],
        # Rule 23. It is deliberately not home_it.py's version of this line:
        # check 11 fails any sentence of 9 words or more that appears on 2
        # pages, and the English keeps the 2 apart for the same reason.
        "taken": "Rilevato ad agosto 2026. Il posizionamento cambia, quindi "
                 "sarà diverso quando controlli.",
        "profile": {
            "h": "Cosa sente davvero il negozio",
            "blocks": [
                "I numeri qui sopra sono la ricerca. Questi sono la scheda Google "
                "dello stesso negozio, e contano cosa ha fatto qualcuno invece di "
                "cosa gli è stato mostrato.",
                "Fa una telefonata ogni 3 giorni, e 3 persone al giorno che "
                "chiedono al telefono come arrivare a un negozio di cui a maggio "
                "non avevano sentito parlare.",
            ],
            "stats": [("52", "telefonate dalla scheda"),
                      ("461", "hanno chiesto la strada"),
                      ("554", "cose fatte sulla scheda")],
            "taken": "Rilevato il 6 ottobre 2026, a partire da maggio. L'ultimo "
                     "mese è parziale, ed è per questo che le linee scendono "
                     "alla fine, e sarà diverso quando guardi.",
        },
        "payoff": "Da niente a 900 clic nel trimestre dal 2 giugno al 30 agosto "
                  "2026.",
        # Only index 3 is copy. The alt says what is in the screenshot: the
        # cards carry a price in euro and the same price in lek beside it.
        "plate": ("iglisi-home.webp", 900, 453,
                  "La homepage di Iglisi Watch, un titolo su fondo blu notte accanto a "
                  "due orologi in vendita, uno da uomo e uno da donna, ciascuno con il "
                  "prezzo in euro e in lek"),
        # Labels are the footer's words for the same 3 services, so the sidebar
        # and the footer cannot disagree. The hrefs are never touched.
        "services": [("/seo/", "SEO e ricerca locale"), ("/geo/", "Ricerca AI"),
                     ("/systems/", "Software su misura")],
    },
    {
        "slug": "victoria-boutique",
        "src": "6b7d2ed8",
        "mark": [("victoria-boutique.svg", 204, 22)],
        "name": "Victoria Boutique",
        "where": "Durazzo, Albania",
        "trade": "Moda",
        "site": "victoriaboutique.org",
        "title": "Sito di boutique che la titolare aggiorna da sola",
        "description": "Una boutique di Durazzo che porta marchi greci in Albania. "
                       "La proprietaria aggiunge i capi nuovi dal telefono, in tre "
                       "lingue, senza canone mensile e senza chiamare nessuno.",
        "og_desc": "La proprietaria gestisce il sito da sola, dal telefono.",
        "summary": "La proprietaria mette un capo nuovo sul sito dal telefono, e "
                   "non paga a nessuno un canone mensile per farlo.",
        "started": [
            "Una boutique che porta marchi greci in Albania, cambiando la merce "
            "con la stagione. I vestiti erano tutta l'attività e nessuno di loro "
            "era online.",
            "Qualunque cosa costruita qui doveva reggere la proprietaria che "
            "aggiunge capi ogni settimana senza chiamarci, o sarebbe invecchiata "
            "entro il secondo mese.",
        ],
        "built": [
            "Un sito costruito intorno ai vestiti e al negozio stesso, "
            "fotografati, invece che intorno a immagini di repertorio.",
            "Albanese, inglese e italiano, con un cambio lingua che funziona anche "
            "con JavaScript disattivato.",
            # "in licenza" and not "da licenziare": in Italian licenziare is what
            # you do to an employee, and the English means a fee paid to a vendor.
            "Un pannello dove aggiunge, modifica e toglie i capi dal telefono. "
            "Nessun sistema di contenuti in licenza, nessun canone mensile, "
            "nessuno da chiamare.",
        ],
        "changed": "Chi gestisce il sito adesso",
        "changed_blocks": [
            # "Lo fa lei" and not a bare "Lei": lowercase lei is the ordinary
            # third person answering the heading, and keeping it inside the
            # sentence keeps it clear of the polite Lei this site bans.
            # "il proprio sito" and not "il suo sito", which glossary.BANNED
            # fails on as a register marker even when the owner is a shop.
            "Lo fa lei. Il negozio aggiorna da solo il proprio sito, il che vuol "
            "dire che il sito tiene il passo con la merce invece di restare "
            "indietro di una stagione.",
            "È anche il progetto in cui una cosa fatta una volta sola è diventata "
            "qualcosa da passare al cliente successivo.",
        ],
        "gsc": False,
        "stats": [],
        "payoff": "Il negozio aggiorna da solo il sito.",
        # The screenshot is the hero: the wordmark in a serif, a photograph of
        # the shop with the mannequins in the window, and 2 buttons.
        "plate": ("victoria-home.webp", 900, 453,
                  "La homepage di Victoria Boutique, il marchio su fondo calce accanto a "
                  "una camicetta greca ricamata, con un meandro a separarli"),
        "services": [("/web-design/", "Siti web"),
                     ("/systems/", "Software su misura")],
    },
    {
        "slug": "intimo-bruna",
        "src": "62dcdd3d",
        "mark": [("intimo-bruna.svg", 200, 26)],
        "name": "Intimo Bruna",
        "where": "Durazzo, Albania",
        # "Lingerie" and not "Intimo": intimo is correct Italian, but the shop
        # is called Intimo Bruna and the standfirst would then read "Intimo
        # Bruna. Durazzo, Albania. Intimo." Lingerie is the ordinary Italian
        # retail word for the same category, not English left behind.
        "trade": "Lingerie",
        "site": "intimobruna.com",
        "title": "Sito di lingerie, ordini su WhatsApp",
        "description": "Un negozio di lingerie a Durazzo che vende su WhatsApp, in "
                       "albanese, italiano e inglese, su un sito fatto a mano con "
                       "font propri e senza script di terzi.",
        "og_desc": "Costruito per come questo mercato compra davvero: WhatsApp.",
        "summary": "Ogni ordine parte da un messaggio WhatsApp, perché è così che "
                   "questo mercato compra davvero.",
        "started": [
            "Un negozio di lingerie dove i clienti scrivevano già invece di "
            "riempire moduli. Mandarli a una cassa online sarebbe stato progettare "
            "per un'abitudine che non hanno.",
            "Quindi il compito del sito non è mai stato incassare. Era portare "
            "qualcuno dentro una conversazione con il prodotto giusto davanti.",
        ],
        "built": [
            "Un sito fatto a mano in albanese, italiano e inglese, con i font "
            "serviti dal proprio dominio, così niente aspetta nessun altro.",
            # The English says "the owner" and never says which one, so the
            # Italian says "chi gestisce il negozio" rather than picking a
            # gender the source does not give.
            "Pagine prodotto che passano a WhatsApp con l'articolo già scritto nel "
            "messaggio, così chi gestisce il negozio non deve chiedere quale "
            "intendi.",
            "Lo stesso pannello da telefono, così magazzino e prezzi restano "
            "aggiornati.",
        ],
        "changed": "Dove avviene la vendita",
        "changed_blocks": [
            "Su WhatsApp, di proposito. Il compito del sito è portare qualcuno lì "
            "con l'articolo giusto già nel messaggio.",
            "Si carica anche in fretta su un telefono con i dati mobili, che è "
            "come lo aprirà la maggior parte di questi clienti.",
        ],
        "gsc": False,
        "stats": [],
        "payoff": "Costruito per come compra questo mercato.",
        # The English used to claim this screenshot showed product categories
        # and it does not. What is in it: a photograph of the inside of the
        # shop, the logo on a dark card over it, and a headline.
        "plate": ("bruna-home.webp", 900, 453,
                  "La homepage di Intimo Bruna, un titolo su fondo lino accanto alla "
                  "fotografia di una donna in reggiseno e slip di cotone"),
        "services": [("/web-design/", "Siti web"),
                     ("/systems/", "Software su misura")],
    },
    {
        "slug": "pro-affy",
        "src": "9cdf57fd",
        "mark": [("pro-affy.png", 28, 28), ("pro-affy-word.svg", 108, 28)],
        "name": "ProAffy",
        # Not a city. The English uses this field to say the market is the
        # English language rather than a place, and the Italian says the same.
        "where": "Lingua inglese",
        "trade": "Riscaldamento e climatizzazione",
        "site": "proaffy.com",
        "title": "Sito per generare contatti per termotecnici",
        # "Nuovi contatti" rather than "Generazione di contatti": the longer
        # form puts this string at 184 characters against check 6's ceiling of
        # 175, and the English "lead generation" is jargon rule 9 would make us
        # gloss inside a meta description that has no room for a gloss.
        #
        # "ditte" and not "aziende" for the English "firms", here and in the 3
        # strings below: it is what a small heating outfit is called in Italian,
        # it matches the register, and it is the 3 characters that keep this
        # description at 172 rather than sitting exactly on the ceiling.
        "description": "Nuovi contatti per ditte di riscaldamento e "
                       "climatizzazione. Un sito costruito sulla velocità di "
                       "risposta, non sull'aspetto, perché è quella che decide "
                       "chi prende il lavoro.",
        "og_desc": "Le ditte di riscaldamento perdono i lavori a chi risponde "
                   "per primo.",
        "summary": "Le ditte di riscaldamento non perdono lavori perché il sito "
                   "è brutto. Li perdono perché ha risposto prima qualcun altro.",
        "started": [
            "Riscaldamento e climatizzazione è un mestiere dove il lavoro di "
            "solito va a chi risponde per primo. Un proprietario di casa senza "
            "riscaldamento chiama tre numeri e prenota quello che alza la "
            "cornetta.",
            "Questo lo rende un problema diverso dagli altri tre qui. Niente in "
            "questo caso riguarda la fotografia.",
        ],
        "built": [
            "Un sito che vende un sistema invece di un servizio, così la ditta "
            "non compete sulla tariffa oraria.",
            "Una garanzia scritta chiaramente sulla pagina invece che nascosta "
            "nelle condizioni.",
            "Un percorso dalla richiesta alla visita prenotata abbastanza corto da "
            "reggere un cliente infreddolito e seccato.",
        ],
        "changed": "Che cosa sostiene il sito",
        "changed_blocks": [
            "Sostiene il tempo di risposta, non la qualità del lavoro, perché è "
            "quello che il cliente sta davvero decidendo.",
            "Questo è lavoro di testi e di conversione più che di design, ed è qui "
            "perché mostra un'altra metà di quello che facciamo.",
        ],
        "gsc": False,
        "stats": [],
        "payoff": "Scritto per farsi richiamare.",
        "plate": ("proaffy-home.webp", 900, 453,
                  "La homepage di ProAffy, un titolo sul rispondere a ogni "
                  "richiesta in 60 secondi sopra una fotografia al crepuscolo di "
                  "un tecnico al portellone aperto di un furgone da lavoro"),
        "services": [("/meta-ads/", "Meta ads"), ("/web-design/", "Siti web")],
    },
    {
        "slug": "census-properties",
        "src": "61923e11",
        "mark": [("census-properties.svg", 160, 22)],
        "name": "Census Properties",
        "where": "Durazzo, Albania",
        "trade": "Agenzia immobiliare",
        "site": "censusproperties.com",
        "title": "Sito per agenzia immobiliare, Durazzo",
        "description": "Un'agenzia immobiliare a Durazzo i cui annunci dicono quali "
                       "documenti di proprietà e permessi sono stati controllati, su "
                       "24 registri di quartiere in 3 lingue.",
        "og_desc": "Annunci che mostrano le carte, quartiere per quartiere.",
        "summary": "Ogni annuncio dice quali documenti sono stati controllati e "
                   "quali mancano ancora.",
        "started": [
            "Un'agenzia nuova in un mercato dove l'annuncio normale è un prezzo, "
            "una fotografia e un numero di telefono. Niente su chi possiede "
            "l'immobile, o se i permessi esistono.",
            "Quindi il compito era rendere le carte il prodotto. Se chi compra vede "
            "cosa è stato controllato prima di telefonare, la telefonata parte da "
            "un punto migliore del prezzo richiesto.",
        ],
        "built": [
            "Un registro di 24 quartieri fra Durazzo e Kavaja, ognuno con la sua "
            "pagina in albanese, italiano e inglese, e due qualsiasi messi a "
            "confronto.",
            "Una mappa della baia disegnata dentro il sito invece di chiamare un "
            "servizio di mappe, così una pagina sugli immobili della zona non deve "
            "niente a nessun altro per comparire.",
            "Una ricerca che tiene il suo stato nella barra degli indirizzi, una "
            "selezione che parte come messaggio WhatsApp, e prezzi leggibili in "
            "euro, lek o dollari a cambi datati.",
            "4 calcolatori e 5 guide all'acquisto per lingua, dove ogni cifra o "
            "porta una fonte datata o è segnata come non confermata e tenuta fuori "
            "dal totale.",
            "Un gestionale dove salvare un annuncio scrive un commit, così la "
            "traccia di chi ha cambiato quale prezzo, e quando, è il repository "
            "stesso.",
            "Il logo: CENSUS in maiuscole spaziate sopra un filetto sottile, con "
            "PROPERTIES e DURRËS in piccolo alle due estremità, conservato in file "
            "vettoriali perché in stampa resti netto come sullo schermo.",
        ],
        "changed": "Cosa deve mostrare un annuncio",
        "changed_blocks": [
            "Ognuno stampa i documenti che ha dietro: cosa è stato controllato e "
            "cosa manca ancora. I vuoti si leggono con la stessa facilità delle "
            "affermazioni, ed è il motivo per cui si pubblicano.",
            "Fotografie e prezzo sono quello che ogni agenzia in città mostra "
            "già. Le carte sono quello che quasi nessuna mostra.",
        ],
        "gsc": False,
        "stats": [],
        "payoff": "Le carte, stampate accanto al prezzo.",
        "plate": ("census-properties-home.webp", 900, 453,
                  "La homepage di Census Properties, un titolo su immobili in "
                  "vendita e in affitto accanto a una mappa disegnata di Durazzo e "
                  "del suo golfo, sopra un pannello di ricerca per zona, tipo e "
                  "budget"),
        "services": [("/web-design/", "Siti web"),
                     ("/systems/", "Software su misura")],
    },
    {
        "slug": "vila-flamuri",
        "src": "bb0858f2",
        "mark": [("vila-flamuri.svg", 244, 22)],
        "name": "Vila Flamuri",
        "where": "Golem, Albania",
        "trade": "Appartamenti per vacanze",
        "site": "vilaflamuri.com",
        "title": "Sito di prenotazione appartamenti, Golem",
        "description": "15 appartamenti con cucina vicino alla spiaggia di Golem. La "
                       "richiesta parte come messaggio WhatsApp, così la famiglia "
                       "tiene quello che prenderebbe un portale.",
        "og_desc": "Prenotazioni diritte, senza la commissione.",
        "summary": "Gli ospiti chiedono le date direttamente, e la famiglia tiene "
                   "quello che avrebbe preso un portale.",
        "started": [
            "Una casa di famiglia con 15 appartamenti a un paio di centinaia di "
            "metri dal mare, che riempiva le stanze con i grandi portali e pagava "
            "una quota su ognuna.",
            "Lo stesso ospite costa meno quando arriva diritto. Quindi il sito "
            "doveva prima valere la pena di essere trovato, e poi di ricevere un "
            "messaggio.",
        ],
        "built": [
            "Un sito in inglese, italiano e albanese, dove le parole di ogni "
            "indirizzo sono in quella lingua invece di un indirizzo inglese con "
            "una bandiera accanto.",
            "Un calendario scritto per questo sito invece che preso da una "
            "libreria, perché il calendario è qualche kilobyte di lavoro e la "
            "libreria qualche decina.",
            "Una richiesta che raccoglie le date, gli ospiti e l'età di ogni "
            "bambino, poi apre WhatsApp con tutto il messaggio già scritto.",
            "Un percorso a piedi fino alla spiaggia disegnato dai dati delle mappe "
            "quando il sito si costruisce, e una mappa stradale che non carica "
            "niente finché qualcuno non la chiede.",
            "Un tetto di peso che la build si rifiuta di superare, e nemmeno una "
            "chiamata a nessun altro su nessuna pagina.",
            "Il logo: un tetto sopra la V, l'asta della F che sale fino a diventare "
            "un pennone, e due onde sotto il nome. Una versione ridotta, senza tetto né "
            "onde, resta leggibile come icona del browser a 16 px.",
        ],
        "changed": "Da dove parte adesso una prenotazione",
        "changed_blocks": [
            "Da un messaggio che scrive l'ospite, con le date già dentro. Niente "
            "viene bloccato da solo, perché una famiglia con 15 appartamenti "
            "risponde prima di quanto un sistema di disponibilità resterebbe "
            "sincero.",
            "Il sito non finge di essere un portale. Dà all'ospite un motivo per "
            "scrivere diritto, e alla famiglia un motivo per rispondere in fretta.",
        ],
        "gsc": False,
        "stats": [],
        "payoff": "Una prenotazione su cui nessuno prende una quota.",
        "plate": ("vila-flamuri-home.webp", 900, 453,
                  "La homepage di Vila Flamuri, una fotografia della villa dietro "
                  "cespugli fioriti accanto a una barra che chiede le date di "
                  "arrivo"),
        "services": [("/web-design/", "Siti web"),
                     ("/seo/", "SEO e ricerca locale")],
    },
    {
        "slug": "toni-konstruksion",
        "src": "c37ddfe9",
        "mark": [
            ("toni-konstruksion.svg", 205, 22),
        ],
        "name": "Toni Konstruksion",
        "where": "Durazzo, Albania",
        "trade": "Strutture in acciaio e taglio laser",
        "site": "tonikonstruksion.al",
        "title": "Sito per strutture in acciaio, Durazzo",
        "description": "Un costruttore di strutture in acciaio vicino a Durazzo, il cui "
        "vecchio sito era andato offline. Ora i suoi progetti, il loro "
        "acciaio e i video del suo laser mostrano cosa costruisce, in 3 "
        "lingue.",
        "og_desc": "Capannoni, tonnellate di acciaio e un laser, prima della prima "
        "telefonata.",
        "summary": "I capannoni che ha costruito, l'acciaio che hanno richiesto e il "
        "laser che lo taglia, in 3 lingue.",
        "started": [
            "Un'azienda che progetta, produce e monta edifici in acciaio, dai "
            "magazzini ai capannoni con carroponte, con la sua officina e un "
            "grande laser CNC. Il vecchio sito, solo in albanese, era andato "
            "offline quando il dominio è scaduto.",
            "Chi sceglie un costruttore di acciaio vuole vedere capannoni "
            "finiti e l'officina prima della prima telefonata, e chi compra "
            "in Italia legge in italiano.",
        ],
        "built": [
            "Un sito in inglese, italiano e albanese, con le parole di ogni "
            "indirizzo in quella lingua.",
            "8 pagine di progetto dal portfolio dell'azienda, ognuna con la "
            "superficie e, dove il portfolio la riporta, le tonnellate di "
            "acciaio.",
            "Una pagina sul laser fatta con i video dell'azienda, 4 clip e 5 "
            "fotografie, con le misure della macchina dalla tabella del "
            "titolare.",
            "Un video d'apertura dal volo con il drone del titolare, tagliato "
            "e compresso per il telefono.",
            "Una presentazione aziendale in PDF in ogni lingua.",
            "Le pagine del vecchio sito portano il visitatore alla pagina "
            "corrispondente del nuovo.",
        ],
        "changed": "Da dove parte adesso un preventivo",
        "changed_blocks": [
            "Dal lavoro stesso: i capannoni, la loro superficie e l'acciaio "
            "che contengono, nella lingua di chi compra, prima che qualcuno "
            "alzi il telefono.",
            "Chi compra in Italia legge le stesse prove di chi compra a "
            "Durazzo, e il laser ha una pagina sua invece di una riga in un "
            "elenco.",
        ],
        "gsc": False,
        "stats": [],
        "payoff": "Un costruttore che puoi verificare prima di chiamarlo.",
        "plate": ("toni-konstruksion-home.webp", 900, 453, "La homepage di Toni Konstruksion, un titolo sugli edifici in "
                "acciaio sopra una ripresa dal drone dell'officina e dei suoi "
                "capannoni"),
        "services": [
            ("/web-design/", "Siti web"),
            ("/seo/", "SEO e ricerca locale"),
        ],
    },
]

# /work/, the index over those 4 records. The soft wraps are placed for this
# text and not copied from the English: a newline here says where the emitted
# line breaks and carries no meaning.
WORK_INDEX = {
    "src": "a19b005f",
    # "Lavori" is what chrome_it.FOOT_HEADINGS[1] and CRUMB_WORK already call
    # this section, so the tab, the crumb and the footer say one word.
    # 26 characters, 44 rendered. Was 45 and rendered at 63, so it was cut.
    "title": "Siti che abbiamo costruito",
    "description": "Sette attività in Albania e altrove, cosa abbiamo "
                   "costruito per ognuna, e l'unico risultato con numeri "
                   "pubblicati dietro.",
    "og_desc": "Sette attività, e cosa è cambiato.",
    # The same sentence as og_desc, as in English.
    "h1": "Sette attività, e cosa è cambiato.",
    "standfirst": "Uno è un negozio di orologi a Durazzo che nessuno" + NL +
                  "fuori città riusciva a trovare. Nei 3 mesi dal 2 giugno al" + NL +
                  "30 agosto 2026, Google gli ha mandato 900 clic.",
    # "Gli altri sei" spells the number out because the English spells it out.
    # A translation answers the English; tidying it here and nowhere else is
    # how one page ends up disagreeing with its own twin.
    "proof": "Gli altri sei sono più recenti, quindi lì quello che ottieni "
             "è il sito" + NL +
             "stesso e quello che fa, che puoi andare a guardare. Gli account "
             "pubblicitari" + NL +
             "e le analitiche restano al cliente, ma tutto su questa pagina è "
             "pubblico e verificabile.",
    "band_h": "La tua attività, più facile da trovare.",
    "band_note": "Dicci cosa offri e dove vuoi farti trovare.",
}

# The ink band on all 4 client pages, written once, as in English.
CLIENT_BAND = {
    "src": "26791b40",
    "h": "Vuoi lo stesso per il tuo negozio?",
    "note": "Dicci cosa offri e dove vuoi farti trovare. Ti rispondiamo con "
            "un piano.",
}
