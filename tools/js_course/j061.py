"""61-mavzu: F.prototype (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 61,
    "group": "Chuqur",
    "title": "F.prototype",
    "emoji": "🏭",
    "description": "new F() konstruktor obyekt yaratganda, agar F.prototype da obyekt bo'lsa, new operatori uni yangi obyektning [[Prototype]] iga yozadi. Sukut bo'yicha prototip, constructor xususiyati va uning qanday «yo'qolishi» mumkinligi.",
}

LESSONS = [
    {
        "id": "61.1",
        "title": "F.prototype",
        "body": [
            ('h', 'F.prototype va new'),
            ('p', "`new F()` obyekt yaratganda, agar **`F.prototype`** da obyekt bo'lsa, `new` uni yangi obyektning **`[[Prototype]]`** iga yozadı. `F.prototype` — bu `F` ning **`prototype` nomlı oddiy xususiyatı** (obyekt prototipı emas!). U **faqat `new F` paytida** ishlatiladi — keyin `F.prototype` o'zgarsa, eski obyektlar eski [[Prototype]] ini saqlab qoladı."),
            ("code", {
                "code": '''let animal = { eats: true };
function Rabbit(name) { this.name = name; }
Rabbit.prototype = animal;   // new Rabbit() -> [[Prototype]] = animal

let r = new Rabbit("White");
console.log(r.eats);                               // true (animal dan)
console.log(Object.getPrototypeOf(r) === animal);  // true''',
                "out": '''true
true''',
            }),

            ('h', 'Sukut bo\'yicha prototip va constructor'),
            ('p', "Har bir funksiyada (strelkalilardan tashqarı) **sukut bo'yicha `prototype`** bor — bu `{ constructor: F }` obyektı, ya'ni `prototype.constructor` funksiyanıng o'zıga qaytadı. `constructor` — **sanalmaydi** (`for..in`/`Object.keys` da ko'rinmaydi), va u obyektlarga **meros** orqalı o'tadı."),
            ("code", {
                "code": '''function Rabbit() {}
// sukut: Rabbit.prototype = { constructor: Rabbit }
console.log(Rabbit.prototype.constructor === Rabbit);   // true
console.log(Object.keys(Rabbit.prototype).length);      // 0 (sanalmaydi)

let r = new Rabbit();
console.log(r.constructor === Rabbit);        // true (prototipdan)
console.log(r.hasOwnProperty("constructor")); // false''',
                "out": '''true
0
true
false''',
            }),

            ('h', 'constructor kafolatlanmaydi'),
            ('p', "JavaScript `constructor` ning to'g'rıligini **kafolatlamaydi**. Sukut prototipnı **to'liq qayta yozsak** (`F.prototype = {...}`), `constructor` **yo'qoladi** va zanjirdan `Object.prototype.constructor` (ya'ni `Object`) topiladi."),
            ("code", {
                "code": '''function Rabbit() {}
Rabbit.prototype = { jumps: true };   // constructor yo'qoldi

let r = new Rabbit();
console.log(r.constructor === Rabbit);   // false
console.log(r.constructor === Object);   // true (zanjirdan)''',
                "out": '''false
true''',
            }),

            ('h', 'constructor ni saqlab qolish'),
            ('p', "To'g'rı `constructor` nı saqlash uchun prototipnı **to'liq qayta yozmasdan** xususiyat **qo'shamız**, yoki qayta yozganda `constructor` nı **o'zimiz qaytaramız**. (Oddiy obyektda `prototype` — oddiy xususiyat; strelkada `prototype` **yo'q**.)"),
            ("code", {
                "code": '''function Rabbit() {}
Rabbit.prototype.jumps = true;   // qo'shdik, qayta yozmadik
console.log(new Rabbit().constructor === Rabbit);   // true

function Hare() {}
Hare.prototype = { jumps: true, constructor: Hare };   // qaytardik
console.log(new Hare().constructor === Hare);          // true

let arrow = () => {};
console.log(arrow.prototype);   // undefined''',
                "out": '''true
true
undefined''',
            }),

            ('summary', [
                "**`F.prototype`** (`[[Prototype]]` bilan adashtirmang) — `new F()` yangi obyektning `[[Prototype]]` ini o'rnatadı.",
                "`F.prototype` **faqat `new F` paytida** ishlatiladi; qiymatı obyekt yoki `null` bo'lishı kerak.",
                "Sukut bo'yicha har funksiyada `F.prototype = { constructor: F }` (sanalmaydi).",
                "`obj.constructor` orqalı konstruktornı olιsh mumkin — lekin JS unı **kafolatlamaydı**.",
                "Prototipnı to'liq qayta yozsang `constructor` yo'qoladi — **qo'shιb** o'zgartır yoki `constructor` nı qaytar.",
            ]),
        ],
        "exercises": [
            ("`new F()` yangi obyekt `[[Prototype]]` ini qayerdan oladı?", ['F.prototype', 'prototype']),
            ("`F.prototype` qachon ishlatiladi?", ['new F paytida', 'new', 'new F chaqirilganda']),
            ("Sukut prototipda qanday xususiyat bor?", ['constructor']),
            ("`obj.constructor` nimani qaytarادı?", ['konstruktor funksiyani', 'konstruktorni', 'F']),
            ("Strelkada `prototype` bormı?", ["yo'q", 'yoq', 'undefined']),
        ],
        "quiz": [
            ("`F.prototype` nima?", ['F ning oddiy xususiyatı', 'Obyektning [[Prototype]] i', 'Metod', 'Global'], "Aralashtirmang."),
            ("`new F()` `F.prototype` nı qayerga yozadı?", ['Yangi obyekt [[Prototype]] iga', 'Global', 'Hech qayerga', 'window'], "new."),
            ("`F.prototype` qachon ishlatiladi?", ['Faqat new F paytida', 'Doim', 'O\'qishda', 'Hech qachon'], "new."),
            ("Sukut `F.prototype`?", ['{ constructor: F }', 'Bo\'sh', 'null', 'undefined'], "constructor."),
            ("`constructor` sanaladımı?", ["Yo'q (enumerable: false)", 'Ha', 'Ba\'zan', 'Doim'], "Yashirin."),
            ("Prototipnı to'liq qayta yozsak `constructor`?", ['Yo\'qoladi', 'Saqlanadı', 'Xato', 'null'], "Yangi obyekt."),
            ("`r.constructor` prototip qayta yozilsa?", ['Object (zanjirdan)', 'Rabbit', 'undefined', 'Xato'], "Yo'qolgan."),
            ("Strelkalι funksiyada `prototype`?", ['undefined (yo\'q)', 'Bo\'sh obyekt', 'null', 'constructor'], "Yo'q."),
        ],
    },
]

HOMEWORK = [
    "1) `Rabbit.prototype = animal` qilıb, `new Rabbit()` meros olishini tekshiring.",
    "2) Prototipnı to'liq qayta yozıb, `constructor` yo'qolishini ko'ring.",
    "3) `constructor: Rabbit` nı qaytarıb, to'g'rilab qo'ying.",
]

EXTRA = [
    ("`F.prototype` qiymatı nima bo'lا oladı?", ['Obyekt yoki null', 'Istalgan', 'Faqat obyekt', 'Son'], "Qolgani e'tiborsız."),
    ("`new rabbit.constructor()` nima qiladı?", ['Shunday obyekt yaratadı', 'Xato', 'null', 'Prototip'], "Konstruktordan."),
    ("`Object.keys(Rabbit.prototype).length`?", ['0 (constructor sanalmaydi)', '1', '2', 'Xato'], "Yashirin."),
    ("`r.hasOwnProperty('constructor')`?", ['false (meros)', 'true', 'Xato', 'undefined'], "Prototipdan."),
    ("Prototipnı qanday xavfsız to'ldirιsh?", ['Xususiyat qo\'shιsh', 'To\'liq qayta yozιsh', 'O\'chirιsh', 'null qilιsh'], "constructor saqlanadı."),
]
