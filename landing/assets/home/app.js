// Связь страницы и сцены: прокрутка задает день и время суток, подписи следят за 3D-объектами.
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const NB = "\u00a0", rub = (n) => Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, NB) + NB + "₽";
const lerp = (a, b, t) => a + (b - a) * t, clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
const narrow = () => innerWidth <= 760 || innerWidth / innerHeight <= 1;

/* day: какой отрезок дороги проходит глава; time: время суток; pose: какой Кубыш; wide и tall: кадр для компьютера и телефона */
const SHOTS = {
  start: { day: [0, 0], time: [0, 0.3], pose: "lean", wide: { frame: 5.6, h: 1.7, look: 0.95, yaw: -0.05, dx: 0.35, shiftX: 0.22, shiftY: 0.10, ride: 1, px: 0, py: 0 }, tall: { frame: 7.4, h: 2.1, look: 1.0, yaw: 0, dx: 0.1, shiftX: 0, shiftY: 0.245, ride: 1, px: 0, py: 0 } },
  split: { day: [1, 1], time: [0.5, 0.9], pose: "toss", split: true, wide: { frame: 7.6, h: 2.3, look: 0.95, yaw: 0, dx: 2.75, shiftX: 0.15, shiftY: 0.18, ride: 0.86, px: -0.35, py: 0 }, tall: { frame: 9.6, h: 2.6, look: 1.5, yaw: 0, dx: 0.1, shiftX: 0, shiftY: 0.21, ride: 0.92, px: 0, py: -0.3 } },
  day: { day: [3, 4], time: [1, 1.3], pose: "lean", phone: "home", wide: { frame: 6.4, h: 1.9, look: 1.35, yaw: 0.06, dx: 0.9, shiftX: 0.235, shiftY: 0.07, ride: 0.74, px: -0.55, py: -0.35 }, tall: { frame: 8.6, h: 2.0, look: 1.4, yaw: 0.05, dx: 0.35, shiftX: 0, shiftY: 0.19, ride: 0.72, px: -0.7, py: -0.4 } },
  pace: { day: [6, 6], time: [1.4, 1.6], pose: "lean", phone: "pace-fast", wide: { frame: 6.4, h: 1.9, look: 1.35, yaw: 0.06, dx: 0.9, shiftX: 0.235, shiftY: 0.07, ride: 0.74, px: -0.55, py: -0.35 }, tall: { frame: 8.6, h: 2.0, look: 1.4, yaw: 0.05, dx: 0.35, shiftX: 0, shiftY: 0.27, ride: 0.72, px: -0.7, py: -0.4 } },
  buy: { day: [7, 7], time: [1.7, 2], pose: "bite", phone: "afford", wide: { frame: 6.4, h: 1.9, look: 1.35, yaw: 0.06, dx: 0.9, shiftX: 0.235, shiftY: 0.07, ride: 0.74, px: -0.45, py: -0.35 }, tall: { frame: 8.6, h: 2.0, look: 1.4, yaw: 0.05, dx: 0.35, shiftX: 0, shiftY: 0.21, ride: 0.72, px: -0.55, py: -0.4 } },
  goals: { day: [8.2, 8.2], time: [2.5, 3], pose: "lean", goals: true, wide: { frame: 8.2, h: 2.5, look: 1.25, yaw: 0.1, dx: 2.9, shiftX: 0.14, shiftY: 0.17, ride: 0.8, px: -0.9, py: -0.2 }, tall: { frame: 10.2, h: 2.4, look: 2.2, yaw: 0, dx: 0.4, shiftX: 0, shiftY: 0.20, ride: 0.95, px: 0.2, py: -0.4 } },
  future: { day: [9, 9], time: [3.05, 3.2], pose: "toss", phone: "future", wide: { frame: 6.4, h: 1.9, look: 1.35, yaw: 0.06, dx: 0.9, shiftX: 0.235, shiftY: 0.07, ride: 0.74, px: -0.55, py: -0.35 }, tall: { frame: 8.6, h: 2.0, look: 1.4, yaw: 0.05, dx: 0.35, shiftX: 0, shiftY: 0.215, ride: 0.72, px: -0.7, py: -0.4 } },
  bank: { day: [9.6, 10.6], time: [3.3, 3.7], pose: "lean", phone: "bank", wide: { frame: 6.4, h: 1.9, look: 1.35, yaw: 0.06, dx: 0.9, shiftX: 0.235, shiftY: 0.07, ride: 0.74, px: -0.55, py: -0.35 }, tall: { frame: 8.6, h: 2.0, look: 1.4, yaw: 0.05, dx: 0.35, shiftX: 0, shiftY: 0.24, ride: 0.72, px: -0.7, py: -0.4 } },
  calc: { day: [11.2, 11.6], time: [4, 4.4], pose: "coins34", wide: { frame: 6.4, h: 2.0, look: 1.1, yaw: -0.12, dx: 0.5, shiftX: 0.22, shiftY: 0.10, ride: 0.9, px: -0.35, py: 0 }, tall: { frame: 8.6, h: 2.3, look: 1.1, yaw: 0, dx: 0.1, shiftX: 0, shiftY: 0.27, ride: 0.86, px: 0, py: 0 } },
  end: { day: [15, 15], time: [5, 5], pose: "medal", chest: true, wide: { frame: 6.6, h: 2.1, look: 1.15, yaw: 0.06, dx: 1.75, shiftX: 0.185, shiftY: 0.09, ride: 0.9, px: -0.15, py: 0 }, tall: { frame: 8.8, h: 2.2, look: 1.6, yaw: 0, dx: 0.1, shiftX: 0, shiftY: 0.19, ride: 0.95, px: -0.1, py: -0.3 } },
};
const chapters = $$("[data-ch]").map((el) => ({ el, id: el.dataset.ch, ...SHOTS[el.dataset.ch] }));
let sky = null, spans = [], bought = false, pace = "fast";

