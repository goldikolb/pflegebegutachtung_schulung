// Steuerung der Präsentation.
// Tasten: → / Leertaste / Bild↓ = weiter · ← / Bild↑ = zurück · Pos1 / Ende
//         O = Übersicht (zum Springen) · N = Sprechernotizen · F = Vollbild
(function () {
  const stage = document.getElementById("stage");
  const slides = Array.from(stage.querySelectorAll(".slide"));
  const progress = document.getElementById("progress");
  const overview = document.getElementById("overview");
  const notes = document.getElementById("notes");
  let current = 0;

  // Fußzeile aus data-Attributen bauen: data-block, data-source
  slides.forEach((s, i) => {
    const f = document.createElement("div");
    f.className = "footer";
    const block = s.dataset.block;
    f.innerHTML =
      (block ? `<span class="pill"><span class="dot"></span>${block}</span>` : "<span></span>") +
      (s.dataset.source ? `<span class="source">${s.dataset.source}</span>` : "<span></span>") +
      `<span class="num">${i + 1}</span>`;
    s.appendChild(f);
  });

  function fit() {
    const k = Math.min(window.innerWidth / 1920, window.innerHeight / 1080);
    stage.style.transform = `translate(-50%, -50%) scale(${k})`;
  }

  function show(i) {
    current = Math.max(0, Math.min(slides.length - 1, i));
    slides.forEach((s, j) => s.classList.toggle("active", j === current));
    progress.style.width = ((current + 1) / slides.length) * 100 + "%";
    history.replaceState(null, "", "#" + (current + 1));
    const n = slides[current].querySelector("aside.notes");
    notes.innerHTML = `<strong>Folie ${current + 1}</strong> – Notizen<br>` + (n ? n.innerHTML : "<em>keine</em>");
    overview.querySelectorAll("button").forEach((b) => b.classList.toggle("current", +b.dataset.i === current));
  }

  // Übersicht: nach Blöcken gruppiert, zum spontanen Überspringen
  function buildOverview() {
    let html = '<h2>Übersicht</h2><div class="hint">Klick springt zur Folie · O oder Esc schließt</div>';
    let lastBlock = null;
    slides.forEach((s, i) => {
      const block = s.dataset.block || "Start";
      if (block !== lastBlock) {
        if (lastBlock !== null) html += "</div></div>";
        html += `<div class="block"><h3>${block}</h3><div class="items">`;
        lastBlock = block;
      }
      const title = s.dataset.title || (s.querySelector("h1") || {}).textContent || "Folie";
      html += `<button data-i="${i}"><span class="n">${i + 1}</span>${title}</button>`;
    });
    html += "</div></div>";
    overview.innerHTML = html;
    overview.addEventListener("click", (e) => {
      const b = e.target.closest("button");
      if (b) { show(+b.dataset.i); overview.classList.remove("open"); }
    });
  }

  document.addEventListener("keydown", (e) => {
    const k = e.key;
    if (["ArrowRight", "PageDown", " ", "Enter"].includes(k)) { e.preventDefault(); show(current + 1); }
    else if (["ArrowLeft", "PageUp", "Backspace"].includes(k)) { e.preventDefault(); show(current - 1); }
    else if (k === "Home") show(0);
    else if (k === "End") show(slides.length - 1);
    else if (k === "o" || k === "O") overview.classList.toggle("open");
    else if (k === "Escape") overview.classList.remove("open");
    else if (k === "n" || k === "N") notes.classList.toggle("open");
    else if (k === "f" || k === "F") {
      if (document.fullscreenElement) document.exitFullscreen(); else document.documentElement.requestFullscreen();
    }
  });
  stage.addEventListener("click", (e) => {
    if (e.target.closest("a")) return;
    show(current + (e.clientX > window.innerWidth / 3 ? 1 : -1));
  });

  window.addEventListener("resize", fit);
  buildOverview();
  fit();
  show((parseInt(location.hash.slice(1), 10) || 1) - 1);
})();
