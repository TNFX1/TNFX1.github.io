// Remember a language picked by hand.
document.querySelectorAll("[data-set-lang]").forEach(a => a.addEventListener("click", () => {
  try { localStorage.setItem("lang", a.dataset.setLang); } catch (e) {}
}));

// PrivaBlock: put the visitor's own browser first.
if (/firefox|fxios/i.test(navigator.userAgent)) {
  document.querySelectorAll("[data-browser]").forEach(box => {
    const ff = box.querySelector('[data-for="firefox"]'), cr = box.querySelector('[data-for="chrome"]');
    ff.classList.remove("btn--ghost"); cr.classList.add("btn--ghost"); box.insertBefore(ff, cr);
  });
}

// The nav turns to paper once the hero has scrolled away.
const nav = document.querySelector(".nav"), hero = document.querySelector(".hero");
new IntersectionObserver(([en]) => nav.classList.toggle("is-solid", !en.isIntersecting), { rootMargin: "-72px 0px 0px 0px" }).observe(hero);

// Sheets unfold once as they arrive.
const folds = document.querySelectorAll(".app__art, .promise ul, .close .leaflet");
folds.forEach(el => el.setAttribute("data-fold", ""));
const io = new IntersectionObserver(es => es.forEach(en => {
  if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
}), { threshold: 0.15 });
folds.forEach(el => io.observe(el));

// PrivaClean demo: fold the "before" screen away, once by itself, then on the button.
const cleaner = document.querySelector("[data-cleaner]"), btn = document.querySelector(".cleaner__btn");
const setClean = on => {
  cleaner.classList.toggle("is-clean", on);
  btn.setAttribute("aria-pressed", on);
  btn.textContent = on ? btn.dataset.on : btn.dataset.off;
};
btn.addEventListener("click", () => setClean(!cleaner.classList.contains("is-clean")));
let auto;
const watch = new IntersectionObserver(([en]) => {
  clearTimeout(auto);
  if (en.isIntersecting) auto = setTimeout(() => { setClean(true); watch.disconnect(); }, 1600);
}, { threshold: 0.6 });
watch.observe(cleaner);
btn.addEventListener("click", () => { clearTimeout(auto); watch.disconnect(); }, { once: true });
