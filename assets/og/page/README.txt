Share cards for the main pages, one per page and language (2026-12-04).

shell.head uses <slug>-<lang>.jpg when it exists for a page, else the site's one card.

To retake them: serve the built site (python -m http.server from the project root), then with any
headless browser at exactly 1200x630, scale 1, reduced motion, fonts loaded:
  - hide the floating WhatsApp button (.wa) and mark every [data-reveal] / [data-reveal-group] in-view;
  - seo, geo, web-design, meta-ads, systems, sap, studio, audit: the top of the page (header and hero);
  - prices: the site header hidden, scrolled to the board (.pb) less 28px;
  - work: the header, the head zone, the intro and the other cases hidden, the Iglisi feature centred.
Save PNG, then JPEG quality 84. Retake when a page's hero changes.
