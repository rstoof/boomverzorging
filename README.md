# Groene Boomverzorging

Statische website (HTML, één CSS-bestand, minimale JS) voor Groene Boomverzorging, Abcoude. Gehost op GitHub Pages: https://boomverzorging.green

Doel van de site: bezoekers laten bellen (06 26 01 89 28).

## Opbouw
- `index.html`, `diensten.html`, `werkgebied.html`, `about.html`, `contact.html`, `privacy.html`
- `bomen-snoeien.html`, `bomen-rooien.html`, `stobbenfrezen.html`, `boominspectie.html` (één pagina per dienst, met FAQ en structured data)
- `css/styles.css`, `js/main.js` (alleen het mobiele menu)
- `llms.txt`, `robots.txt`, `sitemap.xml`

## Werkafspraken
- Nieuwe pagina: kopieer header, footer en belbalk van een bestaande pagina, voeg de pagina toe aan `sitemap.xml` en `llms.txt`.
- Alleen feiten op de site die kloppen: geen prijzen, certificeringen of jaren ervaring zonder bevestiging van de eigenaar.
- Geen externe fonts of trackers (privacy).
- Afbeeldingen: geef `width` en `height` mee.

## Deployment
Push naar `main`; GitHub Pages publiceert automatisch. Domein via `CNAME`.
