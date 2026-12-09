"use strict";
// Email links are assembled at runtime so the address never appears in the page source.
(function () {
  const u = ["aun", "dre"].join("");
  const d = ["aora", "dev", ".com"].join("");
  for (const el of document.querySelectorAll("[data-mail]")) {
    const subject = el.getAttribute("data-subject");
    el.setAttribute("href", "mailto:" + u + "@" + d + (subject ? "?subject=" + encodeURIComponent(subject) : ""));
  }
  // Highlight the section currently in view in the top nav.
  const links = [...document.querySelectorAll(".nav a[href^='#']")];
  const targets = links.map(a => document.querySelector(a.getAttribute("href"))).filter(Boolean);
  if (!("IntersectionObserver" in window) || !targets.length) return;
  const io = new IntersectionObserver(entries => {
    for (const e of entries) {
      if (!e.isIntersecting) continue;
      for (const a of links) {
        if (a.getAttribute("href") === "#" + e.target.id) a.setAttribute("aria-current", "true");
        else a.removeAttribute("aria-current");
      }
    }
  }, { rootMargin: "-45% 0px -50% 0px" });
  targets.forEach(t => io.observe(t));
})();
