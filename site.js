// Show the visitor's own OS downloads first.
document.documentElement.classList.add(/Linux|X11/.test(navigator.userAgent) && !/Android/.test(navigator.userAgent) ? "os-linux" : "os-win");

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

// The nav turns solid once the hero has scrolled away.
const nav = document.querySelector(".nav"), hero = document.querySelector(".hero");
new IntersectionObserver(([en]) => nav.classList.toggle("is-solid", !en.isIntersecting), { rootMargin: "-72px 0px 0px 0px" }).observe(hero);

// PrivaClean demo: wipe the "before" screen away, once by itself, then on the button.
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

// Sections play their entrance once as they arrive (CSS holds the motion; without JS everything just shows).
const io = new IntersectionObserver(es => es.forEach(en => {
  if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
}), { threshold: 0.2 });
document.querySelectorAll(".app, .promise, .close").forEach(el => io.observe(el));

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
