"""131-mavzu: Shadow DOM.

STYLE = 2. Manbalar: DOM Standard (Shadow trees); MDN. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 131,
    "group": "Veb-komponentlar",
    "title": "Shadow DOM",
    "emoji": "🌑",
    "description": "Yopiq ichki daraxt: attachShadow, uslublarni ajratish, :host, hodisalar va composedPath, CSS o'zgaruvchilar."
}

LESSONS = [
    {
        "id": "131.1",
        "title": 'Yopiq xona',
        "body": [
            ('p', "Custom element ichidagi uslub tashqariga, tashqi uslub ichkariga **sizib** o'tishi mumkin. **Shadow DOM** — elementning o'z yopiq daraxti: id, klass va CSS aralashmaydi."),
            ('life', "Mehmonxonadagi xona: ichini xohlagancha bezaysiz, qo'shni xona o'zgarmaydi. Eshikdan (belgilangan joydan) gaplashasiz."),
            ("code", {
                "files": {'index.html': '''<style>
  p { color: rgb(0, 0, 200); text-transform: uppercase; }
</style>
<p>tashqi</p>
<xabar-teg></xabar-teg>'''},
                "code": '''class XabarTeg extends HTMLElement {
  constructor() {
    super();
    this.attachShadow({ mode: "open" }).innerHTML = `
      <style>
        p { color: rgb(200, 0, 0); }
        :host { display: block; border: 1px solid; }
      </style>
      <p>ichki</p>`;
  }
}
customElements.define("xabar-teg", XabarTeg);

const tashqi = document.querySelector("p");
const ichki = document.querySelector("xabar-teg").shadowRoot.querySelector("p");
const rang = (el) => getComputedStyle(el).color;
console.log(rang(tashqi), "|", rang(ichki));
console.log(getComputedStyle(ichki).textTransform, document.querySelectorAll("p").length);
console.log(getComputedStyle(document.querySelector("xabar-teg")).display);''',
                "out": '''rgb(0, 0, 200) | rgb(200, 0, 0)
none 1
block''',
                "lines": [(4, "Soya ildizi. `open` — tashqaridan `shadowRoot` orqali ko'rinadi, `closed` — yo'q (lekin bu xavfsizlik vositasi **emas**)."), (7, "`:host` — elementning o'zi. Standart `display: inline` — odatda `block` qilinadi."), (17, "Ichki `p` qizil, tashqi `p` ko'k: uslublar aralashmadi."), (18, "Sahifadagi `p { text-transform: uppercase }` ichkariga o'tmadi; hujjat qidiruvi ichki `<p>` ni topmadi.")],
            }),
            ('h', "Tashqaridan sozlash: CSS o'zgaruvchi va ::part"),
            ("code", {
                "files": {'index.html': '''<style>
  .yashil { --asosiy: rgb(0, 128, 0); }
  .yashil::part(tugma) { border-radius: 8px; }
</style>
<tugma-teg></tugma-teg>
<tugma-teg class="yashil"></tugma-teg>'''},
                "code": '''class TugmaTeg extends HTMLElement {
  constructor() {
    super();
    this.attachShadow({ mode: "open" }).innerHTML = `
      <style>button { background: var(--asosiy, rgb(128, 128, 128)); }</style>
      <button part="tugma">Bos</button>`;
  }
}
customElements.define("tugma-teg", TugmaTeg);

for (const t of document.querySelectorAll("tugma-teg")) {
  const s = getComputedStyle(t.shadowRoot.querySelector("button"));
  console.log(s.backgroundColor, s.borderTopLeftRadius);
}''',
                "out": '''rgb(128, 128, 128) 0px
rgb(0, 128, 0) 8px''',
                "lines": [(5, "CSS o'zgaruvchilari soya ichiga **o'tadi** — mavzu ranglari uchun ataylab qoldirilgan eshik. Ikkinchi qiymat — standart."), (6, "`part` — tashqi CSS'ga `::part(tugma)` bilan bezash ruxsati.")],
            }),
            ('h', 'Hodisalar'),
            ("code", {
                "files": {'index.html': '''<menyu-teg></menyu-teg>'''},
                "code": '''class MenyuTeg extends HTMLElement {
  constructor() {
    super();
    const r = this.attachShadow({ mode: "open" });
    r.innerHTML = "<button>ichki</button>";
    r.querySelector("button").onclick = () => {
      this.dispatchEvent(new CustomEvent("tanlandi", { bubbles: true, composed: true, detail: 1 }));
      r.querySelector("button").dispatchEvent(new CustomEvent("ichkarida", { bubbles: true }));
    };
  }
}
customElements.define("menyu-teg", MenyuTeg);

document.addEventListener("click", (e) => console.log("click target:", e.target.tagName, "| yo'l:", e.composedPath()[0].tagName));
document.addEventListener("tanlandi", (e) => console.log("tanlandi:", e.detail));
document.addEventListener("ichkarida", () => console.log("bu chiqmaydi"));
document.querySelector("menyu-teg").shadowRoot.querySelector("button").click();''',
                "out": '''tanlandi: 1
click target: MENYU-TEG | yo'l: BUTTON''',
                "lines": [(7, "`composed: true` — hodisa soya chegarasidan **o'tadi**."), (8, '`composed` siz ichkarida chiqarilgan hodisa tashqariga chiqmadi.'), (14, 'Tashqarida `target` — elementning o\'zi (ichi yashirin): "qayta yo\'naltirish". Haqiqiy yo\'l — `composedPath()` da. Brauzerning `click` kabi hodisalari `composed`.')],
            }),
            ('summary', ['`attachShadow({mode: "open"})` — yopiq daraxt, uslub aralashmaydi.', "`:host` — elementning o'zi; standart `inline`.", "Sozlash: CSS o'zgaruvchi va `::part`.", "`composed: true`; tashqarida `target` — element o'zi."]),
        ],
        "exercises": [('Soya yaratuvchi metod?', ['attachShadow', 'attachShadow()']), ("Elementning o'zini bezovchi selektor?", [':host']), ("Hodisa soyadan o'tishi uchun: `____: true`", ['composed'])],
        "quiz": [("Sahifa CSS'i soya ichiga?", ['Kirmaydi', 'Kiradi', 'Faqat klass', 'Faqat id'], 'Ajratilgan.'), ("Nima o'tadi?", ["CSS o'zgaruvchilar", 'Klasslar', 'id', 'Selektorlar'], '--asosiy.'), ('`querySelectorAll` ichki elementni?', ['Topmaydi', 'Topadi', 'Faqat open', 'Xato'], 'Yopiq daraxt.'), ('`closed` xavfsizlikmi?', ["Yo'q", 'Ha', "HTTPS'da", 'Faqat Chrome'], 'Vosita emas.'), ('Tashqarida `e.target`?', ['Custom element', 'Ichki tugma', 'document', 'null'], "Qayta yo'naltirish."), ('`::part(x)`?', ['Tashqaridan bezash', 'Ichki qidiruv', 'Hodisa', 'Slot'], 'Ruxsat.')],
    },
]

HOMEWORK = ["1) `<karta-teg>`: soya, CSS o'zgaruvchilar bilan mavzu (yorug'/qorong'u).", '2) `<modal-teg>`: fon, Escape, fokusni ushlash, `yopildi` hodisasi (composed).', '3) DevTools\'da `<video>` ning ichki soyasini ko\'ring ("Show user agent shadow DOM").']

EXTRA = [('Soya nima uchun?', ['Uslub va id ajratish', 'Tezlik', 'SEO', 'Xavfsizlik'], 'Inkapsulyatsiya.'), ('`:host` standart display?', ['inline', 'block', 'flex', 'none'], 'Custom element.'), ('`composedPath()`?', ["Haqiqiy yo'l", "CSS yo'li", 'URL', 'Ota'], 'Ichi.'), ('`shadowRoot` null?', ["closed yoki yo'q", 'Doim', 'open', 'Xato'], "Ko'rinmaydi."), ('Mavzu rangi?', ["--o'zgaruvchi", '!important', 'inline', 'id'], "O'tadi.")]
