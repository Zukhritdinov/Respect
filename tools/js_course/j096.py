"""96-mavzu: DOM daraxti (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 96,
    "group": "Brauzer",
    "title": "DOM daraxti",
    "emoji": "🌳",
    "description": "HTML hujjati brauzerda tugunlar daraxtiga aylanadi: teglar — element-tugunlar, matn — matn tugunlari, bo'shliqlar va izohlar ham. Avtotuzatish, <tbody>, tugun turlari.",
}

_BOX = {"index.html": '<div id="box"></div>'}

LESSONS = [
    {
        "id": "96.1",
        "title": "DOM daraxti",
        "body": [
            ('h', 'DOM nima'),
            ('p', "**DOM** (Document Object Model) — HTML hujjatını **tugunlar daraxtı** ko'rinishida ifodalaydı: har bir teg — **obyekt** (element-tugun), ichma-ich teglar — **bolalar**, teg ichidagı matn — ham obyekt. Hammasıga JavaScript orqalı kirιsh mumkın. Kirish nuqtası — **`document`**."),
            ("code", {
                "code": '''console.log(document.body.tagName);                    // BODY
console.log(document.body.querySelector("p").tagName); // P — ichkaridagi element
console.log(document.querySelector("p").textContent);  // Matn''',
                "out": '''BODY
P
Matn''',
                "files": {"index.html": "<p>Matn</p>"},
            }),

            ('h', 'Element va matn tugunları (nodeType)'),
            ('p', "Teglar — **element-tugunlar** (`nodeType === 1`), matn — **matn tugunları** (`#text`, `nodeType === 3`). Matn tuguni avlodsız — har doim eng quyı darajada."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = "<b>qalin</b> matn";

for (let node of box.childNodes) {
  console.log(node.nodeType + " " + node.nodeName);
}
// 1 = element, 3 = matn''',
                "out": '''1 B
3 #text''',
                "files": dict(_BOX),
            }),

            ('h', 'Bo\'shliqlar ham matn tugunı'),
            ('p', "**Bo'sh joylar va qator ko'chishları** ham to'laqon belgilar — ular **matn tugunlarını** hosil qiladı va DOM daraxtıning qismı bo'ladı."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = "\\n  <span>a</span>\\n  <span>b</span>\\n";

console.log(box.childNodes.length);   // 5: matn, span, matn, span, matn
console.log([...box.childNodes].map((n) => n.nodeType).join(","));   // 3,1,3,1,3''',
                "out": '''5
3,1,3,1,3''',
                "files": dict(_BOX),
            }),

            ('h', 'Avtotuzatιsh'),
            ('p', "Brauzer **noto'g'rı** HTML'nı DOM qurishda **avtomatik tuzatadı**: yopilmagan teglarnı yopadı, yetishmagan qismlarnı tiklaydı."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = "<p>Salom<li>Ona<li>va<li>Ota";   // teglar yopilmagan

console.log([...box.children].map((e) => e.tagName).join(","));   // P,LI,LI,LI
console.log(box.querySelectorAll("li").length);                   // 3''',
                "out": '''P,LI,LI,LI
3''',
                "files": dict(_BOX),
            }),

            ('h', 'Jadvallar har doim <tbody> ga ega'),
            ('p', "Muhim maxsus holat: DOM standartıga ko'ra jadvalda **`<tbody>`** bo'lιshi kerak. HTML'da uni yozmasa ham, brauzer DOM'ga **o'zı qo'shadı**."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = "<table><tr><td>1</td></tr></table>";   // tbody yo'q

let table = box.querySelector("table");
console.log(table.firstElementChild.tagName);         // TBODY — o'zi paydo bo'ldi
console.log(table.querySelector("tbody") !== null);   // true
console.log(table.innerHTML);                          // <tbody>...''',
                "out": '''TBODY
true
<tbody><tr><td>1</td></tr></tbody>''',
                "files": dict(_BOX),
            }),

            ('h', 'Tugunlarning boshqa turları (izoh)'),
            ('p', "HTML'dagi **hamma narsa** DOM'da bo'ladı — **izohlar** ham (`#comment`, `nodeType === 8`). Ular vizual ko'rinishga ta'sir qilmasa ham, JS uchun DOM'da o'qiladi."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = "<ol><li>bir</li><!-- izoh --><li>ikki</li></ol>";

let ol = box.querySelector("ol");
for (let node of ol.childNodes) {
  let name = node.nodeType === 1 ? node.tagName
           : node.nodeType === 3 ? "#text"
           : "#comment";
  console.log(name);
}''',
                "out": '''LI
#comment
LI''',
                "files": dict(_BOX),
            }),

            ('h', '4 asosiy tugun turı'),
            ('p', "Tugunlarning **12** turı bor, amalda asosan **4 tası**: **`document`** (nodeType 9, kirish nuqtası), **element** (1), **matn** (3), **izoh** (8)."),
            ("code", {
                "code": '''console.log(document.nodeType);                  // 9 — document
console.log(document.documentElement.tagName);   // HTML — ildiz element
console.log(document.body.nodeType);             // 1 — element
console.log(document.createTextNode("x").nodeType);  // 3 — matn
console.log(document.createComment("y").nodeType);   // 8 — izoh''',
                "out": '''9
HTML
1
3
8''',
                "files": dict(_BOX),
            }),

            ('summary', [
                "**DOM** — HTML'ning tugunlar daraxtı; kirish nuqtası **`document`**.",
                "**element-tugun** (nodeType 1), **matn** (`#text`, 3) — bo'shliq/qator ko'chishı ham matn tugunı.",
                "Brauzer noto'g'rı HTML'nı **avtotuzatadı**; jadvalga **`<tbody>`** o'zı qo'shiladi.",
                "HTML'dagi **hamma narsa** DOM'da — **izohlar** (`#comment`, 8) ham.",
                "Amaliy 4 tur: **`document`** (9), **element** (1), **matn** (3), **izoh** (8).",
            ]),
        ],
        "exercises": [
            ("Hujjatga kirish nuqtası (tugun)?", ['document']),
            ("Element-tugun nodeType'ı?", ['1']),
            ("Matn tugunı nodeType'ı?", ['3']),
            ("Izoh tugunı nodeType'ı?", ['8']),
            ("Jadvalga brauzer o'zı qo'shadıgan teg?", ['tbody', '<tbody>', 'TBODY']),
        ],
        "quiz": [
            ("Bo'sh joy DOM'da nima?", ['Matn tugunı', 'E\'tiborsız', 'Element', 'Izoh'], "To'laqon belgı."),
            ("`nodeType === 1`?", ['Element', 'Matn', 'Izoh', 'Document'], "Teg."),
            ("`nodeType === 3`?", ['Matn (#text)', 'Element', 'Izoh', 'Document'], "Matn tugunı."),
            ("Yopilmagan teglarnı brauzer?", ['O\'zı yopadı (avtotuzatιsh)', 'Xato', 'Tashlaydı', 'Hech'], "DOM normal."),
            ("`<table><tr>` DOM'da?", ['tbody o\'zı qo\'shiladi', 'Xato', 'tr to\'g\'ridan', 'Bo\'sh'], "Standart talabı."),
            ("Izohlar DOM'da?", ['Bor (#comment)', 'Yo\'q', 'Faqat JS', 'O\'chadı'], "Hamma narsa DOM'da."),
            ("`document` nodeType'ı?", ['9', '1', '3', '8'], "Hujjat tugunı."),
            ("Matn tugunıning avlodı?", ['Bo\'lmaydi', 'Bo\'ladı', 'Faqat matn', 'Element'], "Eng quyı darajada."),
        ],
    },
]

HOMEWORK = [
    "1) Bir elementnıng `childNodes` larını aylanıb, har birining `nodeType` va `nodeName` ini chiqaring.",
    "2) `innerHTML`ga bo'shliqlı HTML berıb, nechta matn tugunı hosil bo'lishını sanang.",
    "3) `<table>` ni `<tbody>`sız yozıb, DOM'da `tbody` paydo bo'lishını tekshiring.",
]

EXTRA = [
    ("Teg ichidagı matn DOM'da?", ['Matn tugunı (obyekt)', 'Element', 'Atribut', 'Yo\'q'], "#text."),
    ("`<head>` dan oldingı bo'shliq?", ['E\'tiborga olinmaydi', 'Matn tugunı', 'Xato', 'Element'], "Tarixiy istisno."),
    ("`</body>` dan keyin matn?", ['body oxirıga ko\'chadı', 'O\'chadı', 'Xato', 'head\'ga'], "Avtotuzatιsh."),
    ("`<!DOCTYPE>` DOM'da?", ['Ha (tugun)', 'Yo\'q', 'Faqat element', 'Izoh'], "html dan oldin."),
    ("Jami nechta tugun turı?", ['12', '4', '3', '8'], "Amalda 4 tası."),
]
