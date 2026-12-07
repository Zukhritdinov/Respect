"""129-mavzu: requestAnimationFrame.

STYLE = 2. Manbalar: HTML Standard; MDN Canvas. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 129,
    "group": "Animatsiya",
    "title": "requestAnimationFrame",
    "emoji": "🏃",
    "description": "Kadrlar, vaqtga bog'liq harakat, yumshatish funksiyalari, animate yordamchisi, canvas."
}

LESSONS = [
    {
        "id": "129.1",
        "title": 'Kadrma-kadr',
        "body": [
            ('p', 'CSS yetmaydigan joyda (o\'yin, grafik, murakkab yo\'l) har kadrda o\'zimiz chizamiz. `requestAnimationFrame(f)` — "keyingi chizishdan **oldin** f ni chaqir". Odatda soniyasiga 60 marta.'),
            ('life', "Multfilm — ketma-ket rasmlar. Har rasm orasida qahramon **bir xil masofa** emas, **o'tgan vaqtga yarasha** siljishi kerak: aks holda tez kompyuterda multfilm tez aylanadi."),
            ("code", {
                "files": {'index.html': '''''', '__kutish': '''1500'''},
                "code": '''let kadr = 0;
let oldingi = performance.now();
let oraliqlar = [];

function har(vaqt) {
  kadr++;
  oraliqlar.push(vaqt - oldingi);
  oldingi = vaqt;
  if (kadr < 10) requestAnimationFrame(har);
  else console.log("kadr:", kadr, "| oraliq 1 soniyadan kammi:", oraliqlar.every((o) => o < 1000));
}
requestAnimationFrame(har);

const id = requestAnimationFrame(() => console.log("bu chiqmaydi"));
cancelAnimationFrame(id);''',
                "out": '''kadr: 10 | oraliq 1 soniyadan kammi: true''',
                "lines": [(5, "Parametr — kadr vaqti (ms). Ekran 120 Hz bo'lsa, oraliq ~8 ms, 60 Hz da ~16 ms."), (9, "Har safar keyingisini **qayta** so'raymiz. `setInterval` dan farqi: sahifa ko'rinmasa, to'xtaydi (batareya tejaladi)."), (15, "Bekor qilish — id bo'yicha.")],
            }),
            ('h', "Vaqtga bog'liq harakat"),
            ("code", {
                "code": '''function yurit(fps, tezlik, ms) {
  let kadrBoyicha = 0, vaqtBoyicha = 0;
  for (let kadr = 0; kadr < (fps * ms) / 1000; kadr++) {
    kadrBoyicha += 2;
    vaqtBoyicha += tezlik * (1 / fps);
  }
  return [kadrBoyicha, Math.round(vaqtBoyicha)];
}
console.log("60 fps:", yurit(60, 120, 1000));
console.log("144 fps:", yurit(144, 120, 1000));''',
                "out": '''60 fps: [ 120, 120 ]
144 fps: [ 288, 120 ]''',
                "lines": [(4, 'Xato usul: har kadrda 2 px. 144 Hz ekranda 2,4 baravar **tez** ketadi.'), (5, "To'g'ri: tezlik (px/s) × o'tgan vaqt (s)."), (10, "Vaqt bo'yicha natija bir xil: 120 px.")],
            }),
            ('h', 'Universal animate va yumshatish'),
            ("code", {
                "files": {'index.html': '''<div style="width:40px;height:40px;background:purple"></div>''', '__kutish': '''1200'''},
                "code": '''function jonlantir({ ms, chiz, egri = (t) => t }) {
  return new Promise((hal) => {
    const boshi = performance.now();
    requestAnimationFrame(function kadr(hozir) {
      const t = Math.min(Math.max((hozir - boshi) / ms, 0), 1);
      chiz(egri(t));
      if (t < 1) requestAnimationFrame(kadr);
      else hal();
    });
  });
}

const egrilar = {
  tekis: (t) => t,
  sekinToxtash: (t) => 1 - (1 - t) ** 3,
  ikkiTomon: (t) => (t < 0.5 ? 2 * t * t : 1 - (-2 * t + 2) ** 2 / 2),
};
for (const [nom, f] of Object.entries(egrilar)) console.log(nom, [0, 0.25, 0.5, 0.75, 1].map((t) => +f(t).toFixed(2)));

const quti = document.querySelector("div");
jonlantir({ ms: 200, egri: egrilar.sekinToxtash, chiz: (p) => (quti.style.transform = `translateX(${p * 100}px)`) })
  .then(() => console.log(quti.style.transform));''',
                "out": '''tekis [0, 0.25, 0.5, 0.75, 1]
sekinToxtash [0, 0.58, 0.88, 0.98, 1]
ikkiTomon [0, 0.13, 0.5, 0.88, 1]
translateX(100px)''',
                "lines": [(5, "`t` — 0 dan 1 gacha: qancha qismi o'tdi. Birinchi kadr vaqti `boshi` dan biroz oldin bo'lishi mumkin, shuning uchun pastdan ham chegaraladik."), (6, "`egri` vaqtni **harakatga** aylantiradi; `chiz` — natijani ko'rsatadi. Uchalasi bir-biridan mustaqil."), (15, "Yarim vaqtda yo'lning 88 foizi o'tilgan: tez boshlanib, sekin to'xtaydi."), (22, "Oxirgi qiymat aniq 100px — `t` roppa-rosa 1 bo'lganda chizildi.")],
            }),
            ('h', "Canvas: o'zimiz chizamiz"),
            ("code", {
                "files": {'index.html': '''<canvas width="200" height="60"></canvas>''', '__kutish': '''1200'''},
                "code": '''const c = document.querySelector("canvas");
const g = c.getContext("2d");
let x = 10, tezlik = 150, oldingi;

function kadr(vaqt) {
  const dt = Math.min((vaqt - (oldingi ?? vaqt)) / 1000, 0.1);
  oldingi = vaqt;
  x += tezlik * dt;
  if (x > c.width - 10 || x < 10) {
    tezlik = -tezlik;
    x = Math.max(10, Math.min(c.width - 10, x));
  }
  g.clearRect(0, 0, c.width, c.height);
  g.beginPath();
  g.arc(x, 30, 10, 0, Math.PI * 2);
  g.fillStyle = "crimson";
  g.fill();
  if (vaqt < 3000) requestAnimationFrame(kadr);
}
requestAnimationFrame(kadr);

setTimeout(() => {
  const [r, gg, b, a] = g.getImageData(Math.round(x), 30, 1, 1).data;
  console.log("shar markazi rangi:", r, gg, b, a, "| chegarada:", x >= 10 && x <= 190);
}, 500);''',
                "out": '''shar markazi rangi: 220 20 60 255 | chegarada: true''',
                "lines": [(6, "`dt` — o'tgan vaqt (soniya). Chegara 0,1 s: boshqa tabdan qaytganda shar devordan **o'tib ketmasin**."), (9, "Devorga tegdi — yo'nalish teskari, joyi chegara ichiga."), (13, 'Har kadrda tozalab, qaytadan chizamiz.'), (23, "Piksel rangini o'qidik: shar haqiqatan chizilgan.")],
            }),
            ('summary', ['`requestAnimationFrame(f)` — keyingi kadrdan oldin; `cancelAnimationFrame`.', "Harakat = tezlik × o'tgan vaqt (`dt`), kadr soniga emas.", '`t` (0–1) → egri → chizish.', 'Canvas: tozalash → chizish; `dt` ni cheklash.']),
        ],
        "exercises": [('Keyingi kadrda chaqirish funksiyasi?', ['requestAnimationFrame', 'requestAnimationFrame()']), ('Bekor qilish funksiyasi?', ['cancelAnimationFrame', 'cancelAnimationFrame()']), ("Canvas'ni tozalovchi metod?", ['clearRect', 'clearRect()'])],
        "quiz": [('Nega `setInterval` emas?', ["Kadrga mos, yashirin tabda to'xtaydi", 'Tezroq', 'Qisqa', 'Aniqroq sekund'], 'rAF.'), ('Kadr boshiga 2 px xatosi?', ["Ekran tezligiga bog'liq", 'Sekin', "Xato yo'q", 'Canvas kerak'], 'Hz.'), ('`dt` nega cheklanadi?', ['Tabdan qaytganda sakramasin', 'Tezlik', 'Xotira', 'Majburiy'], '0,1 s.'), ('Yumshatish funksiyasi nima qiladi?', ['0–1 vaqtni 0–1 harakatga', 'Rangni', 'Kadrni', "O'lchamni"], 'easing.'), ('`getContext("2d")`?', ['Chizish asbobi', 'Rasm', 'Oyna', 'Kadr'], 'Canvas.'), ('rAF parametri?', ['Vaqt (ms)', 'Kadr raqami', "Yo'q", 'fps'], 'Vaqt.')],
    },
]

HOMEWORK = ["1) Sonlarni sanab chiqish: 0 dan 12 500 gacha 1 soniyada, sekin to'xtab.", "2) Canvas'da 30 ta shar: devordan qaytsin, bosilganda yangi shar qo'shilsin.", '3) Vaqtga bog\'liq harakatli kichik "ushlab ol" o\'yini: klaviatura, hisob, pauza.']

EXTRA = [('rAF soniyasiga odatda?', ['60', '10', '1000', '1'], "Ekranga bog'liq."), ('Harakat formulasi?', ['tezlik × dt', 'kadr × 2', 't²', 'fps / 2'], 'Vaqt.'), ('`t = 1`?', ['Tugadi', 'Boshlandi', 'Yarmi', 'Xato'], "To'liq."), ("Canvas elementlari DOM'da?", ["Yo'q, faqat piksel", 'Bor', 'Faqat doira', 'SVG'], 'Rasm.'), ('Yashirin tabda rAF?', ["To'xtaydi", 'Tezlashadi', 'Ishlayveradi', 'Xato'], 'Tejash.')]
