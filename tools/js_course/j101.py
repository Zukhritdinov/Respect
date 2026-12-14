"""101-mavzu: Hujjatni o'zgartirish (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 101,
    "group": "Brauzer",
    "title": "Hujjatni o'zgartirish",
    "emoji": "➕",
    "description": "DOM ni o'zgartirish — jonli sahifalar kaliti: createElement, append/prepend/before/after/replaceWith, insertAdjacentHTML, o'chirish, ko'chirish, cloneNode, DocumentFragment, eski metodlar va document.write.",
}

_BOX = {"index.html": '<div id="box"></div>'}

LESSONS = [
    {
        "id": "101.1",
        "title": "Hujjatni o'zgartirish",
        "body": [
            ('h', 'Element yaratish va qo\'yish'),
            ('p', "Tugun yaratιsh: **`document.createElement(tag)`** (element) va **`document.createTextNode(text)`** (matn). Yaratilgan element hali **sahifada emas** — uni qayergadir qo'yιsh kerak, masalan **`append`** bilan."),
            ("code", {
                "code": '''let box = document.getElementById("box");

let div = document.createElement("div");
div.className = "alert";
div.innerHTML = "<strong>Salom!</strong> Muhim xabar.";
box.append(div);                               // sahifaga qo'yildi

console.log(box.firstElementChild.className);        // alert
console.log(box.querySelector("strong").textContent); // Salom!

let textNode = document.createTextNode("Mana men");
box.append(textNode);
console.log(box.lastChild.nodeType);           // 3 — matn tuguni''',
                "out": '''alert
Salom!
3''',
                "files": dict(_BOX),
            }),

            ('h', 'append, prepend, before, after, replaceWith'),
            ('p', "Qo'yιsh metodları: **`append`** (oxirıga), **`prepend`** (boshıga), **`before`** (oldın), **`after`** (keyın), **`replaceWith`** (almashtiradı). Hamması tugun **va** satr qabul qiladı."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<ol id="ol"><li>0</li><li>1</li><li>2</li></ol>';
let ol = box.querySelector("#ol");

ol.before("before");   // <ol> dan oldin
ol.after("after");     // <ol> dan keyin

let liFirst = document.createElement("li"); liFirst.textContent = "prepend";
ol.prepend(liFirst);   // <ol> boshiga

let liLast = document.createElement("li"); liLast.textContent = "append";
ol.append(liLast);     // <ol> oxiriga

console.log(box.firstChild.nodeValue);           // before
console.log(ol.firstElementChild.textContent);   // prepend
console.log(ol.lastElementChild.textContent);    // append
console.log(box.lastChild.nodeValue);            // after''',
                "out": '''before
prepend
append
after''',
                "files": dict(_BOX),
            }),

            ('h', 'Satrlar matn sifatıda qo\'yiladi'),
            ('p', "Bu metodlarda **satrlar matn sifatıda** (xavfsız, `textContent` kabı) qo'yiladi — teglar **talqin qilinmaydi**."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div id="d"></div>';
let d = box.querySelector("#d");

d.before("<p>Salom</p>", document.createElement("hr"));

console.log(box.innerHTML);
// <p> teg matn sifatida (xavfsiz), <hr> esa haqiqiy element''',
                "out": '''&lt;p&gt;Salom&lt;/p&gt;<hr><div id="d"></div>''',
                "files": dict(_BOX),
            }),

            ('h', 'insertAdjacentHTML'),
            ('p', "HTML'nı aynan **HTML sifatıda** qo'yιsh uchun: **`elem.insertAdjacentHTML(where, html)`**. `where`: **`beforebegin`** (elem'dan oldın), **`afterbegin`** (boshıga), **`beforeend`** (oxirıga), **`afterend`** (keyın). Akaları: `insertAdjacentText`, `insertAdjacentElement`."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div id="d"></div>';
let d = box.querySelector("#d");

d.insertAdjacentHTML("beforebegin", "<p>Salom</p>");   // oldin
d.insertAdjacentHTML("afterend", "<p>Xayr</p>");       // keyin

console.log(box.innerHTML);''',
                "out": '''<p>Salom</p><div id="d"></div><p>Xayr</p>''',
                "files": dict(_BOX),
            }),

            ('h', 'Tugunlarnı o\'chirιsh'),
            ('p', "**`node.remove()`** — tugunnı o'chiradı."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div id="a">A</div><div id="b">B</div>';

box.querySelector("#a").remove();

console.log(box.children.length);        // 1
console.log(box.firstElementChild.id);   // b''',
                "out": '''1
b''',
                "files": dict(_BOX),
            }),

            ('h', 'Elementnı ko\'chirιsh'),
            ('p', "Elementnı boshqa joyga ko'chirιsh uchun eski joyidan **o'chirιsh shart emas** — barcha qo'yιsh metodları tugunnı eski joyidan **avtomatik oladı**."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div id="first">Birinchi</div><div id="second">Ikkinchi</div>';
let first = box.querySelector("#first");
let second = box.querySelector("#second");

second.after(first);   // first ko'chdi (nusxa emas)

console.log(box.children[0].id);   // second
console.log(box.children[1].id);   // first
console.log(box.children.length);  // 2 — ko'chdi, ko'paymadi''',
                "out": '''second
first
2''',
                "files": dict(_BOX),
            }),

            ('h', 'Tugunlarnı klonlash: cloneNode'),
            ('p', "**`elem.cloneNode(true)`** — **chuqur** klon (barcha atribut va bolalar bilan). **`cloneNode(false)`** — sayoz (bolalarsız)."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<div id="d"><strong>Salom!</strong></div>';
let d = box.querySelector("#d");

let d2 = d.cloneNode(true);                       // chuqur klon
d2.querySelector("strong").textContent = "Xayr!"; // klonni o'zgartirish
d.after(d2);

console.log(box.children.length);                       // 2
console.log(d.querySelector("strong").textContent);     // Salom! — asl o'zgarmadi
console.log(d2.querySelector("strong").textContent);    // Xayr!

let shallow = d.cloneNode(false);                 // sayoz klon
console.log(shallow.children.length);             // 0''',
                "out": '''2
Salom!
Xayr!
0''',
                "files": dict(_BOX),
            }),

            ('h', 'DocumentFragment'),
            ('p', "**`DocumentFragment`** — tugunlar ro'yxatını o'rab uzatιsh uchun maxsus tugun. Qo'yilganda u **yo'qoladı**, o'rnıga tarkibı qo'yiladi."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<ul id="ul"></ul>';
let ul = box.querySelector("#ul");

function getListContent() {
  let fragment = new DocumentFragment();
  for (let i = 1; i <= 3; i++) {
    let li = document.createElement("li");
    li.append(String(i));
    fragment.append(li);
  }
  return fragment;
}

ul.append(getListContent());   // fragment yo'qoladi, <li>lar qoladi

console.log(ul.children.length);   // 3
console.log(ul.innerHTML);         // <li>1</li><li>2</li><li>3</li>''',
                "out": '''3
<li>1</li><li>2</li><li>3</li>''',
                "files": dict(_BOX),
            }),

            ('idea', "**`DocumentFragment`** kam ishlatiladi — ko'pincha **massiv + spread** (`ul.append(...arr)`) soddaroq va tushunarlıroq."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<ul id="ul"></ul>';
let ul = box.querySelector("#ul");

function getListContent() {
  let result = [];
  for (let i = 1; i <= 3; i++) {
    let li = document.createElement("li");
    li.append(String(i));
    result.push(li);
  }
  return result;
}

ul.append(...getListContent());   // spread — fragment shart emas
console.log(ul.children.length);   // 3''',
                "out": "3",
                "files": dict(_BOX),
            }),

            ('h', 'Eskirgan metodlar'),
            ('p', "Eski metodlar (hali ishlaydı, lekin yuqoridagılar qulayroq): **`appendChild`**, **`insertBefore`**, **`removeChild`**, **`replaceChild`**."),
            ("code", {
                "code": '''let box = document.getElementById("box");
box.innerHTML = '<ol id="list"><li>0</li><li>1</li><li>2</li></ol>';
let list = box.querySelector("#list");

let a = document.createElement("li"); a.textContent = "oxiri";
list.appendChild(a);                               // oxiriga

let b = document.createElement("li"); b.textContent = "insertBefore";
list.insertBefore(b, list.children[1]);            // 2-chidan oldin

list.removeChild(list.firstElementChild);          // birinchini o'chir

let c = document.createElement("li"); c.textContent = "replaceChild";
list.replaceChild(c, list.lastElementChild);       // oxirgisini almashtir

console.log([...list.children].map(li => li.textContent).join(","));''',
                "out": "insertBefore,1,2,replaceChild",
                "files": dict(_BOX),
            }),

            ('warn', "**`document.write(html)`** — juda eski usul. Faqat sahifa **yuklanayotganda** HTML qo'shادı. Yuklangandan **keyın** chaqirilsa, butun hujjatnı **o'chirıb tashlaydı**! Zamonaviy kodda ishlatilmaydi."),

            ('summary', [
                "Yaratιsh: **`createElement`** / **`createTextNode`**; qo'yιsh: **`append`/`prepend`/`before`/`after`/`replaceWith`** (tugun yoki satr).",
                "**Satrlar matn sifatıda** qo'yiladi (xavfsız); HTML sifatıda — **`insertAdjacentHTML`**.",
                "**`remove()`** — o'chiradı; qo'yιsh metodları elementnı **ko'chiradı** (o'chirιsh shart emas).",
                "**`cloneNode(true)`** — chuqur, **`cloneNode(false)`** — sayoz klon; **`DocumentFragment`** yoki massiv+spread — ko'plab tugun.",
                "Eski: `appendChild`/`insertBefore`/`removeChild`/`replaceChild`; **`document.write`** — eskirgan, ishlatma.",
            ]),
        ],
        "exercises": [
            ("Yangi element yaratadı?", ['document.createElement', 'createElement']),
            ("Oxirıga qo'shadı?", ['append']),
            ("Boshıga qo'yadı?", ['prepend']),
            ("HTML sifatıda qo'yadı?", ['insertAdjacentHTML']),
            ("Tugunnı o'chiradı?", ['remove', 'node.remove()']),
            ("Chuqur klon?", ['cloneNode(true)', 'cloneNode']),
        ],
        "quiz": [
            ("`append` satrnı qanday qo'yadı?", ['Matn sifatıda', 'HTML sifatıda', 'Xato', 'Teglar bilan'], "Xavfsız."),
            ("HTML'nı HTML sifatıda qo'yιsh?", ['insertAdjacentHTML', 'append', 'before', 'textContent'], "innerHTML ham."),
            ("`second.after(first)` — first?", ['Ko\'chadı', 'Nusxalanadı', 'Xato', 'O\'chadı'], "Avtomatik oladı."),
            ("`cloneNode(false)`?", ['Sayoz (bolasız)', 'Chuqur', 'Xato', 'null'], "Faqat o'zı."),
            ("`DocumentFragment` qo'yilsa?", ['Yo\'qoladı, tarkibı qoladı', 'Qoladı', 'Xato', 'Nusxalanadı'], "O'ram."),
            ("`beforeend` qayerga?", ['Elem oxirıga', 'Boshıga', 'Oldın', 'Keyın'], "insertAdjacentHTML."),
            ("`document.write` yuklangach?", ['Hammasını o\'chiradı', 'Qo\'shadı', 'Xato', 'Hech'], "Eskirgan."),
            ("Eski o'chirιsh metodı?", ['removeChild', 'remove', 'delete', 'clear'], "Yangisı — remove."),
        ],
    },
]

HOMEWORK = [
    "1) `createElement` bilan element yaratıb, `append`/`before`/`after` bilan joylang.",
    "2) Bir elementnı `cloneNode(true)` bilan klonlab, klonnı o'zgartiring.",
    "3) Ro'yxatnı massiv+`append(...arr)` bilan to'ldiring.",
]

EXTRA = [
    ("`createTextNode`?", ['Matn tugunı yaratadı', 'Element', 'Atribut', 'null'], "nodeType 3."),
    ("`replaceWith`?", ['Node\'nı almashtiradı', 'O\'chiradı', 'Qo\'shadı', 'Klonlaydı'], "Satr/tugun."),
    ("`afterbegin` vs `beforeend`?", ['Boshi / oxiri', 'Oldin / keyin', 'Bir xil', 'Xato'], "Elem ichida."),
    ("Nega qo'yιsh metodları ko'chiradı?", ['Tugun bir joyda bo\'ladı', 'Tezlik', 'Xato', 'Xavfsizlık'], "DOM'da bitta joy."),
    ("`append` vs `appendChild` farqı?", ['append satr/ko\'p qabul qiladı', 'Yo\'q', 'appendChild yangi', 'Xato'], "Yangisı qulayroq."),
]
