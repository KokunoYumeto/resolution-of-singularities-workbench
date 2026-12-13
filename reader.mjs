const books = {
  I: {
    title: "Paper I · Strict log resolution over quasi-excellent schemes",
    file: "Strict-log-resolution-I.pdf", pages: 805, paper: true,
    stops: [
      [1, "Theorem 1.1"], [3, "Proof routes"], [9, "Index of constructions"],
      [10, "Anisotropy over the residue extension"], [11, "Newton approximation"],
      [12, "Control of the centre"], [16, "Descent from the closed fibre"],
      [29, "Valuation charts"], [119, "Descent on the dimension"], [327, "Relative resolution over a field"],
      [394, "One chart for all actions"], [626, "The marked projective problem"],
      [798, "The two field conclusions"], [799, "Proof of Theorem 1.1"], [800, "References"]
    ]
  },
  II: {
    title: "Paper II · Semistable models, foliations and factorization",
    file: "Strict-log-resolution-II.pdf", pages: 518, paper: true,
    stops: [
      [1, "Main statements"], [2, "Input from Paper I"], [3, "Reading routes"], [4, "Contents"],
      [7, "Consequences of strict log resolution"], [15, "Taylor translation"], [25, "Semistable models"],
      [200, "Separable covers"], [231, "Foliations in characteristic zero"], [312, "Foliations by curves"],
      [327, "Principalization in large characteristic"], [483, "Weak factorization"],
      [511, "References"], [518, "Index of constructions"]
    ]
  },
  specialist: {
    title: "Specialist edition", file: "Strict-log-resolution-specialist.pdf", pages: 1315,
    stops: [
      [1, "Theorem 1.1"], [3, "Proof routes"], [5, "Contents and attribution"],
      [12, "The evaluation ideal"], [15, "The closed-point test"], [16, "Descent from the closed fibre"],
      [18, "The centre on the good locus"], [29, "Valuation charts"], [119, "Descent on the dimension"],
      [241, "A change of centre"], [321, "Local monomialization"], [327, "Relative resolution over a field"],
      [394, "One chart for all actions"], [626, "The marked projective problem"],
      [694, "Mixed characteristic"], [798, "The two field conclusions"], [799, "Proof of Theorem 1.1"],
      [800, "Consequences"], [808, "Taylor translation"], [818, "Semistable models"],
      [1024, "Foliations in characteristic zero"], [1105, "Foliations by curves"],
      [1120, "Large characteristic"], [1276, "Weak factorization"], [1304, "References"],
      [1314, "Index of constructions"]
    ]
  },
  detailed: {
    title: "Detailed proof supplement", file: "Strict-log-resolution-detailed.pdf", pages: 2809,
    stops: [
      [1, "Reader’s guide"], [2, "Strict log resolution"], [3, "The cusp and the boundary"],
      [7, "Routes A–B · Resolution"], [8, "Routes C–D · Local constructions"],
      [9, "Routes E–F · Functoriality and reduction"], [10, "Routes G–H · Foliations and centres"],
      [11, "Results by hypothesis"], [13, "The twelve parts"], [16, "History"], [21, "Authorship"],
      [22, "The nine papers"], [26, "Contents"], [34, "I · Valued fields"], [206, "II · Henselian geometry"],
      [422, "III · Polynomial separation"], [506, "IV · Descent through finite charts"],
      [733, "V · Polynomial families"], [946, "VI · Deck actions"], [1562, "VII · Mixed characteristic"],
      [1856, "VIII · Valued-ground flows"], [1866, "IX · Forward stability"], [1867, "Resolution over a field"],
      [1998, "X · Functorial principalization"], [2120, "XI · Semistable reduction"],
      [2419, "Theorem 215.1"], [2420, "The ideal of the centre"], [2423, "Mixed characteristic"],
      [2427, "Descent"], [2429, "Global induction"], [2432, "Several ideals"], [2433, "Valuation rings"],
      [2439, "XII · Large characteristic"], [2538, "Questions"], [2545, "Literature notes"],
      [2557, "Bibliography"], [2591, "Index of terms"], [2596, "Chapters and papers"],
      [2659, "Proofs omitted in the papers"]
    ]
  }
};

