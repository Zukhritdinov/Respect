"""111-mavzu: Sichqoncha hodisalari.

STYLE = 2. Manbalar: MDN Web Docs; HTML Living Standard. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 111,
    "group": "Hodisalar",
    "title": "Sichqoncha hodisalari",
    "emoji": "🐭",
    "description": "Bosish turlari, koordinatalar, o'zgartiruvchi tugmalar, mouseover va mouseenter farqi."
}

LESSONS = [
    {
        "id": "111.1",
        "title": 'Bosish va harakat',
        "body": [
            ('p', "Bitta bosish ortida **uchta** hodisa bor: `mousedown` (tugma bosildi), `mouseup` (qo'yib yuborildi), `click` (ikkalasi bir elementda)."),
            ("code", {
                "files": {'index.html': '''<button>Bos</button>'''},
                "code": '''const t = document.querySelector("button");
for (const tur of ["mousedown", "mouseup", "click", "dblclick", "contextmenu"]) {
  t.addEventListener(tur, (e) => console.log(e.type, "tugma:", e.button, e.ctrlKey ? "ctrl" : "", e.shiftKey ? "shift" : ""));
}

function bos(sozlama = {}) {
  for (const tur of ["mousedown", "mouseup", "click"]) {
    t.dispatchEvent(new MouseEvent(tur, { bubbles: true, ...sozlama }));
  }
}
bos();
bos({ ctrlKey: true, shiftKey: true });
t.dispatchEvent(new MouseEvent("contextmenu", { button: 2, bubbles: true }));''',
                "out": '''mousedown tugma: 0  
mouseup tugma: 0  
click tugma: 0  
mousedown tugma: 0 ctrl shift
mouseup tugma: 0 ctrl shift
click tugma: 0 ctrl shift
contextmenu tugma: 2  ''',
                "lines": [(3, "`button`: 0 — chap, 1 — o'rta, 2 — o'ng. `ctrlKey`, `shiftKey`, `altKey`, `metaKey` (Mac'da Cmd) — bosib turilganmi."), (12, 'Ctrl+bosish odatda "ko\'plarini tanlash". Mac uchun: `e.ctrlKey || e.metaKey`.'), (13, "O'ng tugma `click` **bermaydi** — `contextmenu` beradi.")],
            }),
            ('h', 'Koordinatalar'),
            ("code", {
                "files": {'index.html': '''<div id="quti" style="width:200px;height:100px;background:#def"></div>'''},
                "code": '''const quti = document.querySelector("#quti");
quti.addEventListener("mousemove", (e) => {
  const r = quti.getBoundingClientRect();
  const x = Math.round(e.clientX - r.left);
  const y = Math.round(e.clientY - r.top);
  console.log("qutida:", x, y, "foiz:", Math.round((x / r.width) * 100) + "%");
});

const r = quti.getBoundingClientRect();
quti.dispatchEvent(new MouseEvent("mousemove", { clientX: r.left + 50, clientY: r.top + 10 }));''',
                "out": '''qutida: 50 10 foiz: 25%''',
                "lines": [(3, 'Elementning oynadagi joyi (105-mavzu).'), (4, "`clientX/Y` — **oynaga** nisbatan. Elementga nisbatan o'rni uchun ayiramiz."), (6, 'Foiz — slayder va rang tanlagich shunday ishlaydi.')],
            }),
            ('h', 'mouseover va mouseenter'),
            ('p', "`mouseover` bola elementlarga o'tganda **ham** chiqadi (ko'tariladi). `mouseenter` esa faqat elementning **o'ziga** kirganda va ko'tarilmaydi."),
            ("code", {
                "files": {'index.html': '''<div id="ota">ota <span id="bola">bola</span></div>'''},
                "code": '''const ota = document.querySelector("#ota");
const bola = document.querySelector("#bola");
const soni = { over: 0, enter: 0 };
ota.addEventListener("mouseover", () => soni.over++);
ota.addEventListener("mouseenter", () => soni.enter++);

function kir(el, qayerdan) {
  el.dispatchEvent(new MouseEvent("mouseover", { bubbles: true, relatedTarget: qayerdan }));
}
ota.dispatchEvent(new MouseEvent("mouseenter"));
kir(ota, document.body);
kir(bola, ota);
kir(ota, bola);
console.log(soni);

ota.addEventListener("mouseover", (e) => {
  if (!ota.contains(e.relatedTarget)) console.log("haqiqatan tashqaridan kirdi");
});
kir(bola, ota);
kir(ota, document.body);''',
                "out": '''{over: 3, enter: 1}
haqiqatan tashqaridan kirdi''',
                "lines": [(8, '`relatedTarget` — sichqoncha **qayerdan** keldi.'), (14, 'Ichkarida yurganda `mouseover` 3 marta, `mouseenter` 1 marta.'), (17, "Delegatsiyada `mouseenter` ishlamaydi (ko'tarilmaydi) — `mouseover` + `relatedTarget` tekshiruvi ishlatiladi.")],
            }),
            ('tip', "Ko'p holatda ustiga kelganda ko'rinish o'zgarishi uchun JS kerak emas — CSS `:hover` yetadi. Sensorli ekranda esa `hover` yo'q: muhim narsa faqat ustiga kelganda ko'rinmasin."),
            ('summary', ['`mousedown` → `mouseup` → `click`; `button`, `ctrlKey`/`metaKey`.', '`clientX/Y` oynaga nisbatan; elementga nisbatan — ayirish.', "`mouseover` ko'tariladi, `mouseenter` yo'q.", "Ko'rinish uchun `:hover` yetadi."]),
        ],
        "exercises": [('Chap tugma uchun `event.button` qiymati?', ['0']), ('Sichqoncha qayerdan kelganini beruvchi xossa?', ['relatedTarget']), ('Oynaga nisbatan gorizontal koordinata xossasi?', ['clientX', 'e.clientX'])],
        "quiz": [("O'ng tugma qaysi hodisa?", ['contextmenu', 'click', 'dblclick', 'rightclick'], 'Menyu.'), ('Bosish ketma-ketligi?', ['mousedown, mouseup, click', 'click, mousedown, mouseup', 'mouseup, mousedown', 'Faqat click'], 'Uchta.'), ("`mouseenter` ko'tariladimi?", ["Yo'q", 'Ha', "Ba'zan", 'Faqat div'], 'Delegatsiyaga yaramaydi.'), ("Mac'da Ctrl o'rniga?", ['metaKey (Cmd)', 'altKey', 'shiftKey', 'capsKey'], 'Ikkalasini tekshiring.'), ('Elementga nisbatan x?', ['clientX − rect.left', 'clientX', 'pageX', 'screenX'], 'Ayirish.'), ('Sensorli ekranda hover?', ["Yo'q", 'Bor', 'Ikki marta bosish', 'Uzun bosish shart'], 'Muhimini yashirmang.')],
    },
]

HOMEWORK = ["1) Ctrl/Cmd bilan ko'plarini tanlaydigan ro'yxat (oddiy bosish — bittasini).", '2) Rasm ustida sichqoncha yurganda kattalashtirgich oynasi.', "3) Yulduzcha baho (1–5): ustiga kelganda oldindan ko'rsatish, bosganda saqlash; klaviaturadan ham ishlasin."]

EXTRA = [('`dblclick` nima?', ['Ikki marta bosish', "O'ng tugma", 'Uzun bosish', 'Sudrash'], 'Ketma-ket.'), ('`e.shiftKey`?', ['Shift bosilganmi', 'Katta harf', 'Tugma kodi', 'Son'], 'true/false.'), ('`screenX` nimaga nisbatan?', ['Ekranga', 'Oynaga', 'Elementga', 'Hujjatga'], 'Kam kerak.'), ("`mousemove` ko'p chiqadimi?", ["Ha, og'ir ish qilmang", 'Bir marta', 'Faqat bosganda', "Yo'q"], 'Cheklash kerak.'), ("Bolaga o'tganda chiqadigani?", ['mouseover', 'mouseenter', 'click', 'focus'], "Ko'tariladi.")]
