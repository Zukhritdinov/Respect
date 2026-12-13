"""59-mavzu: Getter va setter xususiyatlari (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 59,
    "group": "Chuqur",
    "title": "Getter va setter xususiyatlari",
    "emoji": "🔌",
    "description": "Xususiyatlar ikki xil: ma'lumot xususiyatlari va aksessor xususiyatlari. Aksessorlar — o'qish (get) va yozish (set) paytida ishlaydigan funksiyalar, lekin tashqi koddan oddiy xususiyat kabi ko'rinadi. «Virtual» xususiyatlar, «aqlli» setterlar va eski kod bilan moslik.",
}

LESSONS = [
    {
        "id": "59.1",
        "title": "Getter va setter xususiyatlari",
        "body": [
            ('h', 'Ikki xil xususiyat: get va set'),
            ('p', "Xususiyatlar ikki xil: **ma'lumot xususiyatları** (data properties — hozirgacha ishlatganimiz) va **aksessor xususiyatları** (accessor properties). Aksessorlar — o'qish uchun **getter** va yozısh uchun **setter** funksiyaları, lekin tashqaridan **oddiy xususiyat** kabı ko'rinadı. Literalda `get` va `set` bilan belgilanadı:"),
            ("code", {
                "code": '''let obj = {
  get propName() { return 42; },
  set propName(value) { console.log("set: " + value); }
};
console.log(obj.propName);   // getter -> 42
obj.propName = 7;            // setter: 7''',
                "out": '''42
set: 7''',
            }),

            ('h', 'Virtual fullName (getter + setter)'),
            ('p', "`name` va `surname` dan **«virtual»** `fullName` yasaymız — u hech qayerda saqlanmaydi, **getter** hisoblab beradı. `setter` esa qiymatnı bo'lib, `name`/`surname` ga yozadı. Uni funksiya sifatida emas, **oddiy xususiyat kabı** o'qıb/yozamız. (Faqat getter bo'lsa, yozısh qat'iy rejimda `TypeError`.)"),
            ("code", {
                "code": '''let user = {
  name: "John", surname: "Smith",
  get fullName() { return this.name + " " + this.surname; },
  set fullName(value) { [this.name, this.surname] = value.split(" "); }
};
console.log(user.fullName);     // John Smith (getter)
user.fullName = "Alice Cooper"; // setter
console.log(user.name, user.surname);   // Alice Cooper''',
                "out": '''John Smith
Alice Cooper''',
            }),

            ('h', 'Aksessor deskriptorı'),
            ('p', "Aksessor deskriptorıda `value`/`writable` **o'rniga** `get` va `set` bo'ladı (`enumerable`, `configurable` — xuddı o'sha). `Object.defineProperty` bilan ham yaratısh mumkin. **Xususiyat yo aksessor (get/set), yo ma'lumot (value)** — ikkalasını birga ko'rsatsa `TypeError`."),
            ("code", {
                "code": '''let user = { name: "John", surname: "Smith" };
Object.defineProperty(user, "fullName", {
  get() { return this.name + " " + this.surname; },
  set(v) { [this.name, this.surname] = v.split(" "); }
});
console.log(user.fullName);   // John Smith

try {
  Object.defineProperty({}, "p", { get() {}, value: 2 });
} catch (e) { console.log(e.constructor.name); }   // TypeError''',
                "out": '''John Smith
TypeError''',
            }),

            ('h', 'Aqlli setter (tekshiruv bilan)'),
            ('p', "Setter — qiymat ustidan **nazorat**: masalan qisqa ismnı taqiqlab, qiymatnı alohida `_name` da saqlash. Kelishuv: **`_`** bilan boshlangan xususiyatlar **ichki** — tashqaridan tegilmaydi."),
            ("code", {
                "code": '''let user = {
  get name() { return this._name; },
  set name(value) {
    if (value.length < 4) { console.log("Ism juda qisqa"); return; }
    this._name = value;
  }
};
user.name = "Pete";
console.log(user.name);   // Pete
user.name = "";           // juda qisqa
console.log(user.name);   // Pete (eski qiymat)''',
                "out": '''Pete
Ism juda qisqa
Pete''',
            }),

            ('h', 'Moslik uchun foydalanish'),
            ('p', "Aksessorlar istalgan paytda **«oddiy» xususiyatnı getter/setterga almashtirısh** imkonını beradı — eski kod bilan **moslik**ni buzmasdan. Masalan `age` ma'lumot xususiyatı o'rniga `birthYear` saqlab, `age` ni **getter** qilsak, `age` ni ishlatgan eski kod ishlab turadı:"),
            ("code", {
                "code": '''const THIS_YEAR = 2026;
function User(name, birthYear) {
  this.name = name;
  this.birthYear = birthYear;
  Object.defineProperty(this, "age", {
    get() { return THIS_YEAR - this.birthYear; }
  });
}
let john = new User("John", 1992);
console.log(john.birthYear);   // 1992
console.log(john.age);         // 34''',
                "out": '''1992
34''',
            }),

            ('summary', [
                "**Aksessor xususiyatı** = `get` (o'qish) + `set` (yozısh) funksiyaları; tashqaridan oddiy xususiyat kabı.",
                "**Virtual** xususiyat (`fullName`) — saqlanmaydi, getter hisoblab beradı.",
                "Aksessor deskriptorıda `value`/`writable` o'rniga `get`/`set`; ikkalasını birga — xato.",
                "**Aqlli setter** — qiymatnı tekshiradı; `_name` — ichki saqlash kelishuvı.",
                "Aksessorlar eski kodga **moslik**nı saqlab xususiyat xatti-harakatını o'zgartiradı.",
            ]),
        ],
        "exercises": [
            ("O'qish paytida ishlaydıgan funksiya — ... ?", ['getter', 'get']),
            ("Yozısh paytida ishlaydıgan funksiya — ... ?", ['setter', 'set']),
            ("Saqlanmaydıgan, hisoblab beriladıgan xususiyat — ... ?", ['virtual', 'virtual xususiyat', 'aksessor']),
            ("Ichki xususiyat nomı qaysı belgı bilan boshlanadı?", ['_', 'pastki chiziq', 'underscore']),
            ("Aksessor deskriptorıda `value` o'rniga nima?", ['get va set', 'get/set', 'get']),
        ],
        "quiz": [
            ("Aksessor xususiyatı nima?", ['get/set funksiyaları', 'Oddiy qiymat', 'Massiv', 'Metod'], "O'qish/yozısh."),
            ("`user.fullName` (getter) qanday o'qiladı?", ['Oddiy xususiyat kabı', 'Funksiya: fullName()', 'Massiv', 'get fullName()'], "Shaffof."),
            ("Faqat getter bo'lsa, yozısh (strict)?", ['TypeError', 'Ishlaydı', 'undefined', 'null'], "Setter yo'q."),
            ("Aksessor deskriptorıda nima bor?", ['get, set, enumerable, configurable', 'value, writable', 'Faqat value', 'Hech narsa'], "get/set."),
            ("`get` va `value` ni birga?", ['TypeError', 'Ishlaydı', 'undefined', 'Birlashadı'], "Yo aksessor yo data."),
            ("Aqlli setter nima qiladı?", ['Qiymatnı tekshirادı', 'Faqat o\'qiydı', 'O\'chiradı', 'Hech narsa'], "Nazorat."),
            ("`_name` nimani bildiradı?", ['Ichki xususiyat (kelishuv)', 'Xato', 'Global', 'Konstanta'], "Tegilmaydi."),
            ("Aksessorlar moslik uchun qanday foydali?", ['Oddiy xususiyatnı get/set ga almashtiradı', 'Tezlash', 'Qisqalik', 'Xato kam'], "Eski kod ishlaydı."),
        ],
    },
]

HOMEWORK = [
    "1) `get`/`set` bilan `fullName` virtual xususiyatını yarating.",
    "2) Setter bilan 4 belgidan qisqa ismnı rad etuvchı tekshiruv yozing.",
    "3) `birthYear` dan `age` ni hisoblovchı getter yozing.",
]

EXTRA = [
    ("`get propName()` qachon ishlaydı?", ['Xususiyat o\'qilganda', 'Yozilganda', 'Yaratilganda', 'Hech qachon'], "O'qish."),
    ("`set propName(value)` qachon ishlaydı?", ['Qiymat berilganda', 'O\'qilganda', 'Hech qachon', 'Doim'], "Yozısh."),
    ("Virtual xususiyat qayerda saqlanadı?", ['Hech qayerda (hisoblanadı)', 'Obyektda', 'Prototipda', 'Global'], "Getter."),
    ("Aksessornı `defineProperty` bilan?", ['get/set li deskriptor', 'value li', 'Faqat writable', 'Imkonsiz'], "Ha."),
    ("`enumerable` defineProperty da ko'rsatilmasa?", ['false', 'true', 'undefined', 'Xato'], "Standart false."),
]
