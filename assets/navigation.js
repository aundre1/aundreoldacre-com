"use strict";
const tabs = [...document.querySelectorAll("[data-tab]")];
const sections = [...document.querySelectorAll(".tab-section")];
function renderTab() {
    const hash = location.hash.slice(1);
    const active = sections.some(section => section.id === hash) ? hash : "home";
    for (const tab of tabs) {
        const isActive = tab.dataset.tab === active;
        for (const name of ["active", "border-b-2", "border-blue-600"]) {
            tab.classList.toggle(name, isActive);
        }
        if (isActive) tab.setAttribute("aria-current", "location");
        else tab.removeAttribute("aria-current");
    }
    for (const section of sections) section.classList.toggle("hidden", section.id !== active);
}
for (const tab of tabs) tab.addEventListener("click", () => {
    history.pushState(null, "", "#" + tab.dataset.tab);
    renderTab();
    window.scrollTo(0, 0);
});
document.querySelector('a[href="#ventures"]').addEventListener("click", event => {
    event.preventDefault();
    document.querySelector('[data-tab="ventures"]').click();
});
window.addEventListener("hashchange", renderTab);
window.addEventListener("popstate", renderTab);
renderTab();
