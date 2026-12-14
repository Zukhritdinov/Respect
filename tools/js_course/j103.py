"""103-mavzu: Elementlar o'lchamlari va aylantirish (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 103,
    "group": "Brauzer",
    "title": "Elementlar o'lchamlari va aylantirish",
    "emoji": "📐",
    "description": "Elementning geometrik xossalari: offsetWidth/Height, offsetParent/Left/Top, clientLeft/Top va clientWidth/Height, scrollWidth/Height va scrollTop/Left — o'lchamlarni o'qish va aylantirishni boshqarish.",
}

_BOX = {"index.html": '<div id="box"></div>'}

LESSONS = [
    {
        "id": "103.1",
        "title": "Elementlar o'lchamlari va aylantirish",
        "body": [
            ('h', 'offsetWidth va offsetHeight'),
            ('p', "Elementning **to'liq** ko'rinadıgan o'lchamı (tarkıb + padding + **ramka**). Bu xossalar — **sonlar** (`\"390px\"` emas, `390`). Element hujjatda va ko'rinadıgan bo'lgandagına ishlaydı."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div id="e" style="width:300px;height:200px;' +
                'border:25px solid #000;padding:20px;' +
                'overflow:hidden;box-sizing:content-box">x</div>';
let e = box.querySelector("#e");

console.log(e.offsetWidth);    // 390 = 300 + 2*20 (padding) + 2*25 (border)
console.log(e.offsetHeight);   // 290 = 200 + 2*20 + 2*25''',
                "out": '''390
290''',
                "files": dict(_BOX),
            }),

            ('h', 'clientLeft/Top va clientWidth/Height'),
            ('p', "**`clientLeft`/`clientTop`** — chap/yuqorı **ramka** kengligı. **`clientWidth`/`clientHeight`** — ichkı o'lcham: tarkıb + padding, lekin **ramkasız** (va scrollbarsız)."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div id="e" style="width:300px;height:200px;' +
                'border:25px solid #000;padding:20px;' +
                'overflow:hidden;box-sizing:content-box">x</div>';
let e = box.querySelector("#e");

console.log(e.clientLeft);     // 25 — chap ramka
console.log(e.clientTop);      // 25 — yuqori ramka
console.log(e.clientWidth);    // 340 = 300 + 2*20 (ramkasiz)
console.log(e.clientHeight);   // 240 = 200 + 2*20''',
                "out": '''25
25
340
240''',
                "files": dict(_BOX),
            }),
            ('tip', "Ichkı tomonda **scrollbar** bo'lsa, u `clientWidth`/`clientHeight`dan **chiqarıb tashlanadi** (scrollbar o'rnını egallaydı). Bizning misolda `overflow:hidden` — scrollbar yo'q."),

            ('h', 'offsetParent, offsetLeft, offsetTop'),
            ('p', "**`offsetParent`** — eng yaqın joylashgan (positioned) ajdod. **`offsetLeft`/`offsetTop`** — shu ajdodga nisbatan koordinata (sonlar)."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<main style="position:relative"><article>' +
                '<div id="e" style="position:absolute;left:180px;top:180px">x</div>' +
                '</article></main>';
let e = box.querySelector("#e");

console.log(e.offsetParent.tagName);   // MAIN — positioned ajdod
console.log(e.offsetLeft);             // 180 (son, "180px" emas)
console.log(e.offsetTop);              // 180''',
                "out": '''MAIN
180
180''',
                "files": dict(_BOX),
            }),

            ('h', 'Yashirin / hujjatda bo\'lmagan elementlar'),
            ('p', "Agar element **hujjatda bo'lmasa** yoki **`display:none`** bo'lsa, barcha geometrik xossalar **0** (yoki `offsetParent` — `null`). Bu yashirinnı tekshirιshda qulay."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div id="h" style="display:none">yashirin</div>';
let hidden = box.querySelector("#h");
let fresh = document.createElement("div");   // hali hujjatda emas

console.log(fresh.offsetParent);   // null
console.log(fresh.offsetWidth);    // 0
console.log(hidden.offsetHeight);  // 0 — display:none

function isHidden(el) { return !el.offsetWidth && !el.offsetHeight; }
console.log(isHidden(hidden));     // true''',
                "out": '''null
0
0
true''',
                "files": dict(_BOX),
            }),

            ('h', 'scrollWidth, scrollHeight'),
            ('p', "**`scrollWidth`/`scrollHeight`** — **to'liq** tarkib o'lchamı, ko'rinmaydıgan (aylantirilgan) qismı bilan birga. `clientHeight` — faqat ko'rinadıgan qism."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div id="sc" style="width:100px;height:100px;' +
                'overflow:hidden;box-sizing:content-box">' +
                '<div style="height:300px"></div></div>';
let sc = box.querySelector("#sc");

console.log(sc.scrollHeight);                   // 300 — to'liq tarkib
console.log(sc.clientHeight);                   // 100 — ko'rinadigan qism
console.log(sc.scrollHeight > sc.clientHeight); // true — tarkib sig'madi''',
                "out": '''300
100
true''',
                "files": dict(_BOX),
            }),
            ('idea', "**`scrollHeight`** bilan elementnı tarkibıga **moslab cho'zιsh** mumkın: `el.style.height = el.scrollHeight + \"px\"` — endı aylantirιsh kerak emas."),

            ('h', 'scrollTop va scrollLeft'),
            ('p', "**`scrollTop`/`scrollLeft`** — aylantirilgan masofa (o'qιsh **va** yozιsh mumkın). `scrollTop = 0` — eng yuqorı; juda katta qiymat (`1e9`) — eng past (brauzer **chegaraga** yopishtiradı)."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div id="sc" style="width:100px;height:100px;' +
                'overflow:hidden;box-sizing:content-box">' +
                '<div style="height:300px"></div></div>';
let sc = box.querySelector("#sc");

console.log(sc.scrollTop);   // 0 — eng yuqorida

sc.scrollTop = 1e9;          // juda katta -> eng pastga yopishadi
console.log(sc.scrollTop);   // 200 = scrollHeight(300) - clientHeight(100)

sc.scrollTop = 0;
console.log(sc.scrollTop);   // 0''',
                "out": '''0
200
0''',
                "files": dict(_BOX),
            }),

            ('h', 'Nega CSS emas, geometriya?'),
            ('p', "O'lchamnı **`getComputedStyle().width`** bilan olmang: u `auto`, foiz yoki `box-sizing`ga qarab ishonchsız bo'lιshi mumkın. **Geometrik xossalar** (`offsetWidth`...) doim **aniq son** (piksel) beradı."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<span id="s">Salom!</span>';
let s = box.querySelector("#s");

console.log(getComputedStyle(s).width);   // auto — inline element uchun
console.log(typeof s.offsetWidth);        // number — geometriya aniq son''',
                "out": '''auto
number''',
                "files": dict(_BOX),
            }),

            ('summary', [
                "**`offsetWidth`/`offsetHeight`** — to'liq o'lcham (tarkıb+padding+ramka), **sonlar**.",
                "**`clientLeft`/`clientTop`** — ramka; **`clientWidth`/`clientHeight`** — ichkı (ramkasız, scrollbarsız).",
                "**`offsetParent`** + **`offsetLeft`/`offsetTop`** — positioned ajdodga nisbatan koordinatalar.",
                "**`scrollWidth`/`scrollHeight`** — to'liq tarkib; **`scrollTop`/`scrollLeft`** — aylantirιsh (o'qιsh/yozιsh).",
                "Hujjatda yo'q / `display:none` → **0**; o'lcham uchun **geometriya**nı oling, `getComputedStyle`'nı emas.",
            ]),
        ],
        "exercises": [
            ("To'liq kenglik (ramka bilan)?", ['offsetWidth']),
            ("Chap ramka kengligı?", ['clientLeft']),
            ("Ichkı kenglik (ramkasız)?", ['clientWidth']),
            ("To'liq tarkib balandligı?", ['scrollHeight']),
            ("Aylantirilgan masofa (yuqoridan)?", ['scrollTop']),
        ],
        "quiz": [
            ("`offsetWidth` nimanı o'z ichiga oladı?", ['Tarkıb+padding+ramka', 'Faqat tarkıb', 'Ramkasız', 'scrollbar'], "To'liq."),
            ("`offsetWidth` turı?", ['number', 'satr (390px)', 'obyekt', 'null'], "Aniq son."),
            ("`clientWidth`da ramka?", ['Yo\'q', 'Ha', 'Ba\'zan', 'Faqat chap'], "Ichkı."),
            ("`display:none` element `offsetHeight`?", ['0', 'null', 'Haqiqiy', 'Xato'], "Ko'rinmaydi."),
            ("`scrollHeight` nima?", ['To\'liq tarkib (yashirin ham)', 'Ko\'ringan qism', 'Ramka', 'Son emas'], "clientHeight — ko'ringan."),
            ("`scrollTop = 1e9`?", ['Eng pastga yopishadı', 'Xato', '1e9 bo\'ladı', 'null'], "Chegaraga."),
            ("`offsetParent` yo'q bo'lsa?", ['null', '0', 'body', 'Xato'], "display:none / detached."),
            ("O'lcham uchun nima ishonchli?", ['Geometriya (offsetWidth)', 'getComputedStyle', 'style', 'cssText'], "Aniq piksel."),
        ],
    },
]

HOMEWORK = [
    "1) Ramka va padding'lı element yasab, `offsetWidth` = tarkıb+padding+ramka ekanını tekshiring.",
    "2) `scrollHeight` va `clientHeight` ni solishtirιb, tarkib sig'gan-sig'maganini aniqlang.",
    "3) `isHidden(el)` funksiyasını yozıb, `display:none` elementda sinab ko'ring.",
]

EXTRA = [
    ("`clientTop` nimanı beradı?", ['Yuqorı ramka', 'Padding', 'Margin', 'scroll'], "clientLeft — chap."),
    ("`offsetLeft` turı?", ['Son', 'Satr', 'px', 'Obyekt'], "\"180px\" emas."),
    ("scrollbar `clientWidth`ga?", ['Kirmaydi', 'Kiradı', 'Ba\'zan', 'Xato'], "Ichkı o'lcham."),
    ("`el.style.height = el.scrollHeight + \"px\"`?", ['Tarkibga moslab cho\'zadı', 'Yashiradı', 'Xato', 'Aylantiradi'], "Scroll kerak emas."),
    ("Nega `getComputedStyle().width` emas?", ['auto/foiz/box-sizing ishonchsız', 'Tez', 'Xato', 'Doim px'], "Geometriya aniq."),
]
