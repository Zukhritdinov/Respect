"""64-mavzu: Klass: asosiy sintaksis (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 64,
    "group": "Chuqur",
    "title": "Klass: asosiy sintaksis",
    "emoji": "🔬",
    "description": "Klass — obyektlar yaratish uchun kengaytiriladigan shablon: boshlang'ich qiymatlar (xususiyatlar) va xatti-harakat (metodlar). class sintaksisi, klass aslida funksiya ekani, farqlari, Class Expression, getter/setter, hisoblangan nomlar va klass maydonlari.",
}

LESSONS = [
    {
        "id": "64.1",
        "title": "Klass: asosiy sintaksis",
        "body": [
            ('h', '«class» sintaksisı'),
            ('p', "**Klass** — bir turdagi ko'p obyekt yaratιsh shabloni. `constructor()` **`new`** da avtomatik ishlaydı va obyektnı boshlang'ıch holatga keltiradı; qolgan metodlar obyektda chaqiriladi."),
            ("code", {
                "code": '''class User {
  constructor(name) { this.name = name; }
  sayHi() { return this.name; }
}
let user = new User("Ali");
console.log(user.sayHi());   // Ali''',
                "out": "Ali",
            }),
            ('warn', "Klass metodları orasıda **vergul yo'q** (obyekt literalı emas!). Vergul qo'ysang — `SyntaxError`."),

            ('h', 'Klass aslida — funksiya'),
            ('p', "`class User {...}` aslida: **`User` nomlı funksiya** yaratadı (kodı — `constructor` dan), metodlarnı esa **`User.prototype`** ga yozadı. Ya'ni klass — `new F()` + prototip metodlari ustidan **sintaktik shakar**."),
            ("code", {
                "code": '''class User {
  constructor(name) { this.name = name; }
  sayHi() { return this.name; }
}
console.log(typeof User);                        // function
console.log(User === User.prototype.constructor); // true
console.log(Object.getOwnPropertyNames(User.prototype).join(","));
// constructor,sayHi''',
                "out": '''function
true
constructor,sayHi''',
            }),

            ('h', 'Muhim farqlar'),
            ('p', "Lekin oddiy funksiyadan farqları bor: (1) klass konstruktorını **`new` siz chaqirιb bo'lmaydi**; (2) satr ko'rinishı **`class`** bilan boshlanadı; (3) klass metodları **sanalmaydı** (`for..in` da ko'rinmaydi); (4) klass ichidagi kod **doim qat'iy rejimda**."),
            ("code", {
                "code": '''class User {
  constructor() {}
  sayHi() { return this; }
}
try { User(); }                       // new siz
catch (e) { console.log(e.constructor.name); }   // TypeError
console.log(String(User).slice(0, 10));          // class User

let user = new User();
let keys = [];
for (let k in user) keys.push(k);
console.log(keys.length);             // 0 (metodlar sanalmaydi)''',
                "out": '''TypeError
class User
0''',
            }),

            ('h', 'Class Expression va dinamik yaratιsh'),
            ('p', "Funksiyalار kabı, klassnı **ifoda** sifatida yozιsh mumkin (`let User = class {...}`), nomı bo'lsa u **faqat klass ichida** ko'rinadı. Klassnı funksiyadan **dinamik** qaytarιsh ham mumkin — metod `phrase` nı **yopilιsh** orqalı ko'radı."),
            ("code", {
                "code": '''let User = class { sayHi() { return "Salom"; } };
console.log(new User().sayHi());   // Salom

function makeClass(phrase) {
  return class { sayHi() { return phrase; } };
}
let Admin = makeClass("Dinamik");
console.log(new Admin().sayHi());  // Dinamik''',
                "out": '''Salom
Dinamik''',
            }),

            ('h', 'Getter/setter va hisoblangan nomlar'),
            ('p', "Klassda literaldagι kabı **getter/setter** (`User.prototype` da yaratiladi) va **hisoblangan nomlı** (`[...]`) metodlar bo'la oladı."),
            ("code", {
                "code": '''class User {
  constructor(name) { this.name = name; }
  get name() { return this._name; }
  set name(v) {
    if (v.length < 4) { this._name = "???"; return; }
    this._name = v;
  }
  ['say' + 'Hi']() { return "Salom, " + this.name; }
}
let u = new User("Alisher");
console.log(u.name);      // Alisher
console.log(u.sayHi());   // Salom, Alisher''',
                "out": '''Alisher
Salom, Alisher''',
            }),

            ('h', 'Klass maydonları (xususiyatlar)'),
            ('p', "**Klass maydonı** (`prop = value`) `prototype` da emas, **har obyektda** o'rnatiladi (`new` konstruktordan oldın). Maydon + **strelka** metod — har obyekt `this` ga **bog'langan** `click` ni oladı: kolbek sifatida uzatganda `this` yo'qolmaydi."),
            ("code", {
                "code": '''class Button {
  value = "standart";
  constructor(v) { if (v) this.value = v; }
  click = () => this.value;   // strelka: this bog'langan
}
let b = new Button("salom");
console.log(Button.prototype.value);        // undefined (prototipda emas)
console.log(new Button().hasOwnProperty("value"));   // true

let handler = b.click;   // obyektdan ajratdik
console.log(handler());  // salom (this yo'qolmadi)''',
                "out": '''undefined
true
salom''',
            }),

            ('summary', [
                "`class` — `constructor` (`new` da avtomatik) + metodlar; metodlar orasıda **vergul yo'q**.",
                "Klass aslida **funksiya**: kodı `constructor` dan, metodlar `User.prototype` da (sintaktik shakar).",
                "Farqlar: **`new` siz chaqirιb bo'lmaydi**, metodlar **sanalmaydı**, ichı **doim strict**.",
                "**Class Expression** (`let U = class {...}`) va dinamik yaratιsh, **getter/setter**, **hisoblangan nomlar** mumkin.",
                "**Klass maydonı** (`prop = value`) prototipda emas, har obyektda; maydon+strelka — `this` ga bog'langan metod.",
            ]),
        ],
        "exercises": [
            ("`new` da avtomatik chaqiriladıgan metod nomı?", ['constructor']),
            ("Klass metodları qayerda saqlanadı?", ['prototype', 'User.prototype', 'prototipda']),
            ("`typeof User` (klass)?", ['function']),
            ("Klass metodları sanaladımı? (ha/yo'q)", ["yo'q", 'yoq']),
            ("Klass ichida qaysı rejim doim yoqilgan?", ['strict', 'use strict', "qat'iy"]),
        ],
        "quiz": [
            ("`class` aslida nima?", ['Funksiya (sintaktik shakar)', 'Yangi tur', 'Obyekt', 'Massiv'], "constructor."),
            ("Metodlar qayerda?", ['User.prototype', 'Obyektda', 'Global', 'Konstruktorda'], "Prototip."),
            ("Klass metodları orasıda vergul?", ['Yo\'q (SyntaxError)', 'Kerak', 'Ba\'zan', 'Majburiy'], "Literal emas."),
            ("Klassnı `new` siz chaqirsak?", ['TypeError', 'Ishlaydı', 'undefined', 'null'], "Faqat new."),
            ("Klass metodları `for..in` da?", ['Ko\'rinmaydi', 'Ko\'rinadi', 'Xato', 'Ba\'zan'], "Sanalmaydı."),
            ("Klass ichidagi kod rejimı?", ['Doim strict', 'Sloppy', 'Tanlanadi', 'Yo\'q'], "Avtomatik."),
            ("Klass maydonı (`x = 1`) qayerda?", ['Har obyektda', 'Prototipda', 'Global', 'Konstruktorda faqat'], "O'z xususiyat."),
            ("Maydon + strelka metod?", ['this ga bog\'langan', 'this yo\'qoladı', 'Xato', 'Prototipda'], "Bog'liq."),
        ],
    },
]

HOMEWORK = [
    "1) `User` klassını `constructor` va `sayHi` metodı bilan yozing.",
    "2) `typeof User` va `User.prototype` metodlarini tekshirıb, klass funksiya ekanını ko'ring.",
    "3) Maydon + strelka metod bilan `this` yo'qolmasligini isbotlang.",
]

EXTRA = [
    ("`User === User.prototype.constructor`?", ['true', 'false', 'Xato', 'undefined'], "constructor."),
    ("`String(User).slice(0,5)` (klass)?", ['class', 'funct', 'User', 'Xato'], "class bilan."),
    ("Class Expression nomı qayerda ko'rinadı?", ['Faqat klass ichida', 'Hamma joyda', 'Global', 'Prototipda'], "NFE kabı."),
    ("Getter/setter klassda qayerda?", ['User.prototype', 'Obyektda', 'Maydon', 'Global'], "defineProperties."),
    ("Hisoblangan nom `['say'+'Hi']()`?", ['sayHi metodı', 'Xato', 'Massiv', 'Satr'], "Literal kabı."),
]