function measure() {
  const vh = innerHeight;
  spans = chapters.map((c) => { const y = c.el.getBoundingClientRect().top + scrollY; return { a: y, b: y + Math.max(0, c.el.offsetHeight - vh) }; });
}
let cur = "";
function onScroll() {
  const y = scrollY, k = spans.findIndex((s, i) => y <= s.b || i === spans.length - 1), s = spans[k], c = chapters[k], p = chapters[Math.max(0, k - 1)], cam = narrow() ? "tall" : "wide";
  let time, day, shot = c[cam], id = c.id;
  if (y >= s.a) { const t = clamp((y - s.a) / Math.max(1, s.b - s.a)); time = lerp(c.time[0], c.time[1], t); day = lerp(c.day[0], c.day[1], clamp(t * 1.5)); }
  else { const from = spans[k - 1]?.b ?? 0, t = clamp((y - from) / Math.max(1, s.a - from)); time = lerp(p.time[1], c.time[0], t); day = lerp(p.day[1], c.day[0], t); if (t < 0.45) { shot = p[cam]; id = p.id; } }
  const S = SHOTS[id];
  if (sky) { sky.set({ ...shot, time }); sky.goto(day); sky.state({ split: !!S.split, goals: !!S.goals, chest: !!S.chest, phone: id === "pace" ? "pace-" + pace : S.phone || "", pose: S.pose }); if (id !== "buy" && bought) buy(false); if (id === "pace") sky.daysFrom(13, pace === "fast" ? 0 : 1); else if (cur === "pace") sky.daysFrom(1, 1); }
  cur = id;
  const solid = $("[data-solid]").getBoundingClientRect(), foot = $("footer").getBoundingClientRect();
  $(".top").classList.toggle("hide", (solid.top < 60 && solid.bottom > 60) || foot.top < innerHeight - 40);
  daysNav.classList.toggle("hide", (solid.top < innerHeight - 30 && solid.bottom > innerHeight * 0.35) || foot.top < innerHeight - 10 || (narrow() && cur === "calc" && document.activeElement?.closest?.(".calc")));
  if (sky) (solid.top <= 0 && solid.bottom >= innerHeight) || document.hidden ? sky.pause() : still ? sky.snap() : sky.play();
  if (!$("#bubble").hidden) hush();
}

