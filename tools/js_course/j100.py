"""100-mavzu: Atributlar va xossalar (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 100,
    "group": "Brauzer",
    "title": "Atributlar va xossalar",
    "emoji": "🔁",
    "description": "Standart atributlar DOM-xossalarga aylanadi, lekin har doim bir xil emas. DOM-xossalar, HTML-atributlar, getAttribute/setAttribute, sinxronlash, turlangan xossalar, nostandart atributlar va data-*/dataset.",
}

_BOX = {"index.html": '<div id="box"></div>'}

LESSONS = [
    {
        "id": "100.1",
        "title": "Atributlar va xossalar",
        "body": [
            ('h', 'DOM-xossalar'),
            ('p', "Brauzer HTML'nı o'qıb DOM-obyektlar yaratادı. DOM-tugunlar — oddiy JavaScript obyektları: ularga **o'z xossa/metod**larnı qo'shιsh mumkın (registrga sezgır)."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div id="d"></div>';
let d = box.querySelector("#d");

d.myData = { title: "Imperator" };          // o'z xossamiz
console.log(d.myData.title);                 // Imperator

d.sayTagName = function () { return this.tagName; };  // o'z metodimiz
console.log(d.sayTagName());                 // DIV''',
                "out": '''Imperator
DIV''',
                "files": dict(_BOX),
            }),

            ('h', 'HTML-atributlar → xossalar'),
            ('p', "**Standart** atributlar avtomatik DOM-xossalarga aylanadı, **nostandart** — yo'q."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div id="test" something="non-standard"></div>';
let d = box.querySelector("#test");

console.log(d.id);          // test — standart atribut -> xossa
console.log(d.something);   // undefined — nostandart''',
                "out": '''test
undefined''',
                "files": dict(_BOX),
            }),

            ('h', 'Bir teg uchun standart — boshqasıga yo\'q'),
            ('p', "`type` **`<input>`** uchun standart, lekin **`<div>`** uchun emas. Standart atributlar element klassı spetsifikatsiyasıda tasvirlanadi."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<input id="inp" type="text"><div id="dv" type="..."></div>';

console.log(box.querySelector("#inp").type);   // text — input uchun standart
console.log(box.querySelector("#dv").type);    // undefined — div uchun emas''',
                "out": '''text
undefined''',
                "files": dict(_BOX),
            }),

            ('h', 'getAttribute va boshqa metodlar'),
            ('p', "Barcha atributlar (nostandart ham) metodlar bilan: **`hasAttribute`**, **`getAttribute`**, **`setAttribute`**, **`removeAttribute`**. Ular **HTML'dagi** narsa bilan ishlaydı. `elem.attributes` — barcha atributlar (`name`/`value`). Nomlar **registrga sezgır emas**, qiymatları **doim satr**."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div id="elem" about="Elephant"></div>';
let elem = box.querySelector("#elem");

console.log(elem.getAttribute("About"));   // Elephant — registrga sezgir emas
elem.setAttribute("Test", 123);            // satrga aylanadi
console.log(elem.outerHTML);               // atributlar HTML'da ko'rinadi

for (let attr of elem.attributes) console.log(attr.name + "=" + attr.value);
console.log(elem.hasAttribute("about"));   // true''',
                "out": '''Elephant
<div id="elem" about="Elephant" test="123"></div>
id=elem
about=Elephant
test=123
true''',
                "files": dict(_BOX),
            }),

            ('h', 'Atribut va xossa sinxronlashuvı'),
            ('p', "Standart atribut o'zgarsa — xossa yangilanadı, va **teskarisıga** ham (ba'zı istisnolar bilan)."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = "<input>";
let input = box.querySelector("input");

input.setAttribute("id", "id");          // atribut -> xossa
console.log(input.id);                   // id

input.id = "newId";                      // xossa -> atribut
console.log(input.getAttribute("id"));   // newId''',
                "out": '''id
newId''',
                "files": dict(_BOX),
            }),

            ('h', 'Istisno: input.value'),
            ('p', "**`input.value`** faqat **bir yo'nalishda** sinxronlanadı: atribut → xossa, lekin xossa → atribut **emas**. Foydalı: foydalanuvchı kiritgan qiymat o'zgarsa ham, HTML'dagi **asl** qiymat atributda qoladı."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = "<input>";
let input = box.querySelector("input");

input.setAttribute("value", "text");        // atribut -> xossa
console.log(input.value);                    // text

input.value = "newValue";                    // xossa -> atribut EMAS
console.log(input.getAttribute("value"));    // text (yangilanmadi!)''',
                "out": '''text
text''',
                "files": dict(_BOX),
            }),

            ('h', 'DOM-xossalar turlangan'),
            ('p', "DOM-xossalar har doim satr **emas**. Masalan **`input.checked`** — **boolean**, atribut esa satr (`\"\"`)."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<input type="checkbox" checked>';
let input = box.querySelector("input");

console.log(JSON.stringify(input.getAttribute("checked")));   // "" — atribut satr
console.log(input.checked);                                    // true — xossa boolean''',
                "out": '''""
true''',
                "files": dict(_BOX),
            }),

            ('h', 'style — obyekt'),
            ('p', "**`style`** atributı — satr, lekin **`style` xossası** — obyekt (`CSSStyleDeclaration`)."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div style="color:red;font-size:120%">H</div>';
let div = box.querySelector("div");

console.log(div.getAttribute("style"));   // color:red;font-size:120% — satr
console.log(String(div.style));            // [object CSSStyleDeclaration] — obyekt
console.log(div.style.color);              // red''',
                "out": '''color:red;font-size:120%
[object CSSStyleDeclaration]
red''',
                "files": dict(_BOX),
            }),

            ('h', 'href — doim to\'liq URL'),
            ('p', "Ba'zı xossalar atributdan **farq qiladı**: **`a.href`** xossası atributda nisbiy/`#hash` bo'lsa ham **to'liq URL** saqlaydı. Asl qiymat kerak bo'lsa — **`getAttribute`**."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<a href="#hello">link</a>';
let a = box.querySelector("a");

console.log(a.getAttribute("href"));    // #hello — asl atribut
console.log(a.href.endsWith("#hello")); // true — xossa to'liq URL''',
                "out": '''#hello
true''',
                "files": dict(_BOX),
            }),

            ('h', 'Nostandart atributlar va data-* / dataset'),
            ('p', "Nostandart atributlar HTML'dan JS'ga ma'lumot uzatιsh yoki elementlarnı belgilash uchun ishlatiladi. **`data-*`** atributları maxsus: ular **`elem.dataset`** orqalı o'qiladi/yoziladi (camelCase: `data-order-state` → `dataset.orderState`)."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div id="o" data-order-state="new" data-about="Elephant"></div>';
let order = box.querySelector("#o");

console.log(order.dataset.orderState);   // new (data-order-state -> orderState)
console.log(order.dataset.about);        // Elephant

order.dataset.orderState = "pending";    // yozish
console.log(order.getAttribute("data-order-state"));   // pending''',
                "out": '''new
Elephant
pending''',
                "files": dict(_BOX),
            }),

            ('summary', [
                "DOM-tugunlar oddiy obyektlar — o'z xossa/metod qo'shιsh mumkın; **standart** atributlar xossaga aylanadı, nostandart — yo'q.",
                "Barcha atributlar: **`getAttribute`/`setAttribute`/`hasAttribute`/`removeAttribute`** (nomlar registrga sezgır emas, qiymat satr).",
                "Standart atribut ↔ xossa **sinxron**; istisno — **`input.value`** (faqat atribut → xossa).",
                "Xossalar **turlangan**: `checked` — boolean, `style` — obyekt, `href` — to'liq URL.",
                "**`data-*`** atributları — **`dataset`** orqalı (camelCase): nostandart ma'lumot uchun eng to'g'rı yo'l.",
            ]),
        ],
        "exercises": [
            ("Atribut qiymatını oladıgan metod?", ['getAttribute']),
            ("Atribut o'rnatadıgan metod?", ['setAttribute']),
            ("input.value qaysı yo'nalishda sinxron?", ['atribut -> xossa', 'bir tomonlama', 'atributdan']),
            ("data-* atributlar qaysı xossa orqalı?", ['dataset', 'elem.dataset']),
            ("data-order-state dataset'da?", ['orderState', 'dataset.orderState']),
        ],
        "quiz": [
            ("Nostandart atribut DOM-xossaga?", ['Aylanmaydi', 'Aylanadı', 'Ba\'zan', 'Xato'], "getAttribute kerak."),
            ("Atribut qiymatları qanday tur?", ['Doim satr', 'Har xil', 'Boolean', 'Son'], "getAttribute satr."),
            ("Atribut nomları registrga?", ['Sezgır emas', 'Sezgır', 'Faqat kichik', 'Xato'], "id == ID."),
            ("`input.value` xossasını o'zgartirsak?", ['Atribut o\'zgarmaydi', 'Atribut ham', 'Xato', 'Ikkalası'], "Bir tomonlama."),
            ("`input.checked` turı?", ['boolean', 'satr', 'son', 'obyekt'], "Atribut satr."),
            ("`div.style` turı?", ['Obyekt (CSSStyleDeclaration)', 'Satr', 'Massiv', 'null'], "Atribut satr."),
            ("`a.href` xossası?", ['To\'liq URL', 'Nisbiy', 'Atribut', '#hash'], "getAttribute — asl."),
            ("`data-user-id` dataset'da?", ['userId', 'user-id', 'dataUserId', 'userid'], "camelCase."),
        ],
    },
]

HOMEWORK = [
    "1) Elementga `setAttribute` bilan nostandart atribut qo'shıb, `getAttribute` bilan o'qing.",
    "2) `input.value` ni atribut va xossa orqalı o'zgartirıb, sinxronlashnı tekshiring.",
    "3) `data-*` atribut qo'yıb, `dataset` (camelCase) orqalı o'qıb-yozing.",
]

EXTRA = [
    ("`elem.attributes` nima?", ['Barcha atributlar kolleksiyası', 'Xossalar', 'Massiv', 'null'], "name/value."),
    ("`hasAttribute`?", ['Atribut bor-yo\'qlıgı', 'Qiymat', 'O\'chiradı', 'Yozadı'], "true/false."),
    ("Nega `input.value` bir tomonlama?", ['Asl qiymatnı saqlash uchun', 'Tezlik', 'Xato', 'Xavfsizlık'], "Foydalanuvchı o'zgartirsa ham."),
    ("`getAttribute(\"style\")`?", ['Satr', 'Obyekt', 'null', 'CSSStyleDeclaration'], "Xossa — obyekt."),
    ("`data-*` ni stillashda?", ['[data-x=\"...\"] selektor', 'class', 'id', 'Xato'], "Atribut selektorı."),
]
