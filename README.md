# Radhika Developers - website

Plain HTML/CSS/JS (no build step needed to run). Open index.html or upload the folder to any hosting.

## Domain
Placeholder domain: radhikadevelopers.in (used in canonical tags, sitemap.xml, robots.txt).
Change it in tools/build.py -> CONFIG["domain"], then run:  python3 tools/build.py

## Edit content
- tools/build.py -> CONFIG (phone, email, address, map, social links) and PROJECTS list
- After editing run `python3 tools/build.py` to regenerate all pages.

## Replace placeholders
- assets/projects/*.svg are placeholder illustrations. Swap with real renders (keep file names, or change extension in build.py).
- Contact details, awards, testimonials and stats on the pages are sample text.
- assets/hero.mp4 is the home page video (muted autoplay; sound button bottom-right).
  Tip: for faster loading, compress with: ffmpeg -i hero.mp4 -vcodec libx264 -crf 28 -an hero-web.mp4

## Forms
Static site: forms open WhatsApp with details pre-filled. For direct submissions connect Formspree/Web3Forms or your backend in js/main.js.

## Test locally
python3 -m http.server 8000   then open http://localhost:8000
