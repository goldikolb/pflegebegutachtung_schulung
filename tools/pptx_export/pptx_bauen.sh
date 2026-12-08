#!/bin/zsh
# Baut praesentation/Pflegebegutachtung_Schulung.pptx aus praesentation/index.html.
# Voraussetzungen: Google Chrome, Node.js. Beim ersten Lauf: (cd tools/pptx_export && npm install pptxgenjs sharp)
set -e
HIER="${0:A:h}"; P="$HIER/../../praesentation"
cp "$HIER/extract.js" "$P/_extract.js"
sed 's#<script src="assets/deck.js"></script>#<script src="assets/deck.js"></script><script src="_extract.js"></script>#' "$P/index.html" > "$P/_extract.html"
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --window-size=1920,1080 \
  --virtual-time-budget=5000 --dump-dom "file://$P/_extract.html" 2>/dev/null \
  | python3 -c "import sys,re,html;d=sys.stdin.read();m=re.search(r'<pre id=\"OUT\">(.*?)</pre>',d,re.S);open('$HIER/slides.json','w').write(html.unescape(m.group(1)))"
rm "$P/_extract.html" "$P/_extract.js"
node "$HIER/build.js" "$P/Pflegebegutachtung_Schulung.pptx"
zip -dq "$P/Pflegebegutachtung_Schulung.pptx" '*/' 2>/dev/null || true
rm "$HIER/slides.json"