/* Дни до получки: и карта страницы, и навигация */
const daysNav = $("#days"), list = $("ol", daysNav), note = $("#daysNote");
for (let i = 1; i <= 15; i++) {
  const li = document.createElement("li"), b = document.createElement("button"); b.type = "button"; b.setAttribute("aria-label", i === 15 ? "День 15, следующая получка" : "День " + i);
  b.onclick = () => { let best = 0; chapters.forEach((c, k) => { if (c.day[0] <= i) best = k; }); const c = chapters[best], s = spans[best], t = c.day[1] > c.day[0] ? clamp((i - c.day[0]) / (c.day[1] - c.day[0])) / 1.5 + 0.12 : 0.4; scrollTo({ top: s.a + (s.b - s.a) * clamp(t), behavior: still ? "auto" : "smooth" }); };
  li.append(b); list.append(li);
}
const plural = (n) => (n % 10 === 1 && n % 100 !== 11 ? "день" : n % 10 > 1 && n % 10 < 5 && (n % 100 < 10 || n % 100 > 20) ? "дня" : "дней");
function showDay(i) {
  [...list.children].forEach((li, k) => { li.className = k + 1 < i ? "past" : k + 1 === i ? "here" : ""; });
  note.textContent = i === 0 ? "Получка сегодня" : i === 15 ? "Снова получка" : `До${NB}получки ${15 - i}${NB}${plural(15 - i)}`;
}
showDay(0);

/* Темп: 7-й день из 15, на жизнь было 27 000 ₽. Прогноз как в приложении: остаток минус средняя трата в день на оставшиеся дни.
   Осталось 13 000 на 9 дней при 2 000 в день или 16 500 при 1 500 */
const PACE = {
  fast: { fact: 2000, opt: 1444, sum: 5000, cap: `До${NB}получки не${NB}хватит`, ask: `А${NB}если спокойнее?` },
  calm: { fact: 1500, opt: 1833, sum: 3000, cap: `К${NB}получке останется`, ask: `А${NB}если быстрее?` },
};
$("#paceBtn").onclick = () => {
  pace = pace === "fast" ? "calm" : "fast"; const P = PACE[pace], w = (v) => v / 20 + "%";
  for (const [id, v] of [["#barFact", P.fact], ["#barOpt", P.opt]]) { $(id).style.setProperty("--w", w(v)); count($(id + "Sum"), v, (n) => `${rub(n)} в${NB}день`); }
  $("#barFact").style.setProperty("--opt", clamp(P.opt / P.fact) * 100 + "%");
  $("#paceCap").textContent = P.cap; $("#paceBtn").textContent = P.ask; count($("#paceSum"), P.sum); onScroll(); if (still) sky?.snap();
};

/* Покупка: ответ самого приложения на этот же пример, 1 800 -> 1 425 ₽ в день, 1 800 из бюджета на сегодня, 2 100 из кафе, 900 из транспорта */
const bBuy = $("#buy");
function count(el, to, fmt = rub) {
  const from = el._v ?? to, t0 = performance.now(); el._v = to; cancelAnimationFrame(el._r);
  if (still || from === to) { el.textContent = fmt(to); return; }
  const f = (t) => { const k = clamp((t - t0) / 520), e = 1 - (1 - k) ** 3; el.textContent = fmt(lerp(from, to, e)); if (k < 1) el._r = requestAnimationFrame(f); }; el._r = requestAnimationFrame(f);
}
$("#perDay")._v = 1800; $("#mine")._v = 1800; $("#paceSum")._v = 5000; $("#barFactSum")._v = 2000; $("#barOptSum")._v = 1444;
function buy(on) {
  bought = on; bBuy.setAttribute("aria-pressed", on); bBuy.textContent = on ? "Передумать" : "Купить кроссовки";
  count($("#perDay"), on ? 1425 : 1800); $("#perDayCap").textContent = on ? `После покупки в${NB}день` : `Сейчас в${NB}день`; $("#perDayNote").textContent = on ? `Хватит, если взять 3${NB}000${NB}₽ из${NB}кафе и${NB}транспорта` : `14${NB}400${NB}₽ разделили на${NB}8${NB}дней`;
  sky?.buy(on); sky?.daysFrom(8, on ? 0.79 : 1); if (still) sky?.snap();
}
bBuy.onclick = () => buy(!bought);

