# MHM IT

A small, Dutch-first, dependency-free brochure site. English pages have separate URLs so they can be shared and indexed without JavaScript.

- Run `python3 scripts/build-site.py` to regenerate the brochure pages and sitemap.
- Run `python3 -m http.server 8765` from the repository root to preview.
- Published paths, CNAME, and invoice/quote/VAT tool scripts are retained. The older /factuur.html and /btw.html URLs forward to the equivalent tools.
- The switch on the brochure links directly to the other language. The document and VAT tools themselves remain Dutch.
- Replace a project status in the generator only after confirming its public launch. No payment or donation destination is configured here.
