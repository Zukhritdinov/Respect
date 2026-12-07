"""128-mavzu: CSS animatsiyalari va JavaScript.

STYLE = 2. Manbalar: CSS Transitions; Web Animations; MDN. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 128,
    "group": "Animatsiya",
    "title": "CSS animatsiyalari va JavaScript",
    "emoji": "🎞️",
    "description": "transition va transform, transitionend, keyframes, Web Animations API, prefers-reduced-motion."
}

LESSONS = [
    {
        "id": "128.1",
        "title": 'CSS bilan jonlantirish',
        "body": [
            ('p', 'Oddiy harakat uchun JavaScript kerak emas: CSS\'ga "o\'zgarsang, **silliq** o\'zgar" deymiz, JavaScript esa faqat klassni almashtiradi. Brauzer buni alohida oqimda, qotmasdan bajaradi.'),
            ('life', "Chiroq kaliti: siz faqat bosasiz. Chiroq sekin yonishini lampaning o'zi biladi."),
            ("code", {
                "files": {'index.html': '''<style>
  #quti { width: 80px; height: 80px; background: teal; transition: opacity 0.2s, transform 0.3s ease-out; }
  #quti.yashirin { opacity: 0; transform: translateX(100px); }
</style>
<div id="quti"></div>''', '__kutish': '''1200'''},
                "code": '''const quti = document.querySelector("#quti");

quti.addEventListener("transitionend", (e) => {
  console.log("tugadi:", e.propertyName, e.elapsedTime, "s");
});

console.log(getComputedStyle(quti).opacity);
quti.classList.add("yashirin");
console.log("klass qo'shildi, hozircha:", getComputedStyle(quti).opacity);''',
                "out": '''1
klass qo'shildi, hozircha: 1
tugadi: opacity 0.2 s
tugadi: transform 0.3 s''',
                "lines": [(3, 'Har xossa tugaganda bittadan hodisa: shaffoflik va siljish — ikkita.'), (8, "JavaScript faqat **holatni** almashtiradi, qanday o'zgarishini CSS biladi."), (9, "Klass qo'shilgan zahoti qiymat hali eski: o'zgarish endi boshlanyapti.")],
            }),
            ('warn', "`left`, `top`, `width`, `height` o'zgarsa, brauzer sahifani **qayta hisoblaydi** — qotadi. `transform` va `opacity` esa videokartada bajariladi. Iloji boricha faqat shu ikkitasini jonlantiring."),
            ('h', "Nega klass birdan qo'shilsa, animatsiya bo'lmaydi?"),
            ("code", {
                "files": {'index.html': '''<style>
  .xabar { opacity: 0; transition: opacity 0.2s; }
  .xabar.korin { opacity: 1; }
</style>'''},
                "code": '''function qosh(majburla) {
  const d = document.createElement("div");
  d.className = "xabar";
  document.body.append(d);
  if (majburla) void d.offsetWidth;
  d.classList.add("korin");
  return d.getAnimations().length;
}
console.log("to'g'ridan:", qosh(false));
console.log("majburlab:", qosh(true));''',
                "out": '''to'g'ridan: 0
majburlab: 1''',
                "lines": [(5, "Element endigina qo'shildi. Brauzer boshlang'ich holatini hisoblamagan bo'lsa, **nimadan** o'tishni bilmaydi. `offsetWidth` ni o'qish hisoblashga majbur qiladi."), (7, "Nechta animatsiya ketyapti: birinchisida yo'q, ikkinchisida bor.")],
            }),
            ('tip', "Zamonaviy CSS'da buning uchun `@starting-style` bor; element qo'shilganda boshlang'ich holatni CSS'ning o'zida yozasiz."),
            ('h', 'Web Animations API'),
            ("code", {
                "files": {'index.html': '''<div style="width:50px;height:50px;background:orange"></div>''', '__kutish': '''1000'''},
                "code": '''const el = document.querySelector("div");

const anim = el.animate(
  [{ transform: "scale(1)" }, { transform: "scale(1.5)" }, { transform: "scale(1)" }],
  { duration: 200, iterations: 2, easing: "ease-in-out" },
);
console.log(anim.playState, el.getAnimations().length);

anim.finished.then(() => console.log("tugadi:", anim.playState));''',
                "out": '''running 1
tugadi: finished''',
                "lines": [(3, "CSS'siz, koddan: kadrlar va sozlamalar."), (7, '`anim.pause()`, `play()`, `reverse()`, `cancel()` — boshqarish mumkin.'), (9, '`finished` — promis: `await` bilan ketma-ket animatsiya qilish oson.')],
            }),
            ('h', "Harakatdan bezovta bo'ladiganlar"),
            ("code", {
                "files": {'index.html': ''''''},
                "code": '''const kam = matchMedia("(prefers-reduced-motion: reduce)");
console.log("harakatni kamaytirish so'ralganmi:", kam.matches);

function davomiylik(ms) {
  return kam.matches ? 0 : ms;
}
console.log(davomiylik(300));''',
                "out": '''harakatni kamaytirish so'ralganmi: false
300''',
                "lines": [(1, "Ba'zi odamlarning katta harakatdan boshi aylanadi va tizim sozlamasida buni belgilaydi. Hurmat qiling."), (5, "Bunday foydalanuvchiga natijani darrov ko'rsatamiz. CSS'da ham xuddi shu `@media` bor.")],
            }),
            ('summary', ["Holatni JS (klass), ko'rinishni CSS (`transition`) boshqaradi.", '`transform` va `opacity` — eng tez.', 'Yangi element: avval hisoblatish (`offsetWidth`) yoki `@starting-style`.', '`el.animate()` + `finished`; `prefers-reduced-motion`.']),
        ],
        "exercises": [("O'tish tugaganda chiqadigan hodisa?", ['transitionend']), ('Koddan animatsiya qiluvchi metod?', ['animate', 'el.animate', 'animate()']), ('Eng tez jonlanadigan ikki xossa: opacity va ____', ['transform'])],
        "quiz": [('Nega `transform`, `left` emas?', ["Qayta hisoblash yo'q", 'Chiroyli', 'Qisqa', 'left ishlamaydi'], 'Videokarta.'), ('`transitionend` necha marta?', ['Har xossaga', 'Bir marta', 'Ikki marta doim', 'Hech qachon'], 'Xossa boshiga.'), ('`anim.finished`?', ['Promis', 'Funksiya', 'true/false', 'Hodisa'], 'await.'), ("Yangi elementda o'tish bo'lmasligi sababi?", ["Boshlang'ich holat hisoblanmagan", 'Xato CSS', 'Kesh', 'Sekin internet'], 'offsetWidth.'), ('`prefers-reduced-motion`?', ['Harakatni kamaytirish istagi', 'Sekin kompyuter', 'Batareya', 'Til'], 'Hurmat.'), ('Oddiy harakatga nima kerak?', ['CSS transition', 'setInterval', 'Canvas', 'Worker'], 'Yetadi.')],
    },
]

HOMEWORK = ["1) Xabarnoma (toast): sirg'alib chiqsin, 3 soniyadan keyin so'nib, **tugagach** DOM'dan o'chsin.", '2) Akkordeon: silliq ochilish (`grid-template-rows: 0fr → 1fr` usuli).', '3) Savatga qo\'shganda rasm savatga "uchib" borsin (`animate` + koordinatalar).']

EXTRA = [("Silliq o'zgarish xossasi?", ['transition', 'animate', 'smooth', 'move'], 'CSS.'), ('JS vazifasi?', ['Klassni almashtirish', 'Har pikselni hisoblash', 'Rang tanlash', "Yo'q"], 'Holat.'), ("Animatsiyani to'xtatib turish?", ['pause()', 'stop()', 'wait()', 'break'], 'WAAPI.'), ('`iterations: Infinity`?', ['Cheksiz', 'Xato', 'Bir marta', '0'], 'Takror.'), ("Element o'chirishdan oldin?", ['transitionend/finished kutish', 'setTimeout 0', 'reload', 'Shart emas'], 'Tugashi.')]
