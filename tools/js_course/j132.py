"""132-mavzu: Template va slotlar.

STYLE = 2. Manbalar: HTML Standard; MDN. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 132,
    "group": "Veb-komponentlar",
    "title": "Template va slotlar",
    "emoji": "🧱",
    "description": "template elementi, importNode, slot va nomli slot, slotchange, XSS'siz kartalar ro'yxati, deklarativ soya."
}

LESSONS = [
    {
        "id": "132.1",
        "title": 'template va slot',
        "body": [
            ('p', "`<template>` — ko'rsatilmaydigan, bajarilmaydigan **tayyor qolip**. Nusxasini olib, to'ldirib, qo'yamiz — `innerHTML` ga satr yopishtirishdan xavfsizroq va tezroq."),
            ('life', "Pechene qolipi: qolipning o'zi yeyilmaydi, lekin undan istagancha bir xil pechene chiqadi."),
            ("code", {
                "files": {'index.html': '''<template>
  <li><b></b> <span></span></li>
</template>
<ul></ul>'''},
                "code": '''const qolip = document.querySelector("template");
const royxat = document.querySelector("ul");
const kitoblar = [
  { nom: "Sarob", narx: 40 },
  { nom: "<img src=x onerror=alert(1)>", narx: 0 },
];

for (const k of kitoblar) {
  const nusxa = qolip.content.cloneNode(true);
  nusxa.querySelector("b").textContent = k.nom;
  nusxa.querySelector("span").textContent = k.narx + " ming";
  royxat.append(nusxa);
}
console.log(royxat.children.length, royxat.querySelectorAll("img").length);
console.log(royxat.lastElementChild.textContent.trim());
console.log(document.querySelectorAll("li").length, qolip.content.children.length);''',
                "out": '''2 0
<img src=x onerror=alert(1)> 0 ming
2 1''',
                "lines": [(9, '`content` — qolip ichi (`DocumentFragment`). Asl nusxa turaveradi.'), (10, "`textContent` — matnni **matn** sifatida qo'yadi. Zararli `<img onerror>` bajarilmadi, shunchaki yozuv bo'lib ko'rindi (137)."), (16, "Qolip ichidagi `<li>` hujjat qidiruvida yo'q.")],
            }),
            ('h', 'Slot: tashqi mazmun ichki joyga'),
            ("code", {
                "files": {'index.html': '''<template id="karta">
  <header><slot name="sarlavha">Nomsiz</slot></header>
  <slot></slot>
  <footer><slot name="pastki">Izoh yo'q</slot></footer>
</template>

<karta-teg>
  <h3 slot="sarlavha">Sarob</h3>
  <p>Abdulla Qahhor</p>
  <p>Roman</p>
</karta-teg>'''},
                "code": '''class KartaTeg extends HTMLElement {
  constructor() {
    super();
    const qolip = document.querySelector("#karta");
    this.attachShadow({ mode: "open" }).append(qolip.content.cloneNode(true));
    this.shadowRoot.querySelector("slot:not([name])").addEventListener("slotchange", (e) => {
      console.log("mazmun:", e.target.assignedElements().map((x) => x.textContent));
    });
  }
}
customElements.define("karta-teg", KartaTeg);

const k = document.querySelector("karta-teg");
const nomli = k.shadowRoot.querySelector('slot[name="sarlavha"]');
console.log(nomli.assignedElements()[0].textContent);
console.log(k.shadowRoot.querySelector('slot[name="pastki"]').assignedElements().length);
console.log(k.querySelector("h3").assignedSlot.name, k.children.length);''',
                "out": '''Sarob
0
sarlavha 3
mazmun: ["Abdulla Qahhor", "Roman"]''',
                "lines": [(6, "Nomsiz slot — `slot` atributi yo'q hamma mazmun uchun. `slotchange` — mazmun o'zgarganda."), (15, '`slot="sarlavha"` li element nomli slotga tushdi.'), (16, 'Hech narsa berilmagan slotda ichidagi **zaxira** matn ko\'rinadi: "Izoh yo\'q".'), (17, "Muhim: element o'z joyida (yorug' DOM'da) **qoladi**, faqat slot ichida **ko'rsatiladi**. Uni sahifa CSS'i bezaydi.")],
            }),
            ('tip', 'Server HTML\'ni soya bilan birga yuborishi ham mumkin: `<template shadowrootmode="open">` (deklarativ soya) — JavaScript yuklanguncha ham ko\'rinadi.'),
            ('table', [['Savol', 'Javob'], ['Qachon custom element?', "Bir nechta loyihada/frameworkda qayta ishlatiladigan bo'lak"], ['React/Vue borida kerakmi?', "Odatda o'sha framework komponenti yetadi"], ['Shadow DOM har doim kerakmi?', "Yo'q: uslub aralashishi muammo bo'lsagina"]]),
            ('summary', ['`<template>` + `content.cloneNode(true)`.', "Ma'lumotni `textContent` bilan — XSS yo'q.", '`<slot>`, `<slot name>`, zaxira mazmun, `slotchange`.', "Slotdagi element yorug' DOM'da qoladi."]),
        ],
        "exercises": [('Qolip ichini beruvchi xossa?', ['content']), ('Tashqi mazmun tushadigan ichki teg?', ['slot', '<slot>']), ('Chuqur nusxa olish: `cloneNode(____)`', ['true'])],
        "quiz": [('`template` ichidagi skript bajariladimi?', ["Yo'q", 'Ha', 'Yuklanganda', 'Faqat module'], 'Qolip.'), ('`textContent` ga HTML?', ["Matn bo'lib ko'rinadi", 'Bajariladi', 'Xato', "O'chadi"], "XSS yo'q."), ('Nomsiz slot?', ["slot atributi yo'qlarga", 'Hech kimga', 'Birinchisiga', 'Xato'], 'Qolganlari.'), ("Slot bo'sh bo'lsa?", ['Zaxira mazmun', "Bo'sh", 'Xato', 'Yashirinadi'], 'Ichidagi.'), ('Slotdagi elementni kim bezaydi?', ["Sahifa CSS'i", 'Faqat soya', 'Hech kim', 'JS'], "Yorug' DOM."), ('`slotchange`?', ["Slot mazmuni o'zgardi", "CSS o'zgardi", 'Atribut', 'Yuklandi'], 'Hodisa.')],
    },
]

HOMEWORK = ['1) `template` bilan jadval chizuvchi funksiya: 1000 qator, filtr.', '2) `<akkordeon-teg>` nomli slotlar bilan.', '3) Mini UI-kit: tugma, karta, modal, toast — bitta modul fayl, README bilan.']

EXTRA = [('Qolip tegi?', ['template', 'slot', 'shadow', 'pattern'], "Ko'rinmaydi."), ('Nusxa?', ['content.cloneNode(true)', 'copy()', 'innerHTML', 'slice'], 'Chuqur.'), ('Slot nomi qayerda beriladi?', ['slot="nom" atributida', "class'da", "id'da", "CSS'da"], 'Tashqi elementda.'), ("XSS'dan himoya?", ['textContent', 'innerHTML', 'eval', 'outerHTML'], 'Matn.'), ('Deklarativ soya?', ['shadowrootmode', 'shadow=true', 'slotmode', 'attach'], 'template atributi.')]
