"use strict";
(function () {
  // Email links are assembled at runtime so the address never appears in page source.
  const addr = ["aun", "dre"].join("") + "@" + ["aora", "dev", ".com"].join("");
  for (const el of document.querySelectorAll("[data-mail]")) {
    const s = el.getAttribute("data-subject");
    el.setAttribute("href", "mailto:" + addr + (s ? "?subject=" + encodeURIComponent(s) : ""));
  }

  // Mobile menu.
  const btn = document.querySelector(".menu-btn");
  const menu = document.getElementById("site-menu");
  if (btn && menu) {
    btn.addEventListener("click", () => {
      const open = menu.classList.toggle("open");
      menu.classList.toggle("hidden", !open);
      btn.setAttribute("aria-expanded", String(open));
    });
  }

  // Gallery album filter.
  const chips = [...document.querySelectorAll(".chip")];
  const items = [...document.querySelectorAll(".g-item")];
  for (const c of chips) {
    c.addEventListener("click", () => {
      const a = c.dataset.album;
      chips.forEach(x => { const on = x === c; x.classList.toggle("chip-on", on); x.setAttribute("aria-pressed", String(on)); });
      items.forEach(i => { i.hidden = !(a === "all" || i.dataset.album === a); });
    });
  }

  // Lightbox with previous/next across the currently visible photos.
  const box = document.getElementById("lightbox");
  if (!box || typeof box.showModal !== "function") return;
  const img = box.querySelector("img"), cap = box.querySelector(".lb-cap");
  let idx = 0;
  const visible = () => items.filter(i => !i.hidden).map(i => i.querySelector("button"));
  const show = b => { img.src = b.dataset.full; img.alt = b.dataset.caption; cap.textContent = b.dataset.caption; };
  const step = d => { const v = visible(); idx = (idx + d + v.length) % v.length; show(v[idx]); };
  items.forEach(i => i.querySelector("button").addEventListener("click", e => {
    const b = e.currentTarget; idx = visible().indexOf(b); show(b); box.showModal();
  }));
  box.querySelector(".lb-close").addEventListener("click", () => box.close());
  box.querySelector(".lb-prev").addEventListener("click", () => step(-1));
  box.querySelector(".lb-next").addEventListener("click", () => step(1));
  box.addEventListener("click", e => { if (e.target === box) box.close(); });
  box.addEventListener("keydown", e => { if (e.key === "ArrowLeft") step(-1); if (e.key === "ArrowRight") step(1); });
})();
