"""143-mavzu: 2-loyiha: Kanban doska.

STYLE = 2. Manbalar: O'z loyihamiz; MDN Pointer events. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 143,
    "group": "Loyihalar",
    "title": "2-loyiha: Kanban doska",
    "emoji": "📋",
    "description": "Pointer bilan sudrash, joyni aniqlash, bekor qilish, klaviatura bilan ko'chirish."
}

LESSONS = [
    {
        "id": "143.1",
        "title": 'Doska',
        "body": [
            ('p', 'Ustunlar ("Reja", "Jarayonda", "Tayyor") orasida kartalar sudraladi. Bu yerda 107 (ko\'tarilish), 108 (delegatsiya), 112 (pointer) va 105 (koordinata) **birga** ishlaydi.'),
            ('steps', ['`pointerdown`: kartani eslab qolish va **asl joyini** saqlash (bekor qilish uchun).', "`pointermove`: kursor ostidagi ustunni topish va qaysi karta **oldiga** qo'yishni hisoblash.", '`pointerup`: saqlash; `Escape`/`pointercancel`: asl joyiga qaytarish.']),
            ("code", {
                "files": {'doska.mjs': '''export function doska(ildiz, { saqla = () => {} } = {}) {
  let faol = null;

  const ustunlar = () => [...ildiz.querySelectorAll("[data-ustun]")];
  const holat = () => Object.fromEntries(ustunlar().map((u) => [u.dataset.ustun, [...u.querySelectorAll(".karta")].map((k) => k.dataset.id)]));

  function joy(ustun, y) {
    return [...ustun.querySelectorAll(".karta:not(.sudralyapti)")].find((k) => {
      const r = k.getBoundingClientRect();
      return y < r.top + r.height / 2;
    }) ?? null;
  }

  ildiz.addEventListener("pointerdown", (e) => {
    const karta = e.target.closest(".karta");
    if (!karta || e.button !== 0) return;
    e.preventDefault();
    faol = { karta, ota: karta.parentElement, keyingi: karta.nextElementSibling };
    karta.classList.add("sudralyapti");
    if (e.isTrusted) ildiz.setPointerCapture(e.pointerId);
  });

  ildiz.addEventListener("pointermove", (e) => {
    if (!faol) return;
    const ustun = document.elementFromPoint(e.clientX, e.clientY)?.closest("[data-ustun]");
    if (ustun) ustun.insertBefore(faol.karta, joy(ustun, e.clientY));
  });

  function tugat(bekor) {
    if (!faol) return;
    const { karta, ota, keyingi } = faol;
    faol = null;
    karta.classList.remove("sudralyapti");
    if (bekor) ota.insertBefore(karta, keyingi);
    else saqla(holat());
  }
  ildiz.addEventListener("pointerup", () => tugat(false));
  ildiz.addEventListener("pointercancel", () => tugat(true));
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") return tugat(true);
    const karta = e.target.closest?.(".karta");
    if (!karta || !e.altKey) return;
    const u = ustunlar();
    const yangi = u[u.indexOf(karta.closest("[data-ustun]")) + { ArrowLeft: -1, ArrowRight: 1 }[e.key]];
    if (!yangi) return;
    e.preventDefault();
    yangi.append(karta);
    karta.focus();
    saqla(holat());
  });

  return { holat };
}
''', 'index.html': '''<style>
  #doska { display: flex; gap: 10px; touch-action: none; user-select: none; }
  [data-ustun] { width: 150px; min-height: 200px; background: #eef; padding: 8px; }
  .karta { background: white; border: 1px solid #99a; padding: 10px; margin: 6px 0; cursor: grab; }
  .sudralyapti { opacity: 0.5; pointer-events: none; }
</style>
<div id="doska">
  <section data-ustun="reja"><div class="karta" tabindex="0" data-id="a">A</div><div class="karta" tabindex="0" data-id="b">B</div></section>
  <section data-ustun="jarayon"><div class="karta" tabindex="0" data-id="c">C</div></section>
  <section data-ustun="tayyor"></section>
</div>'''},
                "live": False,
                "code": '''import { doska } from "./doska.mjs";

const $ = (s) => document.querySelector(s);
const jurnal = [];
const d = doska($("#doska"), { saqla: (h) => jurnal.push(h) });

function pointer(el, tur, x, y) {
  el.dispatchEvent(new PointerEvent(tur, { bubbles: true, cancelable: true, clientX: x, clientY: y, button: 0 }));
}
const markaz = (el) => {
  const r = el.getBoundingClientRect();
  return [r.left + r.width / 2, r.top + r.height / 2];
};
const tugma = (el, key, alt) => el.dispatchEvent(new KeyboardEvent("keydown", { bubbles: true, cancelable: true, key, altKey: alt }));

const a = $('[data-id="a"]');
const c = $('[data-id="c"]');
pointer(a, "pointerdown", ...markaz(a));
const [x, y] = markaz(c);
pointer(a, "pointermove", x, y - 5);
pointer(a, "pointerup", x, y - 5);
console.log(d.holat());

pointer(a, "pointerdown", ...markaz(a));
pointer(a, "pointermove", ...markaz($('[data-ustun="tayyor"]')));
console.log("sudralyapti:", d.holat().tayyor);
tugma(document.body, "Escape");
console.log("bekor:", d.holat());

a.focus();
tugma(a, "ArrowRight", true);
tugma(a, "ArrowRight", true);
console.log("klaviatura:", d.holat(), document.activeElement === a);
console.log("saqlandi:", jurnal.length);''',
                "out": '''{reja: ["b"], jarayon: ["a", "c"], tayyor: []}
sudralyapti: ["a"]
bekor: {reja: ["b"], jarayon: ["a", "c"], tayyor: []}
klaviatura: {reja: ["b"], jarayon: ["c"], tayyor: ["a"]} true
saqlandi: 2''',
                "lines": [(5, 'Doska saqlash usulini bilmaydi — funksiya beriladi (localStorage yoki server).'), (20, '"c" kartasining **yuqori** yarmiga olib keldik: "a" uning oldiga tushishi kerak.'), (27, "Escape — hech narsa o'zgarmagandek, saqlash ham chaqirilmadi."), (31, "Alt + o'q: sichqonchasiz. Ikkinchi marta ustun tugadi — hech narsa bo'lmadi."), (34, "Faqat tugallangan ikki ko'chirish saqlandi.")],
            }),
            ('p', "Nozik joylar: sudralayotgan kartaga `pointer-events: none` — aks holda `elementFromPoint` doim uning o'zini topardi; `joy()` kartaning **o'rtasidan** yuqori-pastligiga qarab hal qiladi; `user-select: none` — matn belgilanib ketmaydi."),
            ('summary', ['Asl joyni saqlab, bekor qilish imkonini bering.', '`elementFromPoint` + `pointer-events: none`.', "Kartaning o'rtasi — oldiga yoki keyin.", 'Klaviatura muqobili shart; saqlash — tashqi funksiya.']),
        ],
        "exercises": [('Kursor ostidagi elementni topuvchi metod?', ['elementFromPoint', 'document.elementFromPoint']), ('Sudralayotgan kartaga beriladigan CSS: `pointer-events: ____`', ['none']), ('Bekor qilish tugmasi?', ['Escape', 'Esc'])],
        "quiz": [('Nega asl joy saqlanadi?', ['Bekor qilish uchun', 'Animatsiya', 'Tezlik', 'Testga'], 'Escape.'), ('`pointer-events: none` nega?', ['Ostidagi element topilsin', 'Rang', 'Bosilmasin', 'Xato'], 'elementFromPoint.'), ('Qayerga tushishini nima hal qiladi?', ["Karta o'rtasi", 'Chap chet', 'Tartib raqami', 'Tasodif'], 'Yarmi.'), ('Klaviatura nega shart?', ['Sichqonchasizlar uchun', 'Majburiy qonun', 'Tezlik', 'Test'], 'a11y.'), ('`saqla` nega parametr?', ['Doska saqlash usulini bilmasin', 'Qisqa', 'Tezroq', 'Xavfsiz'], 'Ajratish.')],
    },
]

HOMEWORK = ["1) Karta qo'shish/o'chirish, ustun nomini tahrirlash, localStorage.", "2) Ustunda eng ko'pi 3 karta (WIP chegarasi): oshsa, qaytarilsin va xabar chiqsin.", "3) FastAPI bilan birlashtiring: ko'chirish serverga yuborilsin, xato bo'lsa qaytsin (optimistik yangilash)."]

EXTRA = [('Sudrash boshlanishi?', ['pointerdown', 'dragstart shart', 'click', 'mousemove'], 'Pointer.'), ('Telefonda aylanib ketmasin?', ['touch-action: none', 'overflow', 'passive', 'z-index'], 'CSS.'), ('pointercancel?', ['Bekor qilish', 'Saqlash', "E'tiborsiz", 'reload'], 'Asl joy.'), ("Kartani ustunga qo'yish?", ['insertBefore', 'innerHTML', 'cloneNode', 'style.left'], 'DOM tartibi.'), ('Fokus nega qaytariladi?', ['Klaviaturada davom etish', 'Rang', 'Xato', 'Test'], "append fokusni yo'qotadi.")]