/* Калькулятор */
$$("#calc input").forEach((i) => i.addEventListener("focus", () => setTimeout(() => i.select(), 0)));
const calc = $("#calc"), num = (n) => +calc.elements[n].value.replace(/\D/g, "") || 0; let cheerT = 0;
calc.addEventListener("submit", (e) => e.preventDefault());
calc.addEventListener("input", (e) => {
  const i = e.target, d = i.value.replace(/\D/g, "").slice(0, i.name === "days" ? 2 : 8), v = d && i.name !== "days" ? (+d).toString().replace(/\B(?=(\d{3})+(?!\d))/g, " ") : d; if (i.value !== v) i.value = v;
  const days = clamp(num("days") || 15, 1, 60), left = num("pay") - num("must") - num("goal"), out = $("#mineNote"); $("#mineCap").textContent = left > 0 ? `Оптимально в${NB}день` : left < 0 ? "Не хватает" : "Осталось";
  if (left > 0) { count($("#mine"), Math.floor(left / days)); out.textContent = `чтобы хватило до${NB}получки`; sky?.daysFrom(12, clamp(0.55 + left / days / 4000, 0.6, 1.3)); clearTimeout(cheerT); cheerT = setTimeout(() => sky?.cheer(), 350); }
  else { count($("#mine"), Math.abs(left)); const room = Math.max(0, num("pay") - num("must")); out.textContent = room ? `На${NB}жизнь ничего не${NB}остается. Лучше всего отложить меньше ${rub(room)}` : `Обязательные платежи больше получки. Начать лучше с${NB}них`; sky?.daysFrom(12, 0.5); }
});

/* Кубыш отвечает на нажатие */
const bubble = $("#bubble"), LINES = {
  start: "Листайте, доедем до получки вместе", split: "Сначала обязательное. Потом живем", day: "Сегодня оптимально 1 800 ₽", pace: "Говорю заранее, чтобы без сюрпризов", buy: "Хватит. Решать вам",
  goals: "Япония ближе, чем кажется", future: "Уже вижу вас в Японии", bank: "Лежу. Траты сами летят", calc: "Впишите свои числа, я подожду", end: "Доехали. И деньги остались",
};
let hushT = 0; const hush = () => { bubble.hidden = true; clearTimeout(hushT); };
function talk() { sky.cheer(); bubble.textContent = LINES[cur]; bubble.hidden = false; placeBubble(); clearTimeout(hushT); hushT = setTimeout(hush, 2600); }
function placeBubble() { const p = sky.mascotTop(), w = bubble.offsetWidth; bubble.style.transform = `translate(${clamp(p.x + 26, 12, innerWidth - w - 12)}px,${Math.max(70, p.y - bubble.offsetHeight - 6)}px)`; }
bubble.onclick = hush;
document.addEventListener("click", (e) => { if (sky && !e.target.closest("a,button,input,label,summary,.solid,footer,.cookie") && sky.hit(e.clientX, e.clientY)) talk(); });
addEventListener("pointermove", (e) => { if (!sky || e.pointerType === "touch") return; sky.pointer.x = (e.clientX / innerWidth) * 2 - 1; sky.pointer.y = (e.clientY / innerHeight) * 2 - 1; document.body.style.cursor = sky.hit(e.clientX, e.clientY) && !e.target.closest(".solid,footer") ? "pointer" : ""; }, { passive: true });

