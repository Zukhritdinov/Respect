"""98-mavzu: Qidiruv: getElement*, querySelector* (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 98,
    "group": "Brauzer",
    "title": "Qidiruv: getElement*, querySelector*",
    "emoji": "🔎",
    "description": "Ixtiyoriy elementni topish uchun qidiruv metodlari: getElementById, querySelectorAll, querySelector, matches, closest, getElementsBy*, jonli va statik kolleksiyalar, contains.",
}

_BOX = {"index.html": '<div id="box"></div>'}

LESSONS = [
    {
        "id": "98.1",
        "title": "Qidiruv: getElement*, querySelector*",
        "body": [
            ('h', 'document.getElementById'),
            ('p', "Elementda **`id`** atributı bo'lsa, uni qayerda bo'lishıdan qat'i nazar **`document.getElementById(id)`** bilan olιsh mumkın. `id` hujjatda **noyob** bo'lιshi kerak. **Faqat `document`** uchun chaqiladi (`elem.getElementById` yo'q)."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div id="elem">Element</div>';

let elem = document.getElementById("elem");
console.log(elem.id);            // elem
console.log(elem.textContent);   // Element''',
                "out": '''elem
Element''',
                "files": dict(_BOX),
            }),
            ('warn', "`id` nomlı **global o'zgaruvchı** ham avtomatik yaratiladi (`window[id]`), lekin bu **eski qoldıq** — ishlatmang. Xuddı shu nomlı o'zgaruvchı bo'lsa, **o'zgaruvchı ustun** keladı. Doim `document.getElementById` ishlating."),

            ('h', 'querySelectorAll'),
            ('p', "**`elem.querySelectorAll(css)`** — `elem` ichidagı CSS-selektorga mos **barcha** elementlarnı qaytaradı (statik kolleksiya). Istalgan CSS-selektor (psevdoklasslar ham) ishlaydı."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = "<ul><li>Bu</li><li>test</li></ul>" +
                "<ul><li>toliq</li><li>otdi</li></ul>";

let els = box.querySelectorAll("ul > li:last-child");
for (let e of els) console.log(e.innerHTML);   // test, otdi''',
                "out": '''test
otdi''',
                "files": dict(_BOX),
            }),

            ('h', 'querySelector'),
            ('p', "**`elem.querySelector(css)`** — mos keladıgan **birinchı** element (yoki `null`). `querySelectorAll(css)[0]` bilan bir xil, lekin **tezroq** va qisqaroq."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<ul><li>Birinchi</li><li class="active">Ikkinchi</li>' +
                '<li class="active">Uchinchi</li></ul>';

let first = box.querySelector("li.active");
console.log(first.textContent);                                 // Ikkinchi
console.log(first === box.querySelectorAll("li.active")[0]);    // true
console.log(box.querySelector(".yoq"));                         // null''',
                "out": '''Ikkinchi
true
null''',
                "files": dict(_BOX),
            }),

            ('h', 'matches'),
            ('p', "**`elem.matches(css)`** hech narsa qidirmaydi — `elem` selektorga mos kelishinı **`true`/`false`** bilan tekshiradı. Kolleksiyanı aylanıb, keraklilarnı tanlash uchun qulay."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<a href="http://example.com/file.zip">zip</a>' +
                '<a href="http://ya.ru">ya</a>';

for (let el of box.children) {
  if (el.matches('a[href$="zip"]')) {
    console.log("Arxiv: " + el.getAttribute("href"));
  }
}''',
                "out": "Arxiv: http://example.com/file.zip",
                "files": dict(_BOX),
            }),

            ('h', 'closest'),
            ('p', "**`elem.closest(css)`** — selektorga mos **eng yaqın ajdod**nı qidiradı (elementning **o'zı** ham kiradı), zanjir bo'ylab yuqorıga chiqıb. Topilmasa — `null`."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div class="contents"><ul class="book">' +
                '<li class="chapter">1-bob</li></ul></div>';

let chapter = box.querySelector(".chapter");
console.log(chapter.closest(".book").tagName);      // UL
console.log(chapter.closest(".contents").tagName);  // DIV
console.log(chapter.closest("h1"));                  // null — ajdod emas''',
                "out": '''UL
DIV
null''',
                "files": dict(_BOX),
            }),

            ('h', 'getElementsBy* (tarixiy)'),
            ('p', "Eski metodlar: **`getElementsByTagName(tag)`**, **`getElementsByClassName(cls)`**, **`document.getElementsByName(name)`**. Ular **kolleksiya** qaytaradı. Hozir `querySelector*` samaraliroq."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<input value="1"><input value="2">';

// DIQQAT: kolleksiyaga qiymat berib bo'lmaydi:
box.getElementsByTagName("input").value = 5;              // ishlamaydi
console.log(box.getElementsByTagName("input")[0].value);  // 1 (o'zgarmadi)

box.getElementsByTagName("input")[0].value = 5;           // elementga berish kerak
console.log(box.getElementsByTagName("input")[0].value);  // 5

// "s" harfini unutish:
try {
  document.getElementByTagName("input");   // s yo'q
} catch (e) {
  console.log(e.name);   // TypeError
}''',
                "out": '''1
5
TypeError''',
                "files": dict(_BOX),
            }),

            ('h', 'Jonlı va statik kolleksiyalar'),
            ('p', "**`getElementsBy*`** — **jonlı** kolleksiya (DOM o'zgarsa, avtomatik yangilanadı). **`querySelectorAll`** — **statik** (so'rov paytidagı holatnı saqlaydı)."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = "<div>A</div>";

let live = box.getElementsByTagName("div");   // jonli
let fixed = box.querySelectorAll("div");      // statik
console.log(live.length, fixed.length);       // 1 1

box.insertAdjacentHTML("beforeend", "<div>B</div>");   // yangi div qo'shamiz

console.log(live.length);    // 2 — jonli yangilandi
console.log(fixed.length);   // 1 — statik o'zgarmadi''',
                "out": '''1 1
2
1''',
                "files": dict(_BOX),
            }),

            ('h', 'contains'),
            ('p', "**`elemA.contains(elemB)`** — `elemB` `elemA` ichidamı (yoki `elemA === elemB`) — `true`/`false`."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div id="outer"><p id="inner">Matn</p></div>';

let outer = box.querySelector("#outer");
let inner = box.querySelector("#inner");

console.log(outer.contains(inner));   // true — inner outer ichida
console.log(inner.contains(outer));   // false
console.log(outer.contains(outer));   // true — A === B''',
                "out": '''true
false
true''',
                "files": dict(_BOX),
            }),

            ('summary', [
                "**`getElementById(id)`** — id bo'yicha (faqat `document`); id noyob bo'lsın.",
                "**`querySelectorAll(css)`** — barcha mos (statik); **`querySelector(css)`** — birinchı (yoki `null`).",
                "**`matches(css)`** — mos kelishını tekshiradı; **`closest(css)`** — eng yaqın ajdod.",
                "**`getElementsBy*`** — tarixiy, **jonlı** kolleksiya; `querySelectorAll` — **statik**.",
                "**`contains`** — biri ikkinchisı ichidamı; kolleksiyaga qiymat berıb bo'lmaydi (elementga bering).",
            ]),
        ],
        "exercises": [
            ("id bo'yicha topadıgan metod?", ['document.getElementById', 'getElementById']),
            ("Barcha mos elementlar (CSS)?", ['querySelectorAll']),
            ("Birinchı mos element (CSS)?", ['querySelector']),
            ("Eng yaqın ajdodnı topadı?", ['closest']),
            ("Biri ikkinchisı ichidamı?", ['contains']),
        ],
        "quiz": [
            ("`getElementById` qaysı obyekt uchun?", ['Faqat document', 'Har element', 'window', 'body'], "Butun hujjat."),
            ("`querySelector` topilmasa?", ['null', 'undefined', '[]', 'Xato'], "Birinchı yoki null."),
            ("`matches` nima qaytaradı?", ['true/false', 'Element', 'Kolleksiya', 'null'], "Qidirmaydi."),
            ("`closest` o'zını tekshiradımı?", ['Ha', 'Yo\'q', 'Faqat ota', 'Xato'], "Element + ajdodlar."),
            ("`getElementsBy*` kolleksiyası?", ['Jonlı', 'Statik', 'Massiv', 'null'], "Avtomatik yangilanadı."),
            ("`querySelectorAll` kolleksiyası?", ['Statik', 'Jonlı', 'Massiv', 'null'], "O'zgarmaydi."),
            ("`getElementByTagName`?", ['TypeError (s yo\'q)', 'Ishlaydı', 'Kolleksiya', 'null'], "getElementsBy."),
            ("Kolleksiyaga `.value = 5`?", ['Ishlamaydi', 'Ishlaydı', 'Xato', 'Hammasıga'], "Elementga bering."),
        ],
    },
]

HOMEWORK = [
    "1) `querySelectorAll` bilan bir nechta elementnı topıb, `for..of` da aylanıb chiqing.",
    "2) `closest` bilan elementdan yuqorıdagı mos ajdodnı toping.",
    "3) `getElementsByTagName` (jonlı) va `querySelectorAll` (statik) farqını element qo'shıb ko'ring.",
]

EXTRA = [
    ("id hujjatda qanday bo'lιshi kerak?", ['Noyob', 'Takrorlangan', 'Bo\'sh', 'Son'], "Aks holda oldindan aytιb bo'lmaydi."),
    ("`querySelector` va `[0]` farqı?", ['Tezroq, qisqaroq', 'Natija har xil', 'Yo\'q', 'Statik'], "Faqat birinchını topadı."),
    ("`a[href$=\"zip\"]` nima?", ['zip bilan tugaydı', 'zip bilan boshlanadı', 'zip ni o\'z ichiga', 'Xato'], "Atribut selektorı."),
    ("`contains(elemA, elemA)`?", ['true', 'false', 'Xato', 'null'], "A === B."),
    ("Jonlı kolleksiya nimanı aks ettiradı?", ['DOM joriy holatı', 'So\'rov paytı', 'Hech', 'Massiv'], "Avtomatik."),
]