const $ = selector => document.querySelector(selector);
const key = new URLSearchParams(location.search).get("book");
const book = Object.hasOwn(books, key) ? books[key] : books.specialist;
const roman = ["i", "ii", "iii", "iv", "v", "vi"];
const printedPage = n => key === "II" ? n <= 6 ? roman[n-1] : n+793 : n;
const downloadBase = "https://github.com/KokunoYumeto/resolution-of-singularities-workbench/releases/download/strict-log-resolution-2026-12-13/";
const sheet = $("#sheet"), viewport = $("#viewport"), field = $("#number");
let pdf, engine, current, generation = 0, renderTask, width;

$("#book-title").textContent = book.title;
document.title = book.title + " · Strict log resolution";
$("#download-pdf").href = (book.paper ? "" : downloadBase) + book.file;
$("#download-pdf").download = book.file;
$("#amount").textContent = "/ " + book.pages;
if (book.paper) {
  $(".return").textContent = "← Both papers";
  $(".return").href = "./#papers";
}
if (key === "II") {
  $("#numbering").hidden = false;
  $('label[for="number"]').textContent = "PDF page";
  field.removeAttribute("pattern");
  field.setAttribute("inputmode","text");
  field.setAttribute("aria-describedby","numbering");
}
$("#fallback").hidden = true;
for (const part of [$(".tools"), $(".files"), $(".help")]) part.hidden = false;
for (const [page, label] of book.stops) {
  const opt = document.createElement("option");
  opt.value = page;
  opt.textContent = printedPage(page) + " · " + label;
  $("#routes").append(opt);
}
function announce(message, ready = false) {
  $("#status").classList.toggle("ready", ready);
  $("#status").textContent = message;
}
function go(page) {
  if (!Number.isInteger(page) || page < 1 || page > book.pages) return;
  if (page === current) {
    showPage();
    return;
  }
  location.hash = "page=" + page;
}
function addressChanged() {
  const n = Number(new URLSearchParams(location.hash.slice(1)).get("page"));
  current = Number.isInteger(n) && n >= 1 && n <= book.pages ? n : 1;
  field.value = current;
  if (key === "II") $("#printed").textContent = "Printed p. " + printedPage(current);
  field.setCustomValidity("");
  $("#prev").disabled = current === 1;
  $("#next").disabled = current === book.pages;
  $("#open-pdf").href = $("#native").href = book.file + "#page=" + current;
  $("#routes").value = "";
  if (pdf) showPage();
}
$("#prev").addEventListener("click", () => go(current - 1));
$("#next").addEventListener("click", () => go(current + 1));
$("#routes").addEventListener("change", e => {
  if (e.target.value) go(Number(e.target.value));
  e.target.value = "";
});
$("#zoom").addEventListener("change", () => showPage(false));
field.addEventListener("input", () => field.setCustomValidity(""));
$("#pages").addEventListener("submit", e => {
  e.preventDefault();
  let page = Number(field.value);
  if (key === "II") {
    const front = roman.indexOf(field.value.trim().toLowerCase());
    if (front !== -1) page = front + 1;
    else if (page >= 800 && page <= 1311) page -= 793;
  }
  if (!Number.isInteger(page) || page < 1 || page > book.pages) {
    field.setCustomValidity(key === "II" ? "Enter a PDF page from 1 to 518 or a printed page from i to vi or 800 to 1311." : "Enter a page from 1 to " + book.pages + ".");
    field.reportValidity();
    return;
  }
  field.value = page;
  go(page);
});
window.addEventListener("keydown", e => {
  if (e.altKey || e.ctrlKey || e.metaKey || e.shiftKey || e.defaultPrevented ||
      e.target.matches?.("input, select, textarea, [contenteditable]")) return;
  if (e.key === "ArrowLeft" || e.key === "ArrowRight") {
    e.preventDefault();
    go(current + (e.key === "ArrowLeft" ? -1 : 1));
  }
});
window.addEventListener("hashchange", addressChanged);
let resizeTimer;
window.addEventListener("resize", () => {
  clearTimeout(resizeTimer);
  resizeTimer = setTimeout(() => {
    if (pdf && width !== viewport.clientWidth) showPage(false);
  }, 180);
});

