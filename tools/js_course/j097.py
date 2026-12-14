"""97-mavzu: DOM elementlari bo'ylab navigatsiya (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 97,
    "group": "Brauzer",
    "title": "DOM elementlari bo'ylab navigatsiya",
    "emoji": "🧭",
    "description": "document dan boshlab istalgan tugunga yetib borish: documentElement/body/head, childNodes, firstChild/lastChild, qo'shnilar va ota, faqat elementlar uchun havolalar, DOM-kolleksiyalar va jadval navigatsiyasi.",
}

_BOX = {"index.html": '<div id="box"></div>'}

LESSONS = [
    {
        "id": "97.1",
        "title": "DOM elementlari bo'ylab navigatsiya",
        "body": [
            ('h', 'Yuqorıda: documentElement, body, head'),
            ('p', "Barcha amallar **`document`**dan boshlanadı. Daraxtning eng yuqorı elementları: **`document.documentElement`** (`<html>`), **`document.body`** (`<body>`), **`document.head`** (`<head>`)."),
            ('tip', "`document.body` **`null`** bo'lιshi mumkın — skript `<head>`da bo'lsa, `<body>` hali o'qilmagan. DOM'da **`null`** = «mavjud emas»."),
            ("code", {
                "code": '''console.log(document.documentElement.tagName);   // HTML — ildiz
console.log(document.body.tagName);               // BODY
console.log(document.head.tagName);               // HEAD
console.log(document.body.parentNode === document.documentElement);   // true''',
                "out": '''HTML
BODY
HEAD
true''',
                "files": {"index.html": ""},
            }),

            ('h', 'Bolalar: childNodes'),
            ('p', "**Bolalar** — bevosita ichkaridagı tugunlar; **avlodlar** — barcha ichkaridagilar (bolalar, ularning bolaları...). **`childNodes`** — barcha bolalar (matn tugunları ham)."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = "<div>a</div><ul><li>x</li></ul><div>b</div>";

console.log(box.childNodes.length);   // 3
for (let node of box.childNodes) console.log(node.nodeName);''',
                "out": '''3
DIV
UL
DIV''',
                "files": dict(_BOX),
            }),

            ('h', 'firstChild, lastChild va DOM-kolleksiyalar'),
            ('p', "**`firstChild`/`lastChild`** — birinchı/oxirgı bola; **`hasChildNodes()`** — bola bor-yo'qlıgı. `childNodes` — **massiv emas**, balkı **kolleksiya** (iteratsiya qilinadi, lekin massiv metodları yo'q). Massiv kerak bo'lsa — **`Array.from`**."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = "<p>1</p><p>2</p>";

console.log(box.childNodes[0] === box.firstChild);                       // true
console.log(box.childNodes[box.childNodes.length - 1] === box.lastChild); // true
console.log(box.hasChildNodes());        // true

console.log(box.childNodes.filter);      // undefined — massiv emas
console.log(typeof Array.from(box.childNodes).filter);   // function''',
                "out": '''true
true
true
undefined
function''',
                "files": dict(_BOX),
            }),

            ('h', 'Kolleksiyalar faqat o\'qιsh uchun va jonlı'),
            ('p', "DOM-kolleksiyalar **faqat o'qιsh uchun** (`childNodes[i] = ...` ishlamaydi) va **jonlı** — DOM o'zgarsa, saqlab qo'yilgan kolleksiya ham **avtomatik** yangilanadı. `for..in` **ishlatmang** (ortiqcha xossalar chiqadı) — `for..of` ishlating."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = "<li>1</li><li>2</li>";

let kids = box.childNodes;   // havolani saqlaymiz
console.log(kids.length);    // 2

let li = document.createElement("li");
li.textContent = "3";
box.append(li);

console.log(kids.length);    // 3 — kolleksiya jonli, o'zi yangilandi

kids[0] = "boshqa";          // faqat o'qish — hech narsa qilmaydi
console.log(kids[0].textContent);   // 1''',
                "out": '''2
3
1''',
                "files": dict(_BOX),
            }),

            ('h', 'Qo\'shnilar va ota'),
            ('p', "**`parentNode`** — ota; **`nextSibling`/`previousSibling`** — keyingı/oldingı qo'shnı (bitta otali tugunlar). Diqqat: qo'shnilar **matn tugunı** ham bo'lιshi mumkın (bo'shliq bo'lsa)."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = "<span>a</span><b>b</b><i>c</i>";   // bo'shliqsiz

let b = box.querySelector("b");
console.log(b.parentNode === box);        // true
console.log(b.previousSibling.nodeName);  // SPAN
console.log(b.nextSibling.nodeName);      // I''',
                "out": '''true
SPAN
I''',
                "files": dict(_BOX),
            }),

            ('h', 'Faqat elementlar bo\'yicha navigatsiya'),
            ('p', "Matn/izoh tugunlarını **o'tkazıb**, faqat element-tugunlar bilan ishlash uchun: **`parentElement`**, **`children`**, **`firstElementChild`/`lastElementChild`**, **`nextElementSibling`/`previousElementSibling`**."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = "\\n<span>a</span>\\n<b>b</b>\\n";   // atrofda bo'shliq (matn tugunlari)

let b = box.querySelector("b");
console.log(b.previousSibling.nodeName);         // #text — bo'shliq
console.log(b.previousElementSibling.nodeName);  // SPAN — faqat element
console.log(box.children.length);                // 2 — faqat elementlar
console.log(box.firstElementChild.nodeName);     // SPAN''',
                "out": '''#text
SPAN
2
SPAN''',
                "files": dict(_BOX),
            }),
            ('tip', "`document.documentElement`ning **`parentNode`** — `document` (nodeType 9), lekin **`parentElement`** — **`null`** (chunkı `document` element emas)."),
            ("code", {
                "code": '''console.log(document.documentElement.parentNode === document);   // true
console.log(document.documentElement.parentElement);             // null''',
                "out": '''true
null''',
                "files": {"index.html": ""},
            }),

            ('h', 'Jadvallar: rows / cells'),
            ('p', "Jadvallarda qulay navigatsiya xossaları bor: **`table.rows`**, **`tr.cells`**, **`table.tBodies`**, **`tr.rowIndex`**, **`td.cellIndex`**."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = "<table><tr><td>bir</td><td>ikki</td></tr>" +
                "<tr><td>uch</td><td>tort</td></tr></table>";

let table = box.querySelector("table");
console.log(table.rows[0].cells[1].innerHTML);   // ikki
console.log(table.tBodies.length);                // 1 — brauzer qo'shgan tbody
console.log(table.rows[1].rowIndex);              // 1
console.log(table.rows[1].cells[0].cellIndex);    // 0
console.log(table.rows.length);                   // 2''',
                "out": '''ikki
1
1
0
2''',
                "files": dict(_BOX),
            }),

            ('summary', [
                "Yuqorı: **`document.documentElement`** (`<html>`), **`body`**, **`head`**; DOM'da `null` = yo'q.",
                "Barcha tugunlar: **`childNodes`**, **`firstChild`/`lastChild`**, **`parentNode`**, **`next/previousSibling`**.",
                "Faqat elementlar: **`children`**, **`firstElementChild`**, **`next/previousElementSibling`**, **`parentElement`**.",
                "DOM-kolleksiyalar **jonlı** va **faqat o'qιsh**; massiv emas — `for..of` yoki `Array.from`.",
                "Jadvallar: **`rows`**, **`cells`**, **`tBodies`**, **`rowIndex`**, **`cellIndex`**.",
            ]),
        ],
        "exercises": [
            ("`<html>` tugunı (document xossası)?", ['document.documentElement', 'documentElement']),
            ("Barcha bolalar kolleksiyası?", ['childNodes']),
            ("Faqat element bolalar kolleksiyası?", ['children']),
            ("Keyingı qo'shnı (element)?", ['nextElementSibling']),
            ("Massivga aylantirιsh?", ['Array.from', 'Array.from()']),
        ],
        "quiz": [
            ("`childNodes` nimanı o'z ichiga oladı?", ['Barcha tugunlar (matn ham)', 'Faqat element', 'Faqat matn', 'Hech'], "children — faqat element."),
            ("`childNodes` massivmı?", ['Yo\'q (kolleksiya)', 'Ha', 'Ba\'zan', 'Faqat o\'qishda'], "Massiv metodları yo'q."),
            ("DOM-kolleksiya jonlımı?", ['Ha', 'Yo\'q', 'Faqat children', 'Ba\'zan'], "DOM o'zgarsa yangilanadı."),
            ("Kolleksiyanı qanday aylanamız?", ['for..of', 'for..in', 'Ikkalası', 'Hech'], "for..in — ortiqcha xossalar."),
            ("Bo'shliq qo'shnı qaysı tugun?", ['Matn (#text)', 'Element', 'Izoh', 'Yo\'q'], "nextElementSibling o'tkazadı."),
            ("`document.body` null bo'lıshi?", ['Ha (head\'dagi skript)', 'Yo\'q', 'Doim', 'Xato'], "Hali o'qilmagan."),
            ("`documentElement.parentElement`?", ['null', 'document', 'HTML', 'BODY'], "document element emas."),
            ("Jadval qatorları?", ['table.rows', 'table.cells', 'table.tr', 'table.rowIndex'], "tr.cells — kataklar."),
        ],
    },
]

HOMEWORK = [
    "1) Bir konteyner yasab, `childNodes` va `children` uzunliklarını (bo'shliqlı HTML bilan) solishtiring.",
    "2) `nextSibling` va `nextElementSibling` farqını bo'shliqlı tuzilmada ko'ring.",
    "3) Kichik jadval yasab, `table.rows[i].cells[j].innerHTML` bilan katakka yeting.",
]

EXTRA = [
    ("`firstChild` nima?", ['Birinchı bola (matn ham)', 'Birinchı element', 'Ota', 'Oxirgı'], "firstElementChild — element."),
    ("`hasChildNodes()` nima qaytaradı?", ['true/false', 'Son', 'Massiv', 'Tugun'], "Bola bor-yo'qlıgı."),
    ("`children` ga yangı element qo'shsak?", ['Jonlı — avtomatik ko\'rinadı', 'Yo\'q', 'Xato', 'Qayta o\'qιsh kerak'], "Kolleksiya jonlı."),
    ("`parentNode` va `parentElement` farqı?", ['Yuqorı darajada farq (document)', 'Yo\'q', 'Tezlik', 'Nom'], "parentElement null bo'lιshi mumkın."),
    ("`table.tBodies.length` oddiy jadvalda?", ['1', '0', '2', 'undefined'], "Brauzer tbody qo'shadı."),
]
