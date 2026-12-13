"""65-mavzu: Klasslarda meros olish (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 65,
    "group": "Chuqur",
    "title": "Klasslarda meros olish",
    "emoji": "🐇",
    "description": "extends kalit so'zi, ota metodlarini qayta aniqlash va super.method(), voris konstruktorida super(...) nega majburiy ekani, maydonlarni ishga tushirish tartibi va super ning ichki tuzilishi — [[HomeObject]].",
}

LESSONS = [
    {
        "id": "65.1",
        "title": "Klasslarda meros olish",
        "body": [
            ('h', '«extends» va prototip zanjirı'),
            ('p', "**`class Child extends Parent`** — bir klassnı boshqası bilan kengaytiradı. Ichkarida `extends` **`Rabbit.prototype.[[Prototype]]`** nı `Animal.prototype` ga o'rnatadı: metod Rabbit da topilmasa — Animal dan olinadı. `extends` dan keyin **istalgan ifoda** (masalan klass qaytaruvchı funksiya chaqiruvı) ham bo'la oladı."),
            ("code", {
                "code": '''class Animal {
  constructor(name) { this.name = name; this.speed = 0; }
  run(s) { this.speed = s; return `${this.name} ${s} tezlikda`; }
}
class Rabbit extends Animal {
  hide() { return `${this.name} yashirinmoqda`; }
}
let r = new Rabbit("Oq quyon");
console.log(r.run(5));    // Animal dan
console.log(r.hide());    // Rabbit dan
console.log(Object.getPrototypeOf(Rabbit.prototype) === Animal.prototype);''',
                "out": '''Oq quyon 5 tezlikda
Oq quyon yashirinmoqda
true''',
            }),

            ('h', 'Metodnı qayta aniqlash va super'),
            ('p', "Rabbit da bir nomlı metod bo'lsa, u **ota metod o'rniga** ishlatiladi. Ota metodnı chaqirιsh uchun: **`super.method(...)`** (ota metod), **`super(...)`** (ota konstruktor). **Strelkalι funksiyada `super` yo'q** — u tashqı metoddan olinadı (shuning uchun `setTimeout(() => super.stop())` ishlaydı)."),
            ("code", {
                "code": '''class Animal {
  constructor(name) { this.name = name; }
  stop() { return `${this.name} turibdi`; }
}
class Rabbit extends Animal {
  hide() { return `${this.name} yashirindi`; }
  stop() { return super.stop() + ", keyin " + this.hide(); }
}
console.log(new Rabbit("Oq quyon").stop());''',
                "out": "Oq quyon turibdi, keyin Oq quyon yashirindi",
            }),

            ('h', 'Konstruktor va super()'),
            ('p', "Voris klassda o'z konstruktorı bo'lsa, **`super(...)`** nı **`this` dan oldın** chaqirιsh **majburiy** — aks holda `ReferenceError`. Sababı: voris konstruktor (`[[ConstructorKind]]:\"derived\"`) obyektnı o'zı yaratmaydi, unı **ota konstruktor** yaratishini kutadı. Konstruktorsız voris uchun `constructor(...args) { super(...args); }` avtomatik yaratiladi."),
            ("code", {
                "code": '''class Animal { constructor(name) { this.name = name; } }

class BadRabbit extends Animal {
  constructor(name, ears) { this.ears = ears; }   // super() yo'q!
}
try { new BadRabbit("X", 10); }
catch (e) { console.log(e.constructor.name); }   // ReferenceError

class Rabbit extends Animal {
  constructor(name, ears) { super(name); this.ears = ears; }
}
let r = new Rabbit("Oq quyon", 10);
console.log(r.name, r.ears);   // Oq quyon 10''',
                "out": '''ReferenceError
Oq quyon 10''',
            }),

            ('h', 'Maydonlarnı qayta aniqlash — nozik jihat'),
            ('p', "Ota konstruktor qayta aniqlangan **maydonga** murojaat qilsa, **doim o'z (ota) maydonını** ishlatadı, qayta aniqlanganini emas — chunkı maydon voris klassda **`super()` dan keyin** ishga tushadı. **Metod** uchun esa odatdagidek qayta aniqlangan variant olinadı."),
            ("code", {
                "code": '''class Animal {
  name = "animal";
  constructor() { this.field = this.name; this.method = this.showName(); }
  showName() { return "animal-metod"; }
}
class Rabbit extends Animal {
  name = "rabbit";
  showName() { return "rabbit-metod"; }
}
let x = new Rabbit();
console.log(x.field);    // animal (maydon - ota qiymati)
console.log(x.method);   // rabbit-metod (metod - qayta aniqlangan)''',
                "out": '''animal
rabbit-metod''',
            }),

            ('h', 'super ning ichı — [[HomeObject]]'),
            ('p', "`super` **`this`** orqalı ishlamaydi (u cheksız rekursiyaga olıb kelardı). Metod yaratilganda uning **`[[HomeObject]]`** ı — metod joylashgan obyekt — eslab qolinadı, va `super` **o'shaniking** prototipidan qidiradı. Shuning uchun `super` faqat **metod** (`method(){}`) da ishlaydı, oddiy funksiya-xususiyatda (`method: function(){}`) emas."),
            ("code", {
                "code": '''let animal = { eat() { return "hayvon ovqatlanmoqda"; } };
let rabbit = { __proto__: animal, eat() { return "quyon: " + super.eat(); } };
let longEar = { __proto__: rabbit, eat() { return "uzunquloq: " + super.eat(); } };
console.log(longEar.eat());   // [[HomeObject]] bilan to'g'ri ishlaydi''',
                "out": "uzunquloq: quyon: hayvon ovqatlanmoqda",
            }),

            ('summary', [
                "**`class Child extends Parent`** — `Child.prototype.[[Prototype]] = Parent.prototype` (prototip zanjirı).",
                "**`super.method()`** — ota metod; **`super(...)`** — ota konstruktor.",
                "Voris konstruktorda **`super()`** nı `this` dan **oldın** chaqirιsh majburiy.",
                "Qayta aniqlangan **maydon** ota konstruktorda **o'z (ota)** qiymatını ishlatadı; metod — qayta aniqlanganini.",
                "`super` **`[[HomeObject]]`** orqalı ishlaydı — faqat `method(){}` sintaksisıda, strelka va funksiya-xususiyatda emas.",
            ]),
        ],
        "exercises": [
            ("Meros olιsh kalit so'zı?", ['extends']),
            ("Ota metodnı chaqiradιgan ifoda?", ['super.method()', 'super.method', 'super']),
            ("Ota konstruktornı chaqiradιgan ifoda?", ['super()', 'super']),
            ("Voris konstruktorda super() qachon chaqiriladi?", ['this dan oldin', 'this gacha', 'birinchi']),
            ("super qaysı yashirin xususiyat orqalı ishlaydı?", ['[[HomeObject]]', 'HomeObject']),
        ],
        "quiz": [
            ("`extends` nimani o'rnatadı?", ['Child.prototype.[[Prototype]]=Parent.prototype', 'this', 'Global', 'Hech narsa'], "Zanjir."),
            ("`super.stop()`?", ['Ota stop metodı', 'O\'z stop', 'Konstruktor', 'Xato'], "Ota metod."),
            ("Voris konstruktorda super() siz?", ['ReferenceError', 'Ishlaydı', 'undefined', 'null'], "this yo'q."),
            ("super() qachon?", ['this dan oldın', 'this dan keyin', 'Oxirida', 'Kerakmas'], "Majburiy."),
            ("Qayta aniqlangan maydon ota konstruktorda?", ['Ota qiymatı', 'Qayta aniqlangan', 'undefined', 'Xato'], "super() dan keyin."),
            ("Qayta aniqlangan metod ota konstruktorda?", ['Qayta aniqlangan', 'Ota', 'undefined', 'Xato'], "Odatdagidek."),
            ("Strelkada super?", ['Tashqι metoddan', 'O\'zniki', 'Xato', 'undefined'], "Yo'q o'zniki."),
            ("super nega this orqalι emas?", ['Cheksız rekursiya bo\'lardı', 'Tezroq', 'Xato', 'Majburiy'], "[[HomeObject]]."),
        ],
    },
]

HOMEWORK = [
    "1) `Animal` va `Rabbit extends Animal` yozıb, `super.stop()` nı ishlating.",
    "2) Voris konstruktorda `super()` nı unutıb, xatoni ko'ring.",
    "3) Uch darajalı (`animal`→`rabbit`→`longEar`) `super.eat()` zanjirını yozing.",
]

EXTRA = [
    ("`extends` dan keyin nima bo'la oladı?", ['Istalgan ifoda', 'Faqat klass', 'Faqat funksiya', 'Hech narsa'], "Dinamik."),
    ("Konstruktorsız voris uchun?", ['super(...args) avtomatik', 'Xato', 'Bo\'sh', 'null'], "Standart."),
    ("`[[ConstructorKind]]:\"derived\"`?", ['Obyektnı ota yaratadı', 'O\'zı yaratadı', 'Xato', 'null'], "super kutadı."),
    ("`super` funksiya-xususiyatda (`eat: function`)?", ['Ishlamaydi', 'Ishlaydı', 'Tezroq', 'Majburiy'], "HomeObject yo'q."),
    ("`dog instanceof Animal` (Dog extends Animal)?", ['true', 'false', 'Xato', 'undefined'], "Zanjir."),
]
