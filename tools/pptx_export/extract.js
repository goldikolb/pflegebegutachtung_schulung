// Läuft im Browser: liest jede Folie aus dem DOM und schreibt eine JSON-Beschreibung in <pre id="OUT">.
(function () {
  const st = document.createElement('style');
  st.textContent = '*{font-family: Arial, sans-serif !important} .mono, code {font-family: "Courier New", monospace !important}';
  document.head.appendChild(st);

  function parseColor(c) {
    if (!c) return null;
    const m = c.match(/rgba?\(([^)]+)\)/);
    if (!m) return null;
    const p = m[1].split(/[ ,/]+/).filter(Boolean).map(Number);
    const a = p.length > 3 ? p[3] : 1;
    if (a === 0) return null;
    const hex = p.slice(0, 3).map(v => Math.round(v).toString(16).padStart(2, '0')).join('').toUpperCase();
    return { hex, alpha: a };
  }
  const px = v => parseFloat(v) || 0;

  function run() {
    const stage = document.getElementById('stage');
    stage.style.transform = 'none';
    stage.style.left = '0'; stage.style.top = '0';
    const slides = [...stage.querySelectorAll('.slide')];
    const out = [];
    slides.forEach((s, si) => {
      slides.forEach(x => x.classList.remove('active'));
      s.classList.add('active');
      const sr = s.getBoundingClientRect();
      const items = [];
      const rel = r => ({ x: r.left - sr.left, y: r.top - sr.top, w: r.width, h: r.height });

      function visible(el) {
        const cs = getComputedStyle(el);
        if (cs.display === 'none' || cs.visibility === 'hidden') return false;
        if (el.closest('aside.notes')) return false;
        return true;
      }

      function boxShape(el, cs, rect, kind) {
        const bg = parseColor(cs.backgroundColor);
        const sides = ['Top', 'Right', 'Bottom', 'Left'].map(sd => ({
          w: px(cs['border' + sd + 'Width']), st: cs['border' + sd + 'Style'], c: parseColor(cs['border' + sd + 'Color'])
        })).map(b => (b.w > 0 && b.st !== 'none' && b.c) ? b : null);
        const allSame = sides.every(b => b && sides[0] && b.w === sides[0].w && b.c.hex === sides[0].c.hex && b.st === sides[0].st);
        const radius = Math.min(px(cs.borderTopLeftRadius), rect.h / 2, rect.w / 2);
        if (bg || allSame) {
          items.push({
            t: 'rect', ...rect, r: radius, fill: bg,
            line: allSame ? { w: sides[0].w, c: sides[0].c, dash: sides[0].st } : null
          });
        }
        if (!allSame) {
          sides.forEach((b, i) => {
            if (!b) return;
            const r = rect;
            const g = [
              { x: r.x, y: r.y, w: r.w, h: b.w },
              { x: r.x + r.w - b.w, y: r.y, w: b.w, h: r.h },
              { x: r.x, y: r.y + r.h - b.w, w: r.w, h: b.w },
              { x: r.x, y: r.y, w: b.w, h: r.h }][i];
            items.push({ t: 'rect', ...g, r: 0, fill: b.c, line: null });
          });
        }
      }

      function pseudo(el, cs) {
        const ps = getComputedStyle(el, '::before');
        if (!ps || ps.content === 'none' || ps.content === 'normal') return null;
        const content = ps.content.replace(/^["']|["']$/g, '');
        if (ps.position === 'absolute') {
          const er = el.getBoundingClientRect();
          const bl = px(cs.borderLeftWidth), bt = px(cs.borderTopWidth);
          const left = ps.left === 'auto' ? 0 : px(ps.left);
          const top = ps.top === 'auto' ? 0 : px(ps.top);
          let w = ps.width === 'auto' ? 0 : px(ps.width);
          let h = ps.height === 'auto' ? 0 : px(ps.height);
          if (ps.right !== 'auto' && ps.left !== 'auto') w = el.clientWidth - left - px(ps.right);
          const x = er.left - sr.left + bl + left, y = er.top - sr.top + bt + top;
          const bg = parseColor(ps.backgroundColor);
          const brd = px(ps.borderTopWidth) > 0 ? { w: px(ps.borderTopWidth), c: parseColor(ps.borderTopColor), dash: ps.borderTopStyle } : null;
          if (bg || brd) items.push({ t: 'rect', x, y, w: w || 1, h: h || 1, r: Math.min(px(ps.borderTopLeftRadius), (h || 1) / 2), fill: bg, line: brd });
          if (content) {
            items.push({ t: 'text', x, y: y, w: 40, h: px(ps.lineHeight) || px(ps.fontSize) * 1.3, align: 'left',
              paras: [[{ text: content, size: px(ps.fontSize), bold: px(ps.fontWeight) >= 600, italic: false, color: parseColor(ps.color), font: 'Arial', cs: 0 }]],
              lh: px(ps.lineHeight) || px(ps.fontSize) * 1.3 });
          }
          return null;
        }
        return content ? { text: content, ps } : null;
      }

      // Textbesitzer: nächster Vorfahr, der nicht "inline" ist
      function owner(node) {
        let e = node.parentElement;
        while (e && getComputedStyle(e).display === 'inline') e = e.parentElement;
        return e;
      }

      const textOwners = new Map(); // owner -> list of runs (in DOM order)
      function addRun(own, run) {
        if (!textOwners.has(own)) textOwners.set(own, []);
        textOwners.get(own).push(run);
      }
      function runStyle(el, text, extra) {
        const cs = getComputedStyle(el);
        let t = text;
        if (cs.textTransform === 'uppercase') t = t.toUpperCase();
        const link = el.closest('a');
        return Object.assign({
          text: t, size: px(cs.fontSize), bold: (parseInt(cs.fontWeight) || 400) >= 600,
          italic: cs.fontStyle === 'italic', color: parseColor(cs.color),
          font: /Courier/.test(cs.fontFamily) ? 'Courier New' : 'Arial',
          cs: cs.letterSpacing === 'normal' ? 0 : px(cs.letterSpacing),
          link: link ? link.getAttribute('href') : null
        }, extra || {});
      }

      function walk(el) {
        if (!visible(el)) return;
        const cs = getComputedStyle(el);
        const tag = el.tagName.toLowerCase();
        if (el !== s) {
          if (tag === 'img') {
            const r = rel(el.getBoundingClientRect());
            items.push({ t: 'img', ...r, src: decodeURIComponent(el.src.replace('file://', '')) });
            return;
          }
          if (tag === 'svg') {
            const r = rel(el.getBoundingClientRect());
            const clone = el.cloneNode(true);
            clone.setAttribute('xmlns', 'http://www.w3.org/2000/svg');
            clone.setAttribute('width', Math.round(r.w)); clone.setAttribute('height', Math.round(r.h));
            clone.setAttribute('fill', cs.fill === 'none' || !parseColor(cs.fill) ? 'none' : cs.fill);
            clone.setAttribute('stroke', cs.stroke);
            clone.setAttribute('stroke-width', cs.strokeWidth);
            clone.setAttribute('stroke-linecap', 'round'); clone.setAttribute('stroke-linejoin', 'round');
            items.push({ t: 'svg', ...r, svg: clone.outerHTML.replace(/currentColor/g, cs.color) });
            return;
          }
          if (cs.display === 'inline') {
            const rs = el.getClientRects();
            if (rs.length) boxShape(el, cs, rel(rs[0]), 'inline');
          } else {
            boxShape(el, cs, rel(el.getBoundingClientRect()));
          }
        }
        const ps = pseudo(el, cs);
        if (ps) {
          addRun(cs.display === 'inline' ? owner(el.firstChild || el) : el,
            Object.assign(runStyle(el, ps.text), {
              size: px(ps.ps.fontSize), bold: (parseInt(ps.ps.fontWeight) || 400) >= 600, color: parseColor(ps.ps.color), node: null
            }));
        }
        for (const ch of el.childNodes) {
          if (ch.nodeType === 3) {
            const raw = ch.textContent.replace(/\s+/g, ' ');
            if (!raw.trim() && !/ /.test(raw)) continue;
            const own = cs.display === 'inline' ? owner(ch) : el;
            if ([...own.children].some(c => /^inline-(block|flex)$/.test(getComputedStyle(c).display)) && raw.trim()) {
              // Text neben Kästchen: jeden Textknoten einzeln setzen
              const rg = document.createRange(); rg.selectNodeContents(ch);
              const q = rg.getBoundingClientRect();
              const rs = runStyle(el, raw.trim());
              items.push({ t: 'text', x: q.left - sr.left, y: q.top - sr.top, w: q.width, h: q.height, align: 'left', paras: [[rs]], lh: q.height });
              continue;
            }
            addRun(own, Object.assign(runStyle(el, raw), { node: ch }));
          } else if (ch.nodeType === 1) {
            if (ch.tagName === 'BR') { addRun(cs.display === 'inline' ? owner(ch) : el, { br: true }); continue; }
            walk(ch);
          }
        }
        // Text dieses Besitzers nach dem Unterbaum ausgeben
        if (textOwners.has(el)) {
          const runs = textOwners.get(el);
          textOwners.delete(el);
          // Rechteck = Vereinigung der Textrechtecke
          let L = 1e9, T = 1e9, R = -1e9, B = -1e9;
          runs.forEach(rn => {
            if (!rn.node) return;
            const rg = document.createRange(); rg.selectNodeContents(rn.node);
            [...rg.getClientRects()].forEach(q => {
              if (!q.width && !q.height) return;
              L = Math.min(L, q.left); T = Math.min(T, q.top); R = Math.max(R, q.right); B = Math.max(B, q.bottom);
            });
          });
          if (R < L) return;
          // Absätze an <br> trennen, Leerraum wie CSS zusammenfassen
          const paras = [[]];
          runs.forEach(rn => { if (rn.br) paras.push([]); else paras[paras.length - 1].push(rn); });
          paras.forEach(p => {
            p.forEach((rn, i) => { if (i === 0) rn.text = rn.text.replace(/^\s+/, ''); });
            for (let i = 1; i < p.length; i++) if (/\s$/.test(p[i - 1].text)) p[i].text = p[i].text.replace(/^\s+/, '');
            if (p.length) p[p.length - 1].text = p[p.length - 1].text.replace(/\s+$/, '');
          });
          const clean = paras.map(p => p.filter(r => r.text !== '').map(r => { const o = Object.assign({}, r); delete o.node; return o; }));
          if (!clean.some(p => p.length)) return;
          let align = cs.textAlign; if (align === 'start') align = 'left'; if (align === 'end') align = 'right';
          if ((cs.display === 'flex' || cs.display === 'inline-flex') && cs.justifyContent === 'center') align = 'center';
          const lh = cs.lineHeight === 'normal' ? px(cs.fontSize) * 1.2 : px(cs.lineHeight);
          items.push({ t: 'text', x: L - sr.left, y: T - sr.top, w: R - L, h: B - T, align, paras: clean, lh });
        }
      }
      walk(s);
      const n = s.querySelector('aside.notes');
      let notes = '';
      if (n) notes = [...n.querySelectorAll('li, p')].map(e => (e.tagName === 'LI' ? '• ' : '') + e.textContent.replace(/\s+/g, ' ').trim()).join('\n');
      out.push({ n: si + 1, title: s.dataset.title || '', section: s.dataset.block || 'Start', bg: parseColor(getComputedStyle(s).backgroundColor), items, notes });
    });
    const pre = document.createElement('pre'); pre.id = 'OUT';
    pre.textContent = JSON.stringify(out);
    document.body.appendChild(pre);
  }
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => setTimeout(run, 200)); else window.addEventListener('load', run);
})();
