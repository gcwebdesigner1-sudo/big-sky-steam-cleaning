(() => {
  const d = document, root = d.documentElement, still = matchMedia("(prefers-reduced-motion: reduce)");
  const track = (n) => { if (window.fbq) fbq("track", n); if (window.gtag) gtag("event", n === "Lead" ? "generate_lead" : "contact"); };
  d.querySelectorAll('a[href^="tel:"],a[href^="sms:"]').forEach((a) => a.addEventListener("click", () => track("Contact")));

  // Menu
  const burger = d.querySelector(".burger"), menu = d.getElementById("menu");
  const setMenu = (on) => { menu.hidden = !on; d.body.classList.toggle("menu-open", on); burger.setAttribute("aria-expanded", on); burger.setAttribute("aria-label", on ? "Close menu" : "Open menu"); };
  burger.addEventListener("click", () => setMenu(menu.hidden));
  menu.addEventListener("click", (e) => { if (e.target.closest("a")) setMenu(false); });
  d.addEventListener("keydown", (e) => { if (e.key === "Escape" && !menu.hidden) { setMenu(false); burger.focus(); } });
  matchMedia("(min-width: 961px)").addEventListener("change", () => setMenu(false));

  // "Free quote" buttons go to the contact page when a page has no form
  if (!d.getElementById("get-quote")) d.querySelectorAll('a[href="#get-quote"]').forEach((a) => (a.href = "/big-sky-steam-cleaning/contact/"));

  // Quote form: send without leaving the page, plain POST if scripts fail
  const f = d.getElementById("quote");
  if (f) {
    f.elements.page.value = location.pathname;
    f.addEventListener("submit", async (e) => {
      e.preventDefault();
      const msg = f.querySelector(".form-msg"), btn = f.querySelector("button");
      btn.disabled = true; msg.className = "form-msg"; msg.textContent = "Sending...";
      try {
        const r = await fetch(f.action.replace(".co/", ".co/ajax/"), { method: "POST", headers: { Accept: "application/json" }, body: new FormData(f) });
        const j = await r.json();
        if (!r.ok || String(j.success) !== "true") throw 0;
        track("Lead"); msg.className = "form-msg ok"; msg.textContent = "Got it. We'll call or text you soon."; f.reset();
      } catch (_) { msg.className = "form-msg bad"; msg.textContent = "That didn't go through. Please call or text (406) 677-8967."; }
      btn.disabled = false;
    });
  }

  // Scroll-linked motion. Runs both ways, off for reduced motion.
  const clear = d.querySelector(".clear"); let tick = false;
  const draw = () => {
    tick = false;
    if (still.matches) { root.style.setProperty("--fog", 0); return; }
    root.style.setProperty("--y", Math.min(scrollY, 1200));
    if (clear) { const r = clear.getBoundingClientRect(), t = (innerHeight * 0.35 - r.top) / (r.height - innerHeight * 0.75); root.style.setProperty("--fog", (1 - Math.min(1, Math.max(0, t))).toFixed(3)); }
  };
  const ask = () => { if (!tick) { tick = true; requestAnimationFrame(draw); } };
  addEventListener("scroll", ask, { passive: true }); addEventListener("resize", ask); draw();
})();