async function addLinks(page, view, run) {
  const annotations = await page.getAnnotations();
  const links = await Promise.allSettled(annotations.filter(a => a.subtype === "Link").map(async a => {
    const anchor = document.createElement("a");
    if (a.dest) {
      const dest = typeof a.dest === "string" ? await pdf.getDestination(a.dest) : a.dest;
      if (!dest) return;
      const index = typeof dest[0] === "number" ? dest[0] : await pdf.getPageIndex(dest[0]);
      if (!Number.isInteger(index) || index < 0 || index >= book.pages) return;
      anchor.href = "#page=" + (index + 1);
      anchor.title = "Go to page " + printedPage(index + 1);
    } else if (/^https?:\/\//i.test(a.url)) {
      const peer = /^https:\/\/kokunoyumeto\.github\.io\/resolution-of-singularities-workbench\/Strict-log-resolution-(II?)\.pdf(?:#page=(\d+))?$/i.exec(a.url);
      if (peer) {
        const n = Number(peer[2] || 1);
        anchor.href = "read.html?book=" + peer[1] + "#page=" + n;
        anchor.title = "Paper " + peer[1] + ", PDF page " + n;
      } else {
        anchor.href = a.url;
        anchor.title = a.url;
        anchor.rel = "noopener noreferrer";
        anchor.target = "_blank";
      }
    } else return;
    anchor.setAttribute("aria-label", anchor.title);
    const [x0, y0] = view.convertToViewportPoint(a.rect[0], a.rect[1]);
    const [x1, y1] = view.convertToViewportPoint(a.rect[2], a.rect[3]);
    Object.assign(anchor.style, {
      left: Math.min(x0, x1) + "px", top: Math.min(y0, y1) + "px",
      width: Math.abs(x1 - x0) + "px", height: Math.abs(y1 - y0) + "px"
    });
    return anchor;
  }));
  if (run === generation) {
    for (const link of links) if (link.status === "fulfilled" && link.value) sheet.append(link.value);
  }
}
function failure() {
  viewport.hidden = true;
  announce("This page could not be displayed here. Use Open full PDF above to continue reading.");
}
async function showPage(reset = true) {
  if (!pdf) return;
  const run = ++generation;
  const number = current;
  renderTask?.cancel();
  renderTask = null;
  announce("Loading page " + number + "…", !viewport.hidden);
  try {
    const page = await pdf.getPage(number);
    if (run !== generation) return;
    viewport.hidden = false;
    width = viewport.clientWidth;
    const css = getComputedStyle(viewport);
    const available = width - parseFloat(css.paddingLeft) - parseFloat(css.paddingRight);
    const target = Math.floor(Math.min(860, available) * Number($("#zoom").value));
    const view = page.getViewport({ scale: target / page.getViewport({ scale: 1 }).width });
    const scale = Math.min(2.5, Math.max(1.5, window.devicePixelRatio || 1), Math.sqrt(10000000 / (view.width * view.height)));
    const canvas = document.createElement("canvas");
    canvas.width = Math.ceil(view.width * scale);
    canvas.height = Math.ceil(view.height * scale);
    canvas.setAttribute("aria-label", book.title + ", page " + number);
    const task = page.render({ canvas, canvasContext: canvas.getContext("2d"),
      transform: [scale, 0, 0, scale, 0, 0], viewport: view });
    renderTask = task;
    await task.promise;
    if (run !== generation) return;
    renderTask = null;
    sheet.style.width = target + "px";
    sheet.style.height = Math.ceil(view.height) + "px";
    sheet.style.setProperty("--total-scale-factor", view.scale);
    sheet.style.setProperty("--scale-factor", view.scale);
    sheet.replaceChildren(canvas);
    if (reset) {
      viewport.scrollLeft = 0;
      if (viewport.getBoundingClientRect().top < $(".tools").offsetHeight - 1)
        viewport.scrollIntoView({block: "start"});
    }
    announce("Page " + number + " of " + book.pages, true);
    addLinks(page, view, run).catch(() => {});
    try {
      const text = document.createElement("div");
      text.className = "text";
      sheet.append(text);
      const layer = new engine.TextLayer({ textContentSource: page.streamTextContent(), container: text, viewport: view });
      await layer.render();
    } catch { /* The canvas stays usable when a text layer is unavailable. */ }
    page.cleanup();
  } catch (error) {
    if (run === generation && error.name !== "RenderingCancelledException") failure();
  }
}

addressChanged();
announce("Opening " + book.title.toLowerCase() + "…");
try {
  engine = await import("./pdf.min.mjs");
  engine.GlobalWorkerOptions.workerSrc = new URL("./pdf.worker.min.mjs", import.meta.url).href;
  pdf = await engine.getDocument({ url: new URL(book.file, location.href).href,
    rangeChunkSize: 524288, useWasm: false, isEvalSupported: false }).promise;
  if (pdf.numPages !== book.pages) throw new Error("Unexpected page count");
  await showPage();
} catch { failure(); }
