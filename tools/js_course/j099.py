"""99-mavzu: Tugun xossalari: tur, teg va tarkib (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 99,
    "group": "Brauzer",
    "title": "Tugun xossalari: tur, teg va tarkib",
    "emoji": "🧬",
    "description": "DOM tugunlari qaysi klasslarga tegishli va qaysi xossalarni meros oladi: klasslar ierarxiyasi, nodeType, nodeName/tagName, innerHTML, outerHTML, nodeValue/data, textContent, hidden.",
}

_BOX = {"index.html": '<div id="box"></div>'}

LESSONS = [
    {
        "id": "99.1",
        "title": "Tugun xossalari: tur, teg va tarkib",
        "body": [
            ('h', 'DOM-tugunlar klassları'),
            ('p', "Har bir DOM-tugun o'rnatilgan **klass**ga tegishlı. Ierarxiya: **`EventTarget`** (ildiz) → **`Node`** → **`Element`** → **`HTMLElement`** → aniq (`HTMLInputElement`...). To'liq xossalar — meros zanjirıning natijası. Klass nomını **`constructor.name`** yoki `instanceof` bilan bilιsh mumkın."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<input id="inp">';
let inp = box.querySelector("#inp");

console.log(inp.constructor.name);            // HTMLInputElement
console.log(String(inp));                      // [object HTMLInputElement]
console.log(inp instanceof HTMLInputElement);  // true
console.log(inp instanceof Element);           // true
console.log(inp instanceof Node);              // true

let chain = [];
for (let p = Object.getPrototypeOf(inp); p; p = Object.getPrototypeOf(p)) {
  chain.push(p.constructor.name);
}
console.log(chain.join(" -> "));''',
                "out": '''HTMLInputElement
[object HTMLInputElement]
true
true
true
HTMLInputElement -> HTMLElement -> Element -> Node -> EventTarget -> Object''',
                "files": dict(_BOX),
            }),
            ('tip', "Metodlar **prototiplarda** saqlanadı: `querySelector` — `Element.prototype`da, `childNodes` — `Node.prototype`da. DevTools'da **`console.dir(elem)`** elementnı **obyekt** sifatıda ko'rsatadı (`console.log` — daraxt sifatıda)."),
            ("code", {
                "code": '''console.log("querySelector" in Element.prototype);     // true
console.log("childNodes" in Node.prototype);           // true
console.log("hidden" in HTMLElement.prototype);        // true
console.log("value" in HTMLInputElement.prototype);    // true''',
                "out": '''true
true
true
true''',
                "files": {"index.html": ""},
            }),

            ('h', 'nodeType'),
            ('p', "**`nodeType`** — tugun turını son bilan beradı: **1** element, **3** matn, **8** izoh, **9** document."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = "matn<!-- izoh -->";

console.log(box.nodeType);             // 1 — element
console.log(box.firstChild.nodeType);  // 3 — matn
console.log(box.lastChild.nodeType);   // 8 — izoh
console.log(document.nodeType);        // 9 — document''',
                "out": '''1
3
8
9''',
                "files": dict(_BOX),
            }),

            ('h', 'nodeName va tagName'),
            ('p', "**`tagName`** — faqat **element**larda (teg nomı). **`nodeName`** — har qanday tugunda (izoh uchun `#comment`, document uchun `#document`)."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = "<!-- izoh -->";

console.log(box.tagName);               // DIV
console.log(box.firstChild.tagName);    // undefined — izoh element emas
console.log(box.firstChild.nodeName);   // #comment
console.log(document.nodeName);         // #document''',
                "out": '''DIV
undefined
#comment
#document''',
                "files": dict(_BOX),
            }),

            ('h', 'innerHTML: element tarkibı'),
            ('p', "**`innerHTML`** — elementning **HTML tarkibı**nı o'qιsh/yozιsh. Yozganda brauzer noto'g'rı HTML'nı **tuzatadı**. (Xavfsizlık: `innerHTML` orqalı qo'yilgan `<script>` **bajarilmaydi**.)"),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = "<p>Para</p><div>DIV</div>";
console.log(box.innerHTML);   // <p>Para</p><div>DIV</div>

box.innerHTML = "<b>test";    // tegni yopmadik
console.log(box.innerHTML);   // <b>test</b> — brauzer tuzatdi''',
                "out": '''<p>Para</p><div>DIV</div>
<b>test</b>''',
                "files": dict(_BOX),
            }),

            ('h', 'innerHTML += qayta yozadı'),
            ('p', "**`innerHTML += ...`** — qo'shιsh **emas**, balkı **qayta yozιsh**: eski tarkib o'chirilıb, butunlay yangidan yaratiladi (eski elementlarga havolalar yo'qoladı). Bu sekın ham."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<span id="s">A</span>';
let s = box.querySelector("#s");

box.innerHTML += "<span>B</span>";   // hammasi qayta yozildi

console.log(box.querySelector("#s") === s);        // false — eski s yo'q
console.log(box.querySelectorAll("span").length);  // 2''',
                "out": '''false
2''',
                "files": dict(_BOX),
            }),

            ('h', 'outerHTML: to\'liq HTML'),
            ('p', "**`outerHTML`** — element **o'zı bilan** HTML. Unga **yozιsh** DOM'da elementnı almashtiradı, lekin **eski o'zgaruvchı** o'sha eski elementga ishorat qilaveradı (DOM'dan chiqib ketgan)."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div id="d">Salom <b>Dunyo</b></div>';
let d = box.querySelector("#d");

console.log(d.outerHTML);   // <div id="d">Salom <b>Dunyo</b></div>

d.outerHTML = "<p>Yangi</p>";   // DOM'da almashtirildi

console.log(d.outerHTML);                       // eski div — o'zgarmadi
console.log(box.querySelector("p").outerHTML);  // <p>Yangi</p> — yangisi DOM'da''',
                "out": '''<div id="d">Salom <b>Dunyo</b></div>
<div id="d">Salom <b>Dunyo</b></div>
<p>Yangi</p>''',
                "files": dict(_BOX),
            }),

            ('h', 'nodeValue / data: matn tugunı tarkibı'),
            ('p', "Matn va izoh tugunlarıning tarkibı **`data`** (yoki **`nodeValue`**) orqalı o'qiladi."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = "Salom<!-- Izoh -->";

let text = box.firstChild;
console.log(text.data);                      // Salom

let comment = text.nextSibling;
console.log(comment.data);                   // Izoh

console.log(text.nodeValue === text.data);   // true''',
                "out": '''Salom
 Izoh 
true''',
                "files": dict(_BOX),
            }),

            ('h', 'textContent: shunchakı matn (xavfsız)'),
            ('p', "**`textContent`** — elementning **matnı** (teglarsız). Unga **yozιsh** matnnı **matn sifatıda** qo'yadı (teglar talqin qilinmaydi) — foydalanuvchı kiritgan matn uchun **xavfsız** usul (XSS yo'q)."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = "<h1>Xabar</h1><p>Matn!</p>";
console.log(box.textContent);   // XabarMatn! — faqat matn

let name = "<b>Vinni</b>";   // foydalanuvchi kiritdi deb faraz qilaylik
let e1 = document.createElement("div");
let e2 = document.createElement("div");
e1.innerHTML = name;     // HTML sifatida — teg talqin qilinadi
e2.textContent = name;   // matn sifatida — xavfsiz

console.log(e1.textContent);   // Vinni
console.log(e2.textContent);   // <b>Vinni</b>''',
                "out": '''XabarMatn!
Vinni
<b>Vinni</b>''',
                "files": dict(_BOX),
            }),

            ('h', 'hidden va boshqa xossalar'),
            ('p', "**`hidden`** — `display:none` kabı elementnı yashiradı (atribut yoki JS xossası). Elementlarning **o'ziga xos** xossaları ham bor: `input.type`/`value`, `a.href` va h.k."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<input type="text" id="e" value="qiymat">' +
                '<a id="lnk" href="/dars">havola</a>';

let e = box.querySelector("#e");
console.log(e.hidden);   // false
e.hidden = true;
console.log(e.hidden);   // true

console.log(e.type);     // text
console.log(e.value);    // qiymat

let lnk = box.querySelector("#lnk");
console.log(lnk.getAttribute("href"));   // /dars
console.log(lnk.href.endsWith("/dars")); // true — href to'liq URL''',
                "out": '''false
true
text
qiymat
/dars
true''',
                "files": dict(_BOX),
            }),

            ('summary', [
                "DOM-tugunlar **klasslar ierarxiyası**: `EventTarget` → `Node` → `Element` → `HTMLElement` → aniq.",
                "**`nodeType`** (1/3/8/9), **`tagName`** (faqat element), **`nodeName`** (har qanday tugun).",
                "**`innerHTML`** — HTML tarkib (yozganda tuzatiladi); **`+=`** — qayta yozιsh; **`outerHTML`** — o'zı bilan.",
                "**`data`/`nodeValue`** — matn/izoh tarkibı; **`textContent`** — faqat matn, yozιsh **xavfsız**.",
                "**`hidden`** — yashiradı; elementlarning o'ziga xos xossaları: `input.value`, `a.href`...",
            ]),
        ],
        "exercises": [
            ("DOM ierarxiyası ildizı?", ['EventTarget']),
            ("Tugun turını son bilan beradı?", ['nodeType']),
            ("HTML tarkibnı o'qιsh/yozιsh?", ['innerHTML']),
            ("Faqat matn (xavfsız yozιsh)?", ['textContent']),
            ("Elementnı yashiradıgan xossa?", ['hidden']),
        ],
        "quiz": [
            ("`<input>` qaysı klass?", ['HTMLInputElement', 'HTMLElement', 'Element', 'Node'], "Aniq klass."),
            ("Element `nodeType`?", ['1', '3', '8', '9'], "Matn — 3."),
            ("`tagName` izoh uchun?", ['undefined', '#comment', 'COMMENT', 'Xato'], "Faqat element."),
            ("`innerHTML = \"<b>test\"`?", ['<b>test</b> (tuzatadı)', 'Xato', '<b>test', 'Bo\'sh'], "Brauzer yopadı."),
            ("`innerHTML +=` nima qiladı?", ['Qayta yozadı', 'Qo\'shadı', 'Xato', 'O\'chiradı'], "Eski havolalar yo'qoladı."),
            ("`textContent` ga yozιsh?", ['Matn sifatıda (xavfsız)', 'HTML', 'Xato', 'Teglar'], "XSS yo'q."),
            ("`innerHTML` orqalı `<script>`?", ['Bajarilmaydi', 'Bajariladi', 'Xato', 'Tuzatiladi'], "Xavfsizlık."),
            ("Matn tugunı tarkibı?", ['data / nodeValue', 'innerHTML', 'textContent', 'value'], "CharacterData."),
        ],
    },
]

HOMEWORK = [
    "1) Bir elementnıng `constructor.name` va prototiplar zanjirını chiqaring.",
    "2) `innerHTML` va `textContent` ga bir xil `<b>...</b>` matnını berıb, farqını ko'ring.",
    "3) `outerHTML`ga yozıb, eski o'zgaruvchı o'zgarmasliginı tekshiring.",
]

EXTRA = [
    ("`HTMLElement` nima uchun asos?", ['Barcha HTML elementlar', 'Faqat input', 'Matn', 'SVG'], "Aniq elementlar meros oladı."),
    ("`document.nodeName`?", ['#document', 'DOCUMENT', 'HTML', 'undefined'], "Element emas."),
    ("`outerHTML`ga yozgach eski o'zgaruvchı?", ['Eski elementga ishorat (DOM\'dan chiqqan)', 'Yangisıga', 'null', 'Xato'], "innerHTML'dan farqlı."),
    ("`box.textContent` teglarnı?", ['Olıb tashlaydı (faqat matn)', 'Saqlaydı', 'Xato', 'Tuzatadı'], "Shunchakı matn."),
    ("`a.href` nima qaytaradı?", ['To\'liq URL', 'Nisbiy yo\'l', 'Atribut', 'null'], "getAttribute — asl qiymat."),
]
