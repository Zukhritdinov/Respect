"""40-mavzu: JavaScript xususiyatlari (takrorlash) — eski interaktiv mavzudan ko'chirilgan. STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 40,
    "group": "Fundamental",
    "title": "JavaScript xususiyatlari (takrorlash)",
    "emoji": "🗺️",
    "description": "Fundamental darajani yakunlovchi takrorlash: kod tuzilishi, qat'iy rejim, o'zgaruvchilar va turlar, muloqot, operatorlar, taqqoslash, sikllar, switch va funksiyalar — eng nozik joylarga urg'u bilan.",
}

LESSONS = [
    {
        "id": "40.1",
        "title": "JavaScript xususiyatlari (takrorlash)",
        "body": [
            ('h', 'Kod tuzilishi va qat\'iy rejim'),
            ('p', "Instruksiyalar `;` bilan ajratiladi; qator ko'chishi ham ajratgich (ASI), lekin **har doim emas** — masalan keyingi qator `[` bilan boshlansa. Shuning uchun `;` qo'yib turing. Barcha skriptlarni **`\"use strict\"`** bilan boshlang — zamonaviy xatti-harakat uchun (klass/modullar uni avtomatik yoqadi)."),
            ("code", {
                "run": False,
                "code": '''"use strict";
let ok = 1;
notDeclared = 5;   // ReferenceError - e'lon qilinmagan''',
                "out": "❌ ReferenceError: notDeclared is not defined",
            }),

            ('h', "O'zgaruvchilar va 8 ta tur"),
            ('p', "E'lon: `let`, `const` (o'zgarmas), `var` (eskirgan). O'zgaruvchilar **dinamik** — istalgan qiymat saqlaydি. **8 tur**: `number`, `bigint`, `string`, `boolean`, `null`, `undefined`, `object`, `symbol`. `typeof` turni qaytaradি, ikki istisno bilan: `typeof null == \"object\"` (xato), `typeof function(){} == \"function\"`."),
            ("code", {
                "code": '''let x = 5;
x = "Vasya";   // dinamik tiplash - xato emas
console.log(typeof x, typeof 10n, typeof true);
console.log(typeof null);           // "object" - tildagi xato
console.log(typeof function(){});   // "function"''',
                "out": '''string bigint boolean
object
function''',
            }),

            ('h', 'Operatorlar va taqqoslash'),
            ('p', "Arifmetika: `* + - / % **`; binar `+` satrni **birlashtiradi**. Mantiqiy `&&`/`||` — **qisqartirilgan hisoblash** (to'xtagan qiymatni qaytaradি), `??` — birinchi aniqlangan. Taqqoslashda `==` turlarni songa aylantiradi (`0 == false` → true); **`===`** aylantirmaydi; `null`/`undefined` faqat bir-biriga `==` teng."),
            ("code", {
                "code": '''console.log('1' + 2, 7 % 3, 2 ** 10);   // 12 1 1024
console.log(0 || "std", 1 && "ikki", 0 ?? "std"); // std ikki 0
console.log(0 == false, 0 === false);   // true false
console.log(null == undefined, null == 0); // true false''',
                "out": '''12 1 1024
std ikki 0
true false
true false''',
            }),

            ('h', 'Sikllar va switch'),
            ('p', "Uch sikl: **`while`** (shart oldin), **`do..while`** (keyin), **`for(;;)`**. `break` — sikldan, `continue` — keyingi iteratsiyaga. **`switch`** ko'p `if` ni almashtirادi, **qat'iy (`===`)** solishtiradი."),
            ("code", {
                "code": '''for (let k = 0; k < 5; k++) {
  if (k == 1) continue;   // 1 ni o'tkazadi
  if (k == 3) break;      // 3 da to'xtaydi
  console.log("for", k);  // 0, 2
}''',
                "out": '''for 0
for 2''',
            }),

            ('h', 'Funksiyalar'),
            ('p', "Uch usul: **Function Declaration** (`function f(){}`, e'londan oldin ham ko'rinadi), **Function Expression** (`let f = function(){}`), **strelkali** (`(a,b) => a+b`; `{}` bilan `return` kerak). Lokal o'zgaruvchilar faqat funksiya ichida; standart parametr `=` bilan; `return` yo'q bo'lsa — `undefined`."),
            ("code", {
                "code": '''function sum(a, b) { return a + b; }
let sum2 = (a, b) => a + b;
function greet(name = "Mehmon") { return "Salom, " + name; }

console.log(sum(1, 2), sum2(1, 2));
console.log(greet(), greet("Ali"));''',
                "out": '''3 3
Salom, Mehmon Salom, Ali''',
            }),

            ('idea', "Bu — **Fundamental** darajaning yakuni. Keyin kod sifati (debug, uslub, izohlar, testlash) va so'ng **Amaliy daraja** — obyektlardan boshlab — JavaScript'ning chuqurroq imkoniyatlari."),
            ('summary', [
                "`;` va `\"use strict\"` — kodni ishonchli va zamonaviy qiladި.",
                "8 tur; `typeof null == \"object\"` — tildagi xato.",
                "`&&`/`||` qisqartirilgan hisoblash; `??` — aniqlangan; `===` turni aylantirmaydi.",
                "`while`/`do..while`/`for`; `break`/`continue`; `switch` — qat'iy `===`.",
                "Funksiya: Declaration / Expression / strelkali; `return`siz — `undefined`.",
            ]),
        ],
        "exercises": [
            ("JavaScript'da nechta asosiy ma'lumot turi bor?", ['8', 'sakkiz']),
            ("`===` turni aylantirادimi? (ha/yo'q)", ["yo'q", 'yoq']),
            ("`continue` nima qiladি? (qisqa)", ['keyingi iteratsiyaga o`tadi', 'keyingi iteratsiya', 'iteratsiya']),
            ("`return`siz funksiya nima qaytaradি?", ['undefined']),
            ("Fundamental'dan keyingi daraja nomi?", ['Amaliy', 'Amaliy daraja']),
        ],
        "quiz": [
            ("ASI (avtomatik `;`) har doim ishlaydimi?", ["Yo'q — masalan [ bilan boshlansa", 'Ha', 'Hech qachon', 'Faqat strictda'], "Har doim emas."),
            ("`typeof null` natijasi?", ['object', 'null', 'undefined', 'object null'], "Tildagi xato."),
            ("`0 == false` natijasi?", ['true', 'false', 'NaN', 'Xato'], "== aylantirادi."),
            ("`0 === false` natijasi?", ['false', 'true', 'NaN', 'Xato'], "Turlar har xil."),
            ("`null == undefined`?", ['true', 'false', 'NaN', 'Xato'], "Faqat bir-biriga."),
            ("Qaysi sikl shartni keyin tekshiradி?", ['do..while', 'while', 'for', 'switch'], "Tana oldın."),
            ("`switch` qanday tenglık ishlatadი?", ['Qat\'iy ===', 'Oddiy ==', 'Taxminiy', 'Yo\'q'], "==="),
            ("Strelkali funksiyada `{}` bo'lsa?", ['return kerak', 'Avtomatık qaytadი', 'Xato', 'undefined doim'], "return majburiy."),
        ],
    },
]

HOMEWORK = [
    "1) Har bir ma'lumot turiga bitta misol yozib, `typeof` bilan tekshiring.",
    "2) `&&`, `||`, `??` farqını bitta misolda ko'rsating.",
    "3) `for` siklda `break` va `continue` ni birga ishlatıb, natijaنi kuzating.",
]

EXTRA = [
    ("`\"use strict\"` qayerda turishi kerak?", ['Skript/funksiya boshida', 'Oxirida', 'Istalgan joyda', 'Har qatorda'], "Birinchı qator."),
    ("`typeof function(){}` natijasi?", ['function', 'object', 'undefined', 'callable'], "Funksiya uchun."),
    ("Qisqartirılgan hisoblashni qaysი operatorlar ishlatadი?", ['&& va ||', '+ va -', '== va ===', '% va **'], "Mantıqiy."),
    ("`break` nima qiladি?", ['Sikldan chiqadi', 'Keyingi iteratsiyaga', 'Funksiyادan', 'Hech narsa'], "Sikldan."),
    ("Funksiya e'londan oldın chaqirsa (Declaration)?", ['Ishlaydि (hoisting)', 'ReferenceError', 'undefined', 'Xato'], "Oldın yaratiladi."),
]
