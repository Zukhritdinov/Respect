"""57-mavzu: Strelkali funksiyalarni takrorlaymiz (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 57,
    "group": "Chuqur",
    "title": "Strelkali funksiyalarni takrorlaymiz",
    "emoji": "➡️",
    "description": "Strelkali funksiyalar — shunchaki «qisqa yozuv» emas. Ularda o'z this i yo'q, o'z arguments i yo'q va ularni new bilan chaqirib bo'lmaydi. Shu sababli ular joriy kontekstdan chiqmasdan ishlaydigan kichik kolbeklar uchun juda qulay.",
}

LESSONS = [
    {
        "id": "57.1",
        "title": "Strelkali funksiyalarni takrorlaymiz",
        "body": [
            ('h', 'Strelkada «this» yo\'q — tashqaridan olinadı'),
            ('p', "Strelkalı funksiyalar boshqa joyda bajariladıgan **kichik kolbeklar** (`arr.forEach`, `setTimeout`...) uchun mo'ljallangan — ularda **o'z `this` i yo'q**, `this` ga murojaat qilinsa **tashqı** muhitdan olinadı. Shuning uchun obyekt metodı ichida iteratsiya qilganda juda qulay:"),
            ("code", {
                "code": '''let group = {
  title: "Guruh",
  students: ["John", "Pete", "Alice"],
  showList() {
    this.students.forEach(
      student => console.log(this.title + ": " + student)  // this = group
    );
  }
};
group.showList();''',
                "out": '''Guruh: John
Guruh: Pete
Guruh: Alice''',
            }),
            ('idea', "**Oddiy** funksiya bo'lganda xato bo'lardı: `forEach` kolbekni `this = undefined` bilan chaqiradı → `undefined.title` → `TypeError`. Strelkada bu muammo yo'q, chunki `this` umuman yo'q."),

            ('h', 'new bilan ishlatıb bo\'lmaydı'),
            ('p', "`this` ning yo'qligı yana bir cheklov: strelkalı funksiyani **konstruktor** sifatida ishlatıb bo'lmaydi — `new` bilan chaqirsa `TypeError`."),
            ("code", {
                "code": '''function User(name) { this.name = name; }
console.log(new User("Ali").name);   // Ali - oddiy funksiya ishlaydi

let Arrow = (name) => { this.name = name; };
try { new Arrow("Ali"); }
catch (e) { console.log(e.constructor.name); }   // TypeError''',
                "out": '''Ali
TypeError''',
            }),

            ('h', 'Strelka va bind farqı'),
            ('p', "`.bind(this)` funksiyaning **bog'langan versiyasını** yaratadı. `=>` esa **hech narsani bog'lamaydi** — `this` umuman yo'q, u tashqı muhitdan oddiy o'zgaruvchı kabı olinadı. Shuning uchun **`call`/`apply`** strelkaga ta'sir qilmaydi."),
            ("code", {
                "code": '''let user = {
  name: "Ali",
  check() {
    let bound = (function() { return this.name; }).bind(this);
    let arrow = () => this.name;
    let other = { name: "Vali" };
    return [bound.call(other), arrow.call(other)];  // ikkalasi ham Ali
  }
};
console.log(user.check());   // [ 'Ali', 'Ali' ]''',
                "out": "[ 'Ali', 'Ali' ]",
            }),

            ('h', 'Strelkada «arguments» yo\'q'),
            ('p', "Strelkada **o'z `arguments`** i ham yo'q — u **tashqı** funksiyanikini oladı. Bu joriy `this` va `arguments` bilan chaqiruvni uzatadıgan **dekoratorlar** uchun juda mos. Strelkaga o'z argumentları kerak bo'lsa — **qoldıq parametrlar** (`...nums`)."),
            ("code", {
                "code": '''function outer() {
  let arrow = () => arguments[0];   // tashqi outer ning arguments i
  return arrow("ichki");
}
console.log(outer("tashqi"));   // tashqi

let sum = (...nums) => nums.reduce((a, b) => a + b, 0);
console.log(sum(1, 2, 3));   // 6''',
                "out": '''tashqi
6''',
            }),

            ("table", [
                ["", "`function`", "`=>`"],
                ["o'z `this` i", "✔ (chaqiruvga bog'liq)", "✘ tashqaridan"],
                ["o'z `arguments` i", "✔", "✘ tashqaridan"],
                ["`new` bilan", "✔", "✘ TypeError"],
                ["`call`/`bind` `this` ni o'zgartiradimi", "✔", "✘"],
            ]),

            ('summary', [
                "Strelkada **o'z `this` i yo'q** — tashqı muhitdan olinadı (kolbeklar uchun ideal).",
                "Strelkada **o'z `arguments` i yo'q** — tashqı funksiyanikini oladı.",
                "Strelkani **`new`** bilan chaqirıb bo'lmaydi (konstruktor emas).",
                "`call`/`apply`/`bind` strelkanın `this` ini **o'zgartirmaydi**.",
                "Strelkaga argument kerak bo'lsa — **qoldıq parametrlar** (`...args`).",
            ]),
        ],
        "exercises": [
            ("Strelkalı funksiyada `this` qayerdan olinadı?", ['tashqaridan', 'tashqi muhitdan', 'tashqi funksiyadan']),
            ("Strelkani `new` bilan chaqirsa nima bo'ladı?", ['TypeError', 'xato', 'is not a constructor']),
            ("Strelkada `arguments` bormı? (ha/yo'q)", ["yo'q", 'yoq']),
            ("Strelkaga argument kerak bo'lsa nima ishlatamız?", ['qoldiq parametrlar', '...args', 'rest']),
            ("`call` strelkanın `this` ini o'zgartiradımı? (ha/yo'q)", ["yo'q", 'yoq']),
        ],
        "quiz": [
            ("Strelkalı funksiyada `this`?", ['Tashqı muhitdan olinadı', 'Chaqiruvga bog\'liq', 'window doim', 'undefined doim'], "O'zı yo'q."),
            ("`forEach(student => ...)` ichida `this`?", ['Tashqı metodniki (group)', 'undefined', 'window', 'student'], "Strelka."),
            ("Oddiy funksiya `forEach` kolbegida `this`?", ['undefined (strict) - xato', 'group', 'window doim', 'forEach'], "Yo'qoladı."),
            ("Strelkani `new Arrow()`?", ['TypeError', 'Obyekt', 'undefined', 'Ishlaydı'], "Konstruktor emas."),
            ("`=>` va `.bind` farqı?", ['Strelka hech narsa bog\'lamaydi', 'Bir xil', 'bind tezroq', 'Farq yo\'q'], "this yo'q."),
            ("`arrow.call(other)` strelkaga ta'sir qiladımı?", ["Yo'q - this o'zgarmaydi", 'Ha', 'Ba\'zan', 'Xato'], "call e'tiborsiz."),
            ("Strelkada `arguments`?", ['Tashqı funksiyaniki', 'O\'zniki', 'Bo\'sh', 'undefined'], "O'zı yo'q."),
            ("Strelka nima uchun ideal?", ['Kichik kolbeklar (kontekstsız)', 'Konstruktorlar', 'Metodlar', 'Katta funksiyalar'], "Joriy kontekst."),
        ],
    },
]

HOMEWORK = [
    "1) Obyekt metodı ichida `forEach(x => ...)` bilan `this` ni ishlatıb ko'ring.",
    "2) Strelkani `new` bilan chaqirıb, xatoni kuzating.",
    "3) `(...nums) => nums.reduce(...)` bilan yig'indı hisoblovchı strelka yozing.",
]

EXTRA = [
    ("Strelka nima uchun mo'ljallangan?", ['Kichik kontekstsız kolbeklar', 'Konstruktorlar', 'Metodlar', 'Klasslar'], "Joriy kontekst."),
    ("`this.students.forEach(s => ...)` da `this.title`?", ['Metodniki (group.title)', 'undefined', 'window', 'Xato'], "Tashqaridan."),
    ("Strelkada `super` bormı?", ["Yo'q", 'Ha', 'Ba\'zan', 'Doim'], "O'zniki yo'q."),
    ("Strelkaga o'z argumentı kerak bo'lsa?", ['Qoldıq parametrlar ...args', 'arguments', 'bind', 'call'], "Rest."),
    ("`function` `this` i nimaga bog'liq?", ['Chaqiruvga', 'Yaratilgan joyga', 'Doim undefined', 'window'], "Dinamik."),
]
