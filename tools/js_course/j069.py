"""69-mavzu: Klassni tekshirish: «instanceof» (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 69,
    "group": "Chuqur",
    "title": "Klassni tekshirish: «instanceof»",
    "emoji": "🔍",
    "description": "instanceof operatori obyekt berilgan klassga (merosni hisobga olib) tegishli ekanini tekshiradi. Ishlash algoritmi (prototiplar zanjiri, Symbol.hasInstance) va «steroidlardagi typeof» — Object.prototype.toString, Symbol.toStringTag.",
}

LESSONS = [
    {
        "id": "69.1",
        "title": "Klassni tekshirish: «instanceof»",
        "body": [
            ('h', 'instanceof operatorı'),
            ('p', "**`obj instanceof Class`** — obyekt `Class` ga **yoki undan meros oluvchı** klassga tegishlı bo'lsa `true`. Konstruktor funksiyalar va o'rnatilgan klasslar (`Array`...) bilan ham ishlaydı. `Array` `Object` dan meros olgani uchun massiv `Object` ga ham tegishlı."),
            ("code", {
                "code": '''class Rabbit {}
console.log(new Rabbit() instanceof Rabbit);   // true

let arr = [1, 2, 3];
console.log(arr instanceof Array);    // true
console.log(arr instanceof Object);   // true (Array -> Object)''',
                "out": '''true
true
true''',
            }),

            ('h', 'Standart algoritm — prototiplar zanjirı'),
            ('p', "Odatda `instanceof` **prototiplar zanjirını** tekshiradı: `obj.__proto__ === Class.prototype`? keyin `obj.__proto__.__proto__ === Class.prototype`? ... Bittası mos kelsa — `true`. `Class.prototype.isPrototypeOf(obj)` ham xuddı shunı qiladı. **Konstruktorning o'zı qatnashmaydi** — faqat `Class.prototype` muhim."),
            ("code", {
                "code": '''class Animal {}
class Rabbit extends Animal {}
let rabbit = new Rabbit();
console.log(rabbit instanceof Animal);                    // true
console.log(Animal.prototype.isPrototypeOf(rabbit));      // true

function F() {}
let obj = new F();
F.prototype = {};   // prototipnı almashtirdik
console.log(obj instanceof F);   // false (endi mos emas)''',
                "out": '''true
true
false''',
            }),

            ('h', 'Symbol.hasInstance bilan sozlash'),
            ('p', "`Class` da **`static [Symbol.hasInstance](obj)`** bo'lsa, `instanceof` **o'shanı** chaqiradı (`true`/`false`) — prototip zanjirını tekshirmaydi. Bu `instanceof` nı **qo'lda sozlash**."),
            ("code", {
                "code": '''class Eater {
  static [Symbol.hasInstance](obj) { return Boolean(obj.canEat); }
}
console.log({ canEat: true } instanceof Eater);    // true
console.log({} instanceof Eater);                  // false''',
                "out": '''true
false''',
            }),

            ('h', '«Steroidlardagi typeof» — {}.toString'),
            ('p', "`Object.prototype.toString` nı **`call`** bilan istalgan qiymat ustida chaqirsa, **tur**ini beradı: son → `[object Number]`, `null` → `[object Null]`, massiv → `[object Array]`... **`Symbol.toStringTag`** xususiyatı bilan **sozlash** mumkin. Bu `typeof` dan kuchliroq (o'rnatilgan obyektlarnı ham ajratadı)."),
            ("code", {
                "code": '''let s = Object.prototype.toString;
console.log(s.call(123));          // [object Number]
console.log(s.call(null));         // [object Null]
console.log(s.call([]));           // [object Array]
console.log(s.call(new Date()));   // [object Date]

let user = { [Symbol.toStringTag]: "User" };
console.log(s.call(user));         // [object User]''',
                "out": '''[object Number]
[object Null]
[object Array]
[object Date]
[object User]''',
            }),
            ('idea', "Turnı **satr** sifatida olιsh uchun: `Object.prototype.toString.call(v).slice(8, -1)` — `getType(42)` → `\"Number\"`, `getType(null)` → `\"Null\"`, `getType(new Map())` → `\"Map\"`."),

            ('summary', [
                "**`obj instanceof Class`** — merosnı hisobga olıb tegishlılιkni tekshiradı (`true`/`false`).",
                "Standart algoritm — **prototiplar zanjirı** (`Class.prototype.isPrototypeOf(obj)` bilan bir xil); konstruktorning o'zı qatnashmaydi.",
                "**`static [Symbol.hasInstance](obj)`** `instanceof` nı qo'lda sozlaydı.",
                "**`{}.toString.call(v)`** — «steroidlardagi typeof»: `[object Number]`, `[object Array]`...",
                "**`Symbol.toStringTag`** natijanı sozlaydı; `.slice(8,-1)` bilan sof tur satrı.",
            ]),
        ],
        "exercises": [
            ("Obyekt klassga tegishliligını tekshiradıgan operator?", ['instanceof']),
            ("`instanceof` nimani ko'rib chiqadı?", ['prototiplar zanjiri', 'prototiplar zanjirini', 'zanjir']),
            ("`instanceof` ni sozlovchı statik metod?", ['Symbol.hasInstance', '[Symbol.hasInstance]']),
            ("Turnı satr qaytaradıgan metod?", ['Object.prototype.toString', '{}.toString', 'toString']),
            ("toString natijasını sozlovchı xususiyat?", ['Symbol.toStringTag', '[Symbol.toStringTag]']),
        ],
        "quiz": [
            ("`arr instanceof Object` (arr massiv)?", ['true (Array->Object)', 'false', 'Xato', 'undefined'], "Meros."),
            ("`instanceof` standart algoritmı?", ['Prototiplar zanjirı', 'typeof', 'constructor', 'Nom'], "isPrototypeOf."),
            ("`instanceof` da konstruktor qatnashadımı?", ['Yo\'q (faqat prototype)', 'Ha', 'Ba\'zan', 'Doim'], "prototype."),
            ("`Symbol.hasInstance` bo'lsa?", ['O\'sha chaqiriladi', 'Zanjir tekshiriladi', 'Xato', 'undefined'], "Sozlash."),
            ("prototype almashtirilsa `obj instanceof F`?", ['false', 'true', 'Xato', 'undefined'], "Mos emas."),
            ("`{}.toString.call(null)`?", ['[object Null]', 'null', '[object Object]', 'Xato'], "Tur."),
            ("`typeof []` va `{}.toString.call([])`?", ['object va [object Array]', 'Bir xil', 'Array ikkalası', 'Xato'], "toString aniqroq."),
            ("`Symbol.toStringTag=\"User\"`?", ['[object User]', '[object Object]', 'User', 'Xato'], "Sozlangan."),
        ],
    },
]

HOMEWORK = [
    "1) `class Rabbit extends Animal` da `rabbit instanceof Animal` nı tekshiring.",
    "2) `Symbol.hasInstance` bilan `instanceof` nı qo'lda sozlang.",
    "3) `getType(v)` funksiyasını `toString.call(v).slice(8,-1)` bilan yozing.",
]

EXTRA = [
    ("`isPrototypeOf` nima qiladı?", ['Zanjirda borligını tekshiradı', 'Nusxalaydı', 'O\'chiradı', 'Xato'], "instanceof muqobilı."),
    ("`instanceof` qaytaradı?", ['true/false', 'Satr', 'Son', 'Obyekt'], "Mantiqiy."),
    ("`{}.toString` qaytaradı?", ['Satr', 'true/false', 'Son', 'Obyekt'], "[object ...]"),
    ("`typeof` qachon ishlaydı?", ['Primitivlar uchun', 'Obyektlar', 'Klasslar', 'Hamma'], "Satr."),
    ("`instanceof` qachon ideal?", ['Klasslar ierarxiyası', 'Primitivlar', 'Satr olιsh', 'Son'], "Meros."),
]
