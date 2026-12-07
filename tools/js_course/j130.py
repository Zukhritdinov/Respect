"""130-mavzu: Custom elements.

STYLE = 2. Manbalar: HTML Standard (Custom elements); MDN. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 130,
    "group": "Veb-komponentlar",
    "title": "Custom elements",
    "emoji": "🧩",
    "description": "O'z HTML tegingiz: klass, connectedCallback, kuzatiladigan atributlar, xossa va atribut mosligi, tozalash."
}

LESSONS = [
    {
        "id": "130.1",
        "title": "O'z tegimiz",
        "body": [
            ('p', "Bir xil bo'lakni (baho yulduzchalari, hisoblagich) har joyda qayta yozmaslik uchun **o'z HTML tegingizni** yaratishingiz mumkin. Uni istalgan joyda — React, Vue yoki oddiy sahifada — ishlatsa bo'ladi."),
            ('life', "Lego qutisidan tashqari o'z g'ishtingizni yasaysiz. Keyin u boshqa g'ishtlar bilan bir xil ulanadi."),
            ("code", {
                "files": {'index.html': '''<salom-teg ism="Ali"></salom-teg>'''},
                "code": '''class SalomTeg extends HTMLElement {
  connectedCallback() {
    this.textContent = `Salom, ${this.getAttribute("ism") ?? "mehmon"}!`;
    console.log("qo'shildi:", this.textContent);
  }

  disconnectedCallback() {
    console.log("olib tashlandi");
  }
}
customElements.define("salom-teg", SalomTeg);

const el = document.querySelector("salom-teg");
console.log(el instanceof SalomTeg);
document.body.append(document.createElement("salom-teg"));
el.remove();''',
                "out": '''qo'shildi: Salom, Ali!
true
qo'shildi: Salom, mehmon!
olib tashlandi''',
                "lines": [(2, "Element hujjatga **qo'shilganda**. `constructor` da emas — u paytda atribut va bolalar hali bo'lmasligi mumkin."), (7, "Olib tashlanganda: taymer va ishlovchilarni shu yerda to'xtating."), (11, "Nomda **tire (-)** bo'lishi shart: kelajakdagi standart teglar bilan to'qnashmaydi."), (13, 'HTML\'da oldindan turgan teg e\'lon qilingan zahoti "jonlandi".')],
            }),
            ('h', 'Atribut va xossa'),
            ("code", {
                "files": {'index.html': '''<hisob-teg qiymat="5"></hisob-teg>'''},
                "code": '''class HisobTeg extends HTMLElement {
  static observedAttributes = ["qiymat"];

  get qiymat() {
    return Number(this.getAttribute("qiymat") ?? 0);
  }
  set qiymat(v) {
    this.setAttribute("qiymat", v);
  }

  connectedCallback() {
    this.innerHTML = "<button>-</button> <b></b> <button>+</button>";
    const [kam, kop] = this.querySelectorAll("button");
    kam.onclick = () => this.#ozgart(-1);
    kop.onclick = () => this.#ozgart(+1);
    this.#chiz();
  }

  attributeChangedCallback(nom, eski, yangi) {
    if (eski !== yangi) this.#chiz();
  }

  #ozgart(n) {
    this.qiymat += n;
    this.dispatchEvent(new CustomEvent("ozgardi", { detail: this.qiymat, bubbles: true }));
  }
  #chiz() {
    const b = this.querySelector("b");
    if (b) b.textContent = this.qiymat;
  }
}
customElements.define("hisob-teg", HisobTeg);

const h = document.querySelector("hisob-teg");
document.addEventListener("ozgardi", (e) => console.log("ozgardi:", e.detail));
h.lastElementChild.click();
h.qiymat = 10;
console.log(h.getAttribute("qiymat"), h.querySelector("b").textContent);''',
                "out": '''ozgardi: 6
10 10''',
                "lines": [(2, "Faqat shu ro'yxatdagi atributlar o'zgarishi kuzatiladi."), (4, "Xossa atributni **o'qiydi va yozadi** — haqiqat bitta joyda. Atribut doim satr, shuning uchun `Number`."), (19, "`setAttribute` qilinsa yoki HTML'da o'zgarsa, brauzer chaqiradi."), (25, "Tashqi dunyoga — o'z hodisamiz (110). Koddan `h.qiymat = 10` qilinganda hodisa yo'q: `input` elementidagidek."), (29, "`attributeChangedCallback` **qo'shilishdan oldin** ham chaqiriladi — unda `<b>` hali yo'q.")],
            }),
            ('h', 'Tozalash: taymer qolib ketmasin'),
            ("code", {
                "files": {'index.html': ''''''},
                "code": '''class SoatTeg extends HTMLElement {
  static faol = 0;
  #boshqaruv;

  connectedCallback() {
    this.#boshqaruv = new AbortController();
    const { signal } = this.#boshqaruv;
    const t = setInterval(() => (this.textContent = new Date().toLocaleTimeString()), 1000);
    signal.addEventListener("abort", () => clearInterval(t));
    document.addEventListener("keydown", () => {}, { signal });
    SoatTeg.faol++;
  }

  disconnectedCallback() {
    this.#boshqaruv.abort();
    SoatTeg.faol--;
  }
}
customElements.define("soat-teg", SoatTeg);

const s = document.createElement("soat-teg");
document.body.append(s);
document.body.prepend(s);
console.log("ko'chirildi:", SoatTeg.faol);
s.remove();
console.log("o'chirildi:", SoatTeg.faol);''',
                "out": '''ko'chirildi: 1
o'chirildi: 0''',
                "lines": [(6, "Hamma narsani bitta signalga bog'laymiz (106)."), (15, "Bitta `abort` — taymer ham, hujjatdagi ishlovchi ham to'xtadi. Busiz element o'chsa-da, taymer **abadiy** ishlardi."), (23, "Ko'chirish = olib tashlash + qo'shish: ikkala callback ham chaqirildi, hisob to'g'ri qoldi.")],
            }),
            ('summary', ['`class X extends HTMLElement` + `customElements.define("tire-li", X)`.', '`connectedCallback` — tayyorlash, `disconnectedCallback` — tozalash.', '`observedAttributes` + `attributeChangedCallback`.', 'Xossa atribut ustida; tashqariga — CustomEvent.']),
        ],
        "exercises": [("Tegni ro'yxatdan o'tkazish: `customElements.____`", ['define', 'define()']), ("Element hujjatga qo'shilganda chaqiriladigan metod?", ['connectedCallback', 'connectedCallback()']), ("Kuzatiladigan atributlar ro'yxati xossasi?", ['observedAttributes'])],
        "quiz": [('Nomda nima shart?', ['Tire', 'Katta harf', 'Raqam', 'x- bilan boshlanish'], "Standart bilan to'qnashmaydi."), ("Nega constructor'da HTML yozilmaydi?", ["Atribut/bolalar bo'lmasligi mumkin", 'Sekin', "Taqiqlangan so'z", "this yo'q"], 'connectedCallback.'), ('Atribut turi?', ['Satr', 'Son', 'Istalgan', 'JSON'], 'Doim.'), ("Ko'chirishda?", ['disconnected + connected', 'Hech narsa', 'Faqat connected', 'constructor'], 'Ikkalasi.'), ("Taymerni qayerda to'xtatish?", ['disconnectedCallback', 'constructor', 'define', 'CSS'], 'Tozalash.'), ('Tashqariga xabar?', ['CustomEvent', 'alert', 'return', "global o'zgaruvchi"], '110.')],
    },
]

HOMEWORK = ['1) `<baho-teg qiymat="3" eng="5">`: bosiladigan yulduzchalar, klaviaturadan ham, hodisa bilan.', '2) `<vaqt-teg datetime="...">`: "5 daqiqa oldin" (Intl.RelativeTimeFormat), o\'zi yangilansin.', "3) `<tab-lar>`: ichidagi bo'limlardan tab yasasin, ARIA rollari bilan."]

EXTRA = [('Asos klass?', ['HTMLElement', 'Element', 'Object', 'Node'], 'extends.'), ('Nom namunasi?', ['baho-teg', 'baho', 'Baho', 'baho_teg'], 'Tire.'), ('Olib tashlanganda?', ['disconnectedCallback', 'remove', 'destroy', 'unload'], 'Tozalash.'), ("Atribut o'zgarishi?", ['attributeChangedCallback', 'onchange', 'input', 'observe'], "Ro'yxatdagilar."), ("React'da ishlaydimi?", ['Ha', "Yo'q", 'Faqat Vue', 'Faqat Chrome'], 'Standart.')]