/* Подписи у стопок монет и целей */
const tags = $$("[data-tag]").map((el) => ({ el, kind: el.dataset.tag[0], i: +el.dataset.tag[1] }));
function frame(api) {
  for (const t of tags) {
    const on = t.kind === "s" ? cur === "split" : cur === "goals"; if (!on) { t.el.classList.remove("on"); continue; }
    const p = t.kind === "s" ? api.splitTop(t.i) : api.goalTop(t.i), pin = t.el.closest(".pin").getBoundingClientRect();
    const w = t.el.offsetWidth, x = clamp(p.x, w / 2 + 8, innerWidth - w / 2 - 8);
    t.el.style.transform = `translate(${(x - w / 2).toFixed(1)}px,${(p.y - pin.top - t.el.offsetHeight).toFixed(1)}px)`; t.el.classList.add("on");
  }
  if (!bubble.hidden) placeBubble();
}

/* Согласие на cookie и Метрика: те же правила, что на страницах материалов */
const KEY = "kubysh_cookie_consent_v2", METRIKA = 112705935, box = $("#cookie");
const get = () => { try { return localStorage.getItem(KEY); } catch { return "no"; } };
function metrika() { window.ym = window.ym || function () { (ym.a = ym.a || []).push(arguments); }; ym.l = +new Date(); const s = document.createElement("script"); s.async = true; s.src = "https://mc.yandex.ru/metrika/tag.js"; document.head.append(s); ym(METRIKA, "init", { clickmap: true, trackLinks: true, accurateTrackBounce: true, webvisor: true }); }
if (/(^|\.)kubysh\.com$/.test(location.hostname)) {
  if (get() === "yes") metrika(); else if (!get()) box.hidden = false;
  box.onclick = (e) => { const v = e.target.dataset?.consent; if (!v) return; try { localStorage.setItem(KEY, v); } catch {} if (v === "yes") metrika(); box.hidden = true; };
  document.addEventListener("click", (e) => { const a = e.target.closest?.("a[data-pos]"); if (!a || !window.ym) return; const g = a.href.includes("t.me/") ? "tg_click" : a.href.includes("instagram.com") ? "instagram_click" : "appstore_click"; ym(METRIKA, "reachGoal", g); ym(METRIKA, "reachGoal", g + "_" + a.dataset.pos); }, true);
}

/* Круг из 15 дней: монеты бегут, только пока круг на экране */
if (!still) new IntersectionObserver(([e]) => e.target.classList.toggle("run", e.isIntersecting)).observe($(".lap"));

/* Запуск: сначала текст, потом сцена */
measure(); onScroll();
addEventListener("scroll", onScroll, { passive: true });
let rw = innerWidth; addEventListener("resize", () => { if (sky && innerWidth !== rw && narrow() !== sky.small) return location.reload(); measure(); if (sky && (innerWidth !== rw || !sky.small)) sky.resize(); rw = innerWidth; onScroll(); });
document.addEventListener("visibilitychange", onScroll);
new ResizeObserver(() => { measure(); onScroll(); }).observe($("main"));
async function wake() {
  try {
    await Promise.all([document.fonts.load("600 74px Unbounded", "1Кофе ₽"), document.fonts.load("500 38px Onest", "Кофе")]);
    const { start } = await import("./scene.js?v=20261229b");
    sky = await start($("#sky"), { still, small: narrow(), onFrame: frame, onDay: showDay });
    onScroll(); sky.snap(); $(".stage").classList.add("on"); await sky.rest; onScroll(); document.documentElement.dataset.ready = "1";
  } catch (e) { console.warn("3D недоступен, остается картинка", e); document.documentElement.dataset.ready = "0"; }
}
if (document.readyState === "complete") wake(); else addEventListener("load", wake, { once: true });
