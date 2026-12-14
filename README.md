# Open Science Papers — Portal v0.9-rc4

Source candidate for the institutional portal, 14/12/2026. Eleven navigable content pages plus a 404 page. Nine editorial collections. Continuous publication: each authorized contribution is released individually with its first publication date, stable OSP identifier and a version DOI; annual grouping is not an issue or volume. Preprints are separate bibliographic listings. No external submissions are open.

## Publication
1. Review the public texts, mark/asset rights and the five unchanged template files. `website.site-url` is the intended GitHub Pages address `https://open-science-papers.github.io/`, not proof of a live site. Change it if deployment uses another address.
2. Run `python scripts/refresh_metrics.py` (Python 3.10+), `quarto check`, `quarto render`, `quarto preview`. Verify the navigation, mobile layout, `docs/404.html`, search index, canonical links, Open Graph, sitemap and downloads. The Quarto settings request these features; they are not validated until the real render.
3. Publish only public portal sources/output, never the management package, private records, credentials, filled forms or manuscripts. GitHub Pages: institutional repository `open-science-papers.github.io`, main branch, `/docs`, HTTPS. Verify the actual URL and sitemap; update the Zenodo website link only after confirmation.
4. Cloudflare is OFF. Before activation complete the applicable privacy notice, configure the institutional account/site and insert its official public beacon in `analytics/cloudflare.html`; verify receipt. No API secrets or raw visitor data. Read `analytics/SETUP.md`.

## Updating the catalogue and statistics
Maintain reviewed public metadata in `analytics/records.json`, aggregate Cloudflare period data in `analytics/portal-summary.json` and completed calendar months in `analytics/monthly-history.json`. See the setup instructions. Run the generator before each render. A failed Zenodo request marks the metrics unavailable and exits nonzero; the previously authorized metadata remains visible in the local candidate. Review errors before deploying. There are currently no records or measured traffic. The Cloudflare public aggregates are manually updated; no scheduled or live integration has been configured.

Source package integrity: `sha256sum -c SHA256SUMS.txt` (the manifest excludes itself). The source review does not establish peer review, legal approval, hosting, collection of metrics, or completed Quarto render. Normatives and templates remain unchanged; the rc4 standalone portal supersedes prior portal source snapshots.
