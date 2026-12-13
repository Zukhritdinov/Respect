"""66-mavzu: Statik xususiyatlar va metodlar (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 66,
    "group": "Chuqur",
    "title": "Statik xususiyatlar va metodlar",
    "emoji": "🗂️",
    "description": "static metodlar alohida obyektga emas, butun klassga tegishli: solishtirish, «fabrika» metodlari, baza bilan ishlash. Statik xususiyatlar, ularning merosi va extends yaratadigan ikkita prototip havolasi.",
}

LESSONS = [
    {
        "id": "66.1",
        "title": "Statik xususiyatlar va metodlar",
        "body": [
            ('h', 'static kalit so\'zı'),
            ('p', "**`static`** metod klassning **o'zıga** beriladı (obyektga emas) — bu `User.staticMethod = function(){}` bilan bir xil. Chaqirilganda **`this` — klass konstruktorı**. Statik metodlar butun klassga tegishlı funksiyalar uchun, alohida obyektga emas. **Alohida obyektda statik metod yo'q** (`article.remove(...)` → xato)."),
            ("code", {
                "code": '''class User {
  static staticMethod() { return this === User; }
}
console.log(User.staticMethod());   // true
console.log(typeof new User().staticMethod);   // undefined (obyektda yo'q)''',
                "out": '''true
undefined''',
            }),

            ('h', 'Misol: solishtirιsh va «fabrika»'),
            ('p', "Tabiiy qo'llanιsh: obyektlarnı **solishtirιsh** (`Article.compare`) va **«fabrika» metodı** (`Article.createTodays()` — ichkarida `new this(...)`, `this` klass). Bular alohida maqolaning emas, butun klassning metodı."),
            ("code", {
                "code": '''class Article {
  constructor(title, date) { this.title = title; this.date = date; }
  static compare(a, b) { return a.date - b.date; }
  static createTodays() { return new this("Bugungi dayjest", new Date()); }
}
let arr = [
  new Article("HTML", new Date(2019, 1, 1)),
  new Article("CSS", new Date(2019, 0, 1)),
];
arr.sort(Article.compare);
console.log(arr[0].title);                          // CSS
console.log(Article.createTodays().title);          // Bugungi dayjest
console.log(Article.createTodays() instanceof Article);   // true''',
                "out": '''CSS
Bugungi dayjest
true''',
            }),

            ('h', 'Statik xususiyatlar'),
            ('p', "**`static property = ...`** — klassning o'zıda saqlanadιgan xususiyat (`Article.publisher = ...` bilan bir xil). Masalan soddalashtirilgan «baza» ni `static _db = new Map()` da saqlab, `save`/`find`/`remove` statik metodlar bilan ishlatιsh."),
            ("code", {
                "code": '''class Article {
  static _db = new Map();
  constructor(id, title) { this.id = id; this.title = title; }
  static save(a) { Article._db.set(a.id, a); }
  static find(id) { return Article._db.get(id); }
  static remove({ id }) { return Article._db.delete(id); }
}
Article.save(new Article(1, "Klasslar"));
console.log(Article.find(1).title);   // Klasslar
Article.remove({ id: 1 });
console.log(Article.find(1));         // undefined''',
                "out": '''Klasslar
undefined''',
            }),

            ('h', 'Statik meros — ikkı zanjir'),
            ('p', "Statik xususiyat va metodlar **meros bo'ladi**. `class Rabbit extends Animal` **ikkı** prototip havolası yaratadı: (1) **`Rabbit.__proto__ === Animal`** (statik uchun), (2) **`Rabbit.prototype.__proto__ === Animal.prototype`** (oddiy metodlar uchun)."),
            ("code", {
                "code": '''class Animal {
  static compare(a, b) { return a.speed - b.speed; }
  constructor(name, speed) { this.name = name; this.speed = speed; }
}
class Rabbit extends Animal {}

console.log(Rabbit.__proto__ === Animal);                       // true
console.log(Rabbit.prototype.__proto__ === Animal.prototype);   // true

let rr = [new Rabbit("Oq", 10), new Rabbit("Qora", 5)];
rr.sort(Rabbit.compare);   // meros statik metod
console.log(rr[0].name);   // Qora''',
                "out": '''true
true
Qora''',
            }),

            ('h', 'Meros statik metodda this'),
            ('p', "Meros olingan statik metodda **`this` — chaqiruvchι klass** (`Rabbit`), shuning uchun `new this()` **Rabbit** obyektı yaratadı. Statik xususiyatga **yozιsh** esa voris klassning **o'z** xususiyatını yaratadı — ota o'zgarmaydi."),
            ("code", {
                "code": '''class Animal {
  static planet = "Yer";
  static create(name) { return new this(name); }   // this - chaqiruvchi klass
  constructor(name) { this.name = name; }
}
class Rabbit extends Animal {}

console.log(Rabbit.create("Oq") instanceof Rabbit);   // true
console.log(Rabbit.planet);     // Yer (meros)
Rabbit.planet = "Mars";         // Rabbit ning O'Z xususiyati
console.log(Animal.planet);     // Yer (o'zgarmadi)''',
                "out": '''true
Yer
Yer''',
            }),

            ('summary', [
                "**`static`** metod klassning o'zıga tegishlı — solishtirιsh, fabrika (`new this()`), baza bilan ishlash; `this` — klass.",
                "Statik metod **alohida obyektda yo'q** (`obj.staticMethod` → undefined).",
                "**`static property`** — klass darajasıdagι ma'lumot (`Class.prop = ...`).",
                "Statik a'zolar **meros bo'ladi**: `extends` **ikkı** havola yaratadı — `B.__proto__=A` va `B.prototype.__proto__=A.prototype`.",
                "Meros statik metodda **`this` — chaqiruvchι klass**; statik xususiyatga yozιsh voris uchun o'z nusxa yaratadı.",
            ]),
        ],
        "exercises": [
            ("Klassning o'zıga metod beradıgan kalit?", ['static']),
            ("`User.staticMethod()` da `this`?", ['User', 'klass', 'konstruktor']),
            ("Obyektlarnı solishtirιsh uchun qanday metod qulay?", ['statik', 'static', 'static compare']),
            ("`extends` statik uchun nimani o'rnatadı?", ['Rabbit.__proto__ = Animal', 'Rabbit.__proto__===Animal', 'B.__proto__=A']),
            ("Meros statik metodda `this`?", ['chaqiruvchi klass', 'Rabbit', 'nuqtadan oldingi klass']),
        ],
        "quiz": [
            ("`static` metod kimga tegishlı?", ['Klassning o\'zıga', 'Obyektga', 'Prototipga', 'Global'], "Klass."),
            ("`User.staticMethod()` da `this`?", ['User (klass)', 'Obyekt', 'window', 'undefined'], "Nuqtadan oldin."),
            ("Obyektda statik metod?", ['Yo\'q (undefined)', 'Bor', 'Xato', 'null'], "Faqat klass."),
            ("`static property`?", ['Klass darajasıdagι ma\'lumot', 'Obyekt xususiyatı', 'Prototip', 'Global'], "Class.prop."),
            ("`Rabbit.__proto__` (extends Animal)?", ['Animal', 'Animal.prototype', 'Object', 'null'], "Statik zanjir."),
            ("Statik a'zolar meros bo'ladımı?", ['Ha', 'Yo\'q', 'Ba\'zan', 'Faqat metod'], "Ikkı havola."),
            ("Fabrika metodıda `new this()`?", ['Chaqiruvchι klass obyektı', 'Animal doim', 'Xato', 'null'], "this."),
            ("`Rabbit.planet=\"Mars\"` Animal nı?", ['O\'zgartirmaydi', 'O\'zgartiradı', 'Xato', 'O\'chiradı'], "O'z nusxa."),
        ],
    },
]

HOMEWORK = [
    "1) `Article.compare` statik metodını yozıb, massivnı saralang.",
    "2) `static createTodays()` fabrika metodını yozing (`new this(...)`).",
    "3) `extends` ikkı prototip havolasını (`__proto__` va `prototype.__proto__`) tekshiring.",
]

EXTRA = [
    ("`article.createTodays()` (obyektda)?", ['Xato (is not a function)', 'Ishlaydı', 'undefined', 'null'], "Statik."),
    ("`static _db = new Map()` nima uchun?", ['Klass darajasıdagι baza', 'Obyekt', 'Global', 'Prototip'], "Statik xususiyat."),
    ("`Rabbit.prototype.__proto__`?", ['Animal.prototype', 'Animal', 'Object', 'null'], "Oddiy metod zanjirı."),
    ("Meros statik metodda `new this()`?", ['Rabbit obyektı', 'Animal', 'Xato', 'null'], "this=Rabbit."),
    ("Statik e'lon texnik jihatdan?", ['Class.prop=... ga teng', 'Prototipga', 'Obyektga', 'Global'], "O'zlashtirish."),
]
