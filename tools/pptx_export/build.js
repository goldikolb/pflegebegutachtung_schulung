// Baut die PPTX-Fassung aus slides.json (vom Browser vermessene HTML-Folien).
const fs = require('fs');
const path = require('path');
const pptxgen = require('pptxgenjs');
const sharp = require('sharp');

const OUT = process.argv[2];
const data = JSON.parse(fs.readFileSync(path.join(__dirname, 'slides.json'), 'utf8'));
const IN = 13.333 / 1920;          // px -> Zoll
const PT = 0.5;                    // px -> Punkt (1920 px = 960 pt)
const i = v => +(v * IN).toFixed(4);

(async () => {
  const pres = new pptxgen();
  pres.layout = 'LAYOUT_WIDE';
  pres.title = 'Pflegebegutachtung – und wie baue ich mir ein Second Brain?';
  pres.author = 'Schulung Pflegebegutachtung';
  pres.theme = { headFontFace: 'Arial', bodyFontFace: 'Arial' };

  let lastSection = null;
  for (const s of data) {
    if (s.section !== lastSection) { pres.addSection({ title: s.section }); lastSection = s.section; }
    const slide = pres.addSlide({ sectionTitle: s.section });
    slide.background = { color: s.bg ? s.bg.hex : 'FFFFFF' };
    let k = 0;
    for (const it of s.items) {
      k++;
      const name = `s${s.n}-${it.t}-${k}`;
      if (it.x > 1920 || it.y > 1080 || it.w < 0.5 || it.h < 0.5) continue;
      if (it.t === 'rect') {
        if (!it.fill && !it.line) continue;
        const o = { x: i(it.x), y: i(it.y), w: i(it.w), h: i(it.h), objectName: name };
        o.fill = it.fill ? { color: it.fill.hex, transparency: Math.round((1 - it.fill.alpha) * 100) } : { type: 'none' };
        o.line = it.line ? { color: it.line.c.hex, width: Math.max(0.5, it.line.w * PT), dashType: it.line.dash === 'dashed' ? 'dash' : (it.line.dash === 'dotted' ? 'sysDot' : 'solid') } : { type: 'none' };
        let shape = pres.ShapeType.rect;
        if (it.r > 0.5) {
          if (it.r >= Math.min(it.w, it.h) / 2 - 0.5 && Math.abs(it.w - it.h) < 1) shape = pres.ShapeType.ellipse;
          else { shape = pres.ShapeType.roundRect; o.rectRadius = i(Math.min(it.r, Math.min(it.w, it.h) / 2)); }
        }
        slide.addShape(shape, o);
      } else if (it.t === 'img') {
        slide.addImage({ path: it.src, x: i(it.x), y: i(it.y), w: i(it.w), h: i(it.h), altText: 'Wissensnetz des Wikis (Graph-Ansicht)', objectName: name });
      } else if (it.t === 'svg') {
        try {
          const buf = await sharp(Buffer.from(it.svg), { density: 300 }).resize(Math.max(64, Math.round(it.w * 4))).png().toBuffer();
          slide.addImage({ data: 'image/png;base64,' + buf.toString('base64'), x: i(it.x), y: i(it.y), w: i(it.w), h: i(it.h), objectName: name });
        } catch (e) { console.error('svg fail', s.n, e.message); }
      } else if (it.t === 'text') {
        if (it.h >= it.lh * 1.5) it.paras = it.paras.flatMap(p => {
          const k = p.findIndex(r => r.text.includes('\u00AD'));
          if (k < 0) return [p];
          const [a, b] = p[k].text.split('\u00AD');
          return [[...p.slice(0, k), { ...p[k], text: a + '-' }], [{ ...p[k], text: b }, ...p.slice(k + 1)]];
        });
        const runs = [];
        it.paras.forEach((p, pi) => {
          if (!p.length) { runs.push({ text: '', options: { breakLine: true } }); return; }
          p.forEach((r, ri) => {
            const o = {
              fontFace: r.font || 'Arial', fontSize: +(r.size * PT).toFixed(1), bold: !!r.bold, italic: !!r.italic,
              color: r.color ? r.color.hex : '000000'
            };
            if (r.cs) o.charSpacing = +(r.cs * PT).toFixed(1);
            if (r.color && r.color.alpha < 1) o.transparency = Math.round((1 - r.color.alpha) * 100);
            if (r.link && r.link !== '#') o.hyperlink = { url: r.link, tooltip: r.link };
            if (ri === p.length - 1 && pi < it.paras.length - 1) o.breakLine = true;
            runs.push({ text: r.text.replace(/­/g, ''), options: o });
          });
        });
        const pad = 8 + it.w * 0.05; // etwas Luft gegen Umbrüche durch Rundung
        let x = it.x, w = it.w + pad;
        if (it.align === 'center') x -= pad / 2;
        else if (it.align === 'right') x -= pad;
        slide.addText(runs, {
          x: i(x), y: i(it.y), w: i(w), h: i(it.h + 2), margin: 0, valign: 'top', align: it.align === 'justify' ? 'left' : it.align,
          lineSpacing: +(Math.max(it.lh, Math.max(...it.paras.flat().map(r => r.size || 0)) * 1.15) * PT).toFixed(1), wrap: !(it.paras.length === 1 && it.h < it.lh * 1.5), fit: 'none', isTextBox: true, objectName: name
        });
      }
    }
    if (s.notes) slide.addNotes(s.notes);
  }
  await pres.writeFile({ fileName: OUT });
  console.log('geschrieben', OUT);
})();
