"""58-mavzu: Xususiyat bayroqlari va deskriptorlari (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 58,
    "group": "Chuqur",
    "title": "Xususiyat bayroqlari va deskriptorlari",
    "emoji": "🎛️",
    "description": "Obyekt xususiyatining qiymatidan tashqari uchta yashirin bayrog'i bor: writable, enumerable, configurable. Ularni Object.getOwnPropertyDescriptor bilan o'qish, Object.defineProperty bilan o'zgartirish, obyektni esa preventExtensions / seal / freeze bilan «muhrlash».",
}

LESSONS = [
    {
        "id": "58.1",
        "title": "Xususiyat bayroqlari va deskriptorlari",
        "body": [
            ('h', 'Uch bayroq va deskriptor'),
            ('p', "Obyekt xususiyatı — shunchakı «kalit-qiymat» emas. `value` dan tashqarı **uchta yashirin bayrog'ı** bor: **`writable`** (o'zgartirish mumkinmi), **`enumerable`** (sikllarda sanaladımı), **`configurable`** (o'chirısh/bayroqlarnı o'zgartirısh mumkinmi). «Oddiy usulda» yaratilganda uchalası ham `true`. **`Object.getOwnPropertyDescriptor(obj, prop)`** ularnı o'qiydı."),
            ("code", {
                "code": '''let user = { name: "John" };
let d = Object.getOwnPropertyDescriptor(user, "name");
console.log(JSON.stringify(d));''',
                "out": '{"value":"John","writable":true,"enumerable":true,"configurable":true}',
            }),

            ('h', 'Object.defineProperty'),
            ('p', "**`Object.defineProperty(obj, prop, descriptor)`** bayroqlarnı o'zgartiradı yoki yangi xususiyat yaratadı. **Yangi** xususiyatda ko'rsatilmagan bayroq **`false`** bo'ladı (oddiy yaratishdan farqlı). Masalan `writable: false` → faqat o'qish uchun: qat'iy rejimda yozısh `TypeError` beradı (qat'iysız — jimgina e'tiborsız qoldiriladi)."),
            ("code", {
                "code": '''"use strict";
let user = { name: "John" };
Object.defineProperty(user, "name", { writable: false });
try { user.name = "Pete"; }
catch (e) { console.log(e.constructor.name); }   // TypeError
console.log(user.name);   // John''',
                "out": '''TypeError
John''',
            }),

            ('h', 'enumerable: false'),
            ('p', "**`enumerable: false`** — xususiyat `for..in` va `Object.keys` da **ko'rinmaydi** (lekin ishlab turadı). Masalan o'z `toString` metodimizni sikllardan yashirish uchun."),
            ("code", {
                "code": '''let user = { name: "John", toString() { return this.name; } };
Object.defineProperty(user, "toString", { enumerable: false });
console.log(Object.keys(user));   // ['name'] - toString yashirin
console.log(String(user));        // John - lekin ishlaydi''',
                "out": '''[ 'name' ]
John''',
            }),

            ('h', 'configurable: false'),
            ('p', "**`configurable: false`** — xususiyatnı **o'chirıb bo'lmaydi**, bayroqlarnı o'zgartirıb bo'lmaydi (bir tomonlama yo'l). Masalan `Math.PI` — `writable: false`, `enumerable: false`, `configurable: false`. **Lekin** `configurable: false` o'zı qiymat o'zgartirishga to'sqınlık qilmaydi — buning uchun `writable: false` ham kerak."),
            ("code", {
                "code": '''"use strict";
let user = { name: "John" };
Object.defineProperty(user, "name", { configurable: false });
user.name = "Pete";          // ishlaydi (writable: true)
console.log(user.name);      // Pete
try { delete user.name; }
catch (e) { console.log(e.constructor.name); }   // TypeError''',
                "out": '''Pete
TypeError''',
            }),
            ('idea', "**Yagona istisno**: `configurable: false` bo'lsa ham `writable: true` → `false` qilish **mumkin** (himoyani kuchaytirish), lekin teskarisı — `false` → `true` — **mumkin emas**."),

            ('h', 'defineProperties va klonlash'),
            ('p', "**`Object.defineProperties(obj, {prop1: d1, ...})`** — ko'p xususiyatnı birdan aniqlaydı. **`Object.getOwnPropertyDescriptors(obj)`** — barcha deskriptorlarnı oladı. Birgalikda — xususiyatnı **bayroqları bilan klonlash** (`for..in` bayroqlarni ko'chirmaydi):"),
            ("code", {
                "code": '''let user = {};
Object.defineProperties(user, {
  name: { value: "John", writable: false, enumerable: true },
  surname: { value: "Smith", enumerable: true }
});
let clone = Object.defineProperties({}, Object.getOwnPropertyDescriptors(user));
console.log(clone.name + " " + clone.surname);
console.log(Object.getOwnPropertyDescriptor(clone, "name").writable);   // false''',
                "out": '''John Smith
false''',
            }),

            ('h', 'Obyektni global muhrlash'),
            ('p', "Butun obyektga: **`Object.preventExtensions(obj)`** (yangi xususiyat qo'shib bo'lmaydi), **`Object.seal(obj)`** (qo'shib/o'chirıb bo'lmaydi; `configurable: false`), **`Object.freeze(obj)`** (qo'shib/o'chirıb/o'zgartirıb bo'lmaydi). Tekshirısh: `isExtensible`, `isSealed`, `isFrozen`. (`freeze` **sayoz** — ichki obyektlar muzlatilmaydi.)"),
            ("code", {
                "code": '''"use strict";
let c = { x: 1 };
Object.freeze(c);
try { c.x = 2; }
catch (e) { console.log(e.constructor.name); }   // TypeError
console.log(c.x, Object.isFrozen(c));''',
                "out": '''TypeError
1 true''',
            }),

            ('summary', [
                "Xususiyatda 3 bayroq: **`writable`**, **`enumerable`**, **`configurable`** (oddiy yaratishda `true`).",
                "**`getOwnPropertyDescriptor`** o'qiydı, **`defineProperty`** o'zgartiradı (yangida ko'rsatilmagan → `false`).",
                "`writable: false` — faqat o'qish; `enumerable: false` — sikllarda yashirin; `configurable: false` — o'chirıb/sozlab bo'lmaydi.",
                "**`defineProperties`** + **`getOwnPropertyDescriptors`** — bayroqlar bilan klonlash.",
                "**`freeze`/`seal`/`preventExtensions`** — obyektnı global muhrlash (freeze sayoz).",
            ]),
        ],
        "exercises": [
            ("Xususiyatnı o'zgartirısh mumkinligını qaysı bayroq belgilaydı?", ['writable']),
            ("Sikllarda sanalishini qaysı bayroq belgilaydı?", ['enumerable']),
            ("O'chirısh/sozlashni qaysı bayroq belgilaydı?", ['configurable']),
            ("Bayroqlarnı o'qiydıgan metod?", ['Object.getOwnPropertyDescriptor', 'getOwnPropertyDescriptor']),
            ("Obyektnı to'liq muzlatadıgan metod?", ['Object.freeze', 'freeze']),
        ],
        "quiz": [
            ("Oddiy yaratilgan xususiyatda bayroqlar?", ['Uchalası true', 'Uchalası false', 'Faqat writable', 'Tasodifiy'], "Standart."),
            ("`defineProperty` da ko'rsatilmagan bayroq (yangi)?", ['false', 'true', 'undefined', 'null'], "Standart false."),
            ("`writable: false` ga yozish (strict)?", ['TypeError', 'Ishlaydı', 'undefined', 'null'], "Faqat o'qish."),
            ("`enumerable: false` xususiyat `Object.keys` da?", ['Ko\'rinmaydi', 'Ko\'rinadi', 'Xato', 'null'], "Yashirin."),
            ("`configurable: false` qiymatnı o'zgartirishga?", ['To\'sqınlık qilmaydi (writable kerak)', 'To\'sqınlık qiladı', 'Xato', 'O\'chiradı'], "Faqat config."),
            ("`Math.PI` bayroqları?", ['writable/enum/config false', 'Uchalası true', 'Faqat writable', 'Yo\'q'], "Muhrlangan."),
            ("Bayroqlar bilan klon qanday?", ['defineProperties + getOwnPropertyDescriptors', 'for..in', 'spread', 'Object.assign'], "Deskriptorlar."),
            ("`Object.freeze` sayozmi chuqurmi?", ['Sayoz (ichki obyektlar emas)', 'Chuqur', 'Hech qanday', 'Faqat massiv'], "Deep emas."),
        ],
    },
]

HOMEWORK = [
    "1) `getOwnPropertyDescriptor` bilan xususiyat bayroqlarini o'qing.",
    "2) `defineProperty` bilan `writable: false` xususiyat yaratıb, yozishga urining.",
    "3) `Object.freeze` qilgan obyektga yozıb, natijani kuzating.",
]

EXTRA = [
    ("`defineProperty` xususiyat bo'lsa nima qiladı?", ['Bayroqlarnı yangilaydı', 'Yangi yaratadı', 'O\'chiradı', 'Xato'], "Yangilash."),
    ("`enumerable: false` metod ishlaydımı?", ['Ha - faqat sikllarda yashirin', "Yo'q", 'Xato', 'O\'chadı'], "Joyida."),
    ("`configurable: false` + `writable: true → false`?", ['Mumkin (istisno)', 'Mumkin emas', 'Xato', 'Doim'], "Bir tomonlama."),
    ("`Object.seal` nima qiladı?", ['Qo\'shib/o\'chirıb bo\'lmaydi', 'Hamma narsa', 'Hech narsa', 'Faqat o\'qish'], "configurable false."),
    ("`Object.isFrozen(sealedObj)`?", ['false (muhrlangan, muzlamagan)', 'true', 'Xato', 'undefined'], "Farqlı."),
]
