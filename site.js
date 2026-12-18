// Runs first, so a later error can never leave the sections hidden.
// Sections play their entrance once as they arrive (CSS holds the motion; without JS everything just shows).
const io = new IntersectionObserver(es => es.forEach(en => {
  if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
}), { threshold: 0.2 });
document.querySelectorAll(".app, .promise, .close").forEach(el => io.observe(el));

// The visitor's OS (os-win / os-linux / os-mac / os-mobile) is set by the inline script in <head>.

// Remember a language picked by hand.
document.querySelectorAll("[data-set-lang]").forEach(a => a.addEventListener("click", () => {
  try { localStorage.setItem("lang", a.dataset.setLang); } catch (e) {}
}));

// PrivaBlock: put the visitor's own browser first (on Android only Firefox installs add-ons).
if (/firefox|fxios|android/i.test(navigator.userAgent)) {
  document.querySelectorAll("[data-browser]").forEach(box => {
    const ff = box.querySelector('[data-for="firefox"]'), cr = box.querySelector('[data-for="chrome"]');
    ff.classList.remove("btn--ghost"); cr.classList.add("btn--ghost"); box.insertBefore(ff, cr);
  });
}

// The nav turns solid once the hero has scrolled away.
const nav = document.querySelector(".nav"), hero = document.querySelector(".hero, .app--page");
new IntersectionObserver(([en]) => nav.classList.toggle("is-solid", !en.isIntersecting), { rootMargin: "-72px 0px 0px 0px" }).observe(hero);

// Before / after demos: wipe the "before" screen away, once by itself, then with their Before / After buttons.
document.querySelectorAll("[data-cleaner]").forEach(cleaner => {
  const toggles = cleaner.parentElement.querySelectorAll("[data-clean]");
  const setClean = on => {
    cleaner.classList.toggle("is-clean", on);
    toggles.forEach(b => b.setAttribute("aria-pressed", String(b.dataset.clean === String(on))));
  };
  let auto;
  const watch = new IntersectionObserver(([en]) => {
    clearTimeout(auto);
    if (en.isIntersecting) auto = setTimeout(() => { setClean(true); watch.disconnect(); }, 1600);
  }, { threshold: 0.6 });
  watch.observe(cleaner);
  toggles.forEach(b => b.addEventListener("click", () => { clearTimeout(auto); watch.disconnect(); setClean(b.dataset.clean === "true"); }));
});

// Phones: send the page's link to yourself (share sheet, else copy it).
document.querySelectorAll("[data-share]").forEach(b => b.addEventListener("click", async () => {
  const url = location.href.split("#")[0];
  try {
    if (navigator.share) return await navigator.share({ title: document.title, url });
    await navigator.clipboard.writeText(url);
    b.textContent = b.dataset.done;
    b.parentElement.querySelector("[data-share-status]").textContent = b.dataset.done; // read out by screen readers
  } catch (e) {}
}));


// The hedgehog turns a little toward the pointer.
const hog = document.querySelector(".hog");
if (hog && matchMedia("(pointer: fine) and (prefers-reduced-motion: no-preference)").matches) {
  let tx = 0, ty = 0, x = 0, y = 0, raf = 0;
  const step = () => {
    x += (tx - x) * 0.08; y += (ty - y) * 0.08;
    hog.style.rotate = (x * 7).toFixed(2) + "deg";
    hog.style.scale = (1 + y * 0.02).toFixed(3);
    raf = Math.abs(tx - x) + Math.abs(ty - y) > 0.002 ? requestAnimationFrame(step) : 0;
  };
  addEventListener("pointermove", e => {
    tx = e.clientX / innerWidth * 2 - 1; ty = e.clientY / innerHeight * 2 - 1;
    if (!raf) raf = requestAnimationFrame(step);
  }, { passive: true });
}

// Turkish pages: links show the language-free address (what gets copied or shared); a plain click still goes straight to the Turkish page.
if (document.documentElement.lang === "tr") document.querySelectorAll('a[href$="tr.html"], a[href*="tr.html#"]').forEach(a => {
  const real = a.getAttribute("href");
  a.setAttribute("href", real.replace(/tr\.html(?=#|$)/, "") || "./");
  a.addEventListener("click", ev => {
    if (ev.button || ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.altKey) return;
    ev.preventDefault(); location.href = real;
  });
});
