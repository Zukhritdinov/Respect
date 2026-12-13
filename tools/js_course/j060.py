"""60-mavzu: Prototip orqali meros olish (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 60,
    "group": "Chuqur",
    "title": "Prototip orqali meros olish",
    "emoji": "🔗",
    "description": "Har bir obyektning yashirin [[Prototype]] havolasi bor — boshqa obyektga yoki null ga. Xususiyat topilmasa, JavaScript uni prototiplar zanjiri bo'ylab qidiradi. __proto__, zanjir, yozish nega prototipga tegmasligi, this qiymati va for..in.",
}

LESSONS = [
    {
        "id": "60.1",
        "title": "Prototip orqali meros olish",
        "body": [
            ('h', '[[Prototype]] va __proto__'),
            ('p', "Har bir obyektda yashirin **`[[Prototype]]`** havolası bor — boshqa obyektga yoki `null` ga. Obyektdan xususiyatni o'qib, u topilmasa, JavaScript uni **prototipdan** oladı. Bunı o'rnatishning bir usulı — **`__proto__`** (literalda ham). Prototipga qo'yilgan obyekt — **«prototip»**, undagı xususiyatlar — **«meros» (inherited)**:"),
            ("code", {
                "code": '''let animal = { eats: true, walk() { return "Animal walk"; } };
let rabbit = { jumps: true, __proto__: animal };
let longEar = { earLength: 10, __proto__: rabbit };

console.log(rabbit.eats);      // true (animal dan)
console.log(longEar.walk());   // Animal walk (zanjirdan)
console.log(longEar.jumps);    // true (rabbit dan)''',
                "out": '''true
Animal walk
true''',
            }),

            ('h', 'Ikki cheklov'),
            ('p', "**Aylana** hosil qilıb bo'lmaydi (`Cyclic __proto__`). `__proto__` **obyekt yoki `null`** bo'lishı kerak — boshqa turlar e'tiborsız qoldiriladi. Va `[[Prototype]]` **faqat bitta** — obyekt ikki obyektdan meros ola olmaydi. Zamonaviy usul: **`Object.getPrototypeOf`/`setPrototypeOf`** (`__proto__` — tarixiy getter/setter)."),
            ("code", {
                "code": '''let a = {};
let b = { __proto__: a };
try { a.__proto__ = b; }               // aylana
catch (e) { console.log(e.constructor.name); }   // TypeError

let c = { __proto__: 5 };              // 5 e'tiborsiz
console.log(Object.getPrototypeOf(c) === Object.prototype);   // true
console.log(Object.getPrototypeOf({ __proto__: null }));      // null''',
                "out": '''TypeError
true
null''',
            }),

            ('h', 'Yozısh prototipdan foydalanmaydi'),
            ('p', "Prototip faqat **o'qish** uchun. **Yozısh/o'chirish** to'g'ridan-to'g'rı **obyektning o'zı** bilan ishlaydı — prototipga tegmaydi. Masalan `rabbit.walk = ...` rabbit ga **o'zining** metodını beradı, animal o'zgarmaydi."),
            ("code", {
                "code": '''let animal = { eats: true, walk() { return "animal"; } };
let rabbit = { __proto__: animal };
rabbit.walk = function() { return "rabbit!"; };   // rabbit ga o'ziniki

console.log(rabbit.walk());                    // rabbit!
console.log(animal.walk());                    // animal (o'zgarmadi)
console.log(rabbit.hasOwnProperty("walk"));    // true''',
                "out": '''rabbit!
animal
true''',
            }),
            ('idea', "**Istisno**: aksessor (`get`/`set`) xususiyatı — yozısh setter **funksiyası** orqalı bajariladı, shuning uchun prototipdagi setter ishga tushadı va holat **chaqiruvchı** obyektda saqlanadı."),

            ('h', '«this» qiymatı'),
            ('p', "**Prototiplar `this` ga ta'sir qilmaydi.** Metod qayerda bo'lishidan qat'i nazar (obyektdami, prototipdami), chaqirilganda `this` — **doim nuqtadan oldingı** obyekt. Shuning uchun meros metod **chaqiruvchı** obyektning holatını o'zgartiradı — metodlar umumiy, holat esa har kimniki:"),
            ("code", {
                "code": '''let animal = {
  walk() { if (!this.isSleeping) return this.name + " walks"; },
  sleep() { this.isSleeping = true; }
};
let rabbit = { name: "Rabbit", __proto__: animal };
rabbit.sleep();                      // this = rabbit
console.log(rabbit.isSleeping);      // true
console.log(animal.isSleeping);      // undefined (prototipga tegmadi)''',
                "out": '''true
undefined''',
            }),

            ('h', 'for..in va hasOwnProperty'),
            ('p', "**`for..in`** o'z **va meros** xususiyatlar bo'ylab yuradı. **`Object.keys`/`values`**, `JSON.stringify` esa faqat **o'z** xususiyatlarni oladı. `in` operatorı va oddiy o'qιsh prototipnı ham ko'radı. Merosnı ajratısh uchun **`obj.hasOwnProperty(key)`** (o'zı sanalmaydi — `Object.prototype` da `enumerable: false`)."),
            ("code", {
                "code": '''let animal = { eats: true };
let rabbit = { jumps: true, __proto__: animal };

for (let k in rabbit) console.log(k);        // jumps, eats
console.log(Object.keys(rabbit));            // [ 'jumps' ]
console.log("eats" in rabbit);               // true
console.log(rabbit.hasOwnProperty("eats"));  // false (meros)''',
                "out": '''jumps
eats
[ 'jumps' ]
true
false''',
            }),

            ('summary', [
                "Har bir obyektda yashirin **`[[Prototype]]`** — boshqa obyekt yoki `null` (`__proto__` yoki `getPrototypeOf`/`setPrototypeOf`).",
                "Xususiyat topilmasa — **prototiplar zanjirı** bo'ylab qidiriladi (o'qιsh uchun).",
                "**Yozısh/o'chirιsh** obyektning o'zıga tegadı, prototipga emas (aksessor — istisno).",
                "Meros metodda **`this` — chaqiruvchı obyekt** (nuqtadan oldingı): metodlar umumiy, holat har kimniki.",
                "**`for..in`** — o'z + meros; `Object.keys`/`values` — faqat o'z; **`hasOwnProperty`** merosnı ajratادı.",
            ]),
        ],
        "exercises": [
            ("Yashirin prototip havolası nomi?", ['[[Prototype]]', '__proto__', 'prototype']),
            ("Prototipnı o'rnatadιgan eski usul?", ['__proto__']),
            ("Prototipnı oladıgan zamonaviy metod?", ['Object.getPrototypeOf', 'getPrototypeOf']),
            ("O'z xususiyatnı tekshiradıgan metod?", ['hasOwnProperty', 'obj.hasOwnProperty']),
            ("Meros metodda `this` nimaga teng?", ['chaqiruvchi obyekt', 'nuqtadan oldingi obyekt', 'nuqtadan oldingi']),
        ],
        "quiz": [
            ("Xususiyat obyektda yo'q bo'lsa?", ['Prototipdan qidiriladi', 'undefined darhol', 'Xato', 'null'], "Zanjir."),
            ("`__proto__` aslida nima?", ['getter/setter (tarixiy)', '[[Prototype]] ning o\'zı', 'Oddiy xususiyat', 'Metod'], "Aksessor."),
            ("`__proto__` qiymatı nima bo'lا oladı?", ['Obyekt yoki null', 'Istalgan tur', 'Faqat obyekt', 'Faqat son'], "Qolgani e'tiborsız."),
            ("Obyekt necha prototipdan meros oladı?", ['Bitta', 'Ikki', 'Cheksız', 'Nol'], "Faqat bitta."),
            ("`rabbit.walk = ...` nima qiladı?", ['rabbit ga o\'ziniki beradı', 'animal nı o\'zgartiradı', 'Xato', 'Prototipga yozadı'], "O'ziga."),
            ("Meros metodda `this`?", ['Chaqiruvchı obyekt', 'Prototip', 'window', 'undefined'], "Nuqtadan oldin."),
            ("`for..in` nimani aylanadı?", ['O\'z + meros', 'Faqat o\'z', 'Faqat meros', 'Hech narsa'], "Ikkalasι."),
            ("`Object.keys(rabbit)` meros kalitnı?", ['Ko\'rsatmaydi', 'Ko\'rsatadi', 'Xato', 'null'], "Faqat o'z."),
        ],
    },
]

HOMEWORK = [
    "1) `animal`, `rabbit`, `longEar` zanjirını `__proto__` bilan tuzing.",
    "2) Meros metodnı chaqirıb, `this` chaqiruvchı obyektga tegishini tekshiring.",
    "3) `for..in` + `hasOwnProperty` bilan o'z va meros kalitlarnı ajrating.",
]

EXTRA = [
    ("`Object.getPrototypeOf(obj)` nima qaytaradı?", ['obj ning prototipı', 'obj ning o\'zı', 'null doim', 'Xato'], "Zamonaviy o'qιsh."),
    ("Aylana `__proto__`?", ['TypeError (Cyclic)', 'Ishlaydı', 'null', 'undefined'], "Cheklov."),
    ("Aksessor xususiyatga yozιsh prototip orqalι?", ['Setter chaqiriladi', 'Prototipga yozadı', 'Xato', 'E\'tiborsız'], "Istisno."),
    ("`\"eats\" in rabbit` (meros)?", ['true', 'false', 'Xato', 'undefined'], "in prototipnı ko'radı."),
    ("`hasOwnProperty` nega `for..in` da yo'q?", ['enumerable: false', 'O\'chirilgan', 'Xato', 'Yashirin emas'], "Object.prototype."),
]
