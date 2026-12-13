"""26-mavzu: O'zgaruvchilar (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 26,
    "group": "Fundamental",
    "title": "O'zgaruvchilar",
    "emoji": "📦",
    "description": "Ma'lumot saqlaydigan «nomlangan qutilar»: let, eskirgan var va const, qiymat berish va nusxalash, o'zgaruvchi nomlari qoidalari va yaxshi nom tanlash.",
}

LESSONS = [
    {
        "id": "26.1",
        "title": "O'zgaruvchilar",
        "body": [
            ('h', "O'zgaruvchi nima?"),
            ('p', "**O'zgaruvchi** (variable) — ma'lumot uchun «nomlangan ombor». JavaScript'da o'zgaruvchi yaratish (e'lon qilish) uchun `let` kalit so'zi ishlatiladi. `let message;` — «message» nomli o'zgaruvchi yaratadi. Unga **tayinlash operatori** `=` yordamida qiymat beriladi. Qiymat o'zgaruvchi bilan bog'langan xotirada saqlanadi; unga nom orqali murojaat qilamiz."),
            ("code", {
                "files": {'index.html': '<p>let.</p>'},
                "code": '''let message;        // e'lon qilish - "message" nomli quti yaratildi
message = 'Hello!';  // qiymat berish - qutiga 'Hello!' solindi
alert(message);      // qutidagi qiymatni olamiz''',
                "out": "[alert] Hello!",
            }),
            ('p', "Qisqalik uchun e'lon va qiymatni bir qatorda birlashtirish mumkin: `let message = 'Hello!';`. Bir qatorda bir nechta o'zgaruvchi ham e'lon qilsa bo'ladi, lekin **tavsiya etilmaydi** — o'qish oson bo'lishi uchun har birini alohida qatorda yozing."),
            ("code", {
                "code": '''let user = 'John';
let age = 25;
let text = 'Salom';
console.log(user, age, text);''',
                "out": "John 25 Salom",
            }),
            ('tip', "Eski skriptlarda `let` o'rniga `var` ni ham uchratasiz — bu **eskirgan** usul; `let` ga deyarli o'xshaydi, lekin nozik farqlari bor (keyingi bobda)."),

            ('h', "Nusxalash — «quti» o'xshatishi"),
            ('p', "O'zgaruvchini ustiga nom yozilgan **quti** deb tasavvur qiling. Qiymat o'zgarsa, eski ma'lumot olib tashlanadi va o'rniga yangisi solinadi. Ikki o'zgaruvchi e'lon qilib, birining qiymatini ikkinchisiga **nusxalash** mumkin:"),
            ("code", {
                "files": {'index.html': '<p>Nusxa.</p>'},
                "code": '''let hello = 'Hello world!';
let copy;
copy = hello;       // qiymat hello dan copy ga nusxalandi

alert(hello);       // Hello world!
alert(copy);        // Hello world! - ikkala qutida bir xil ma'lumot''',
                "out": '''[alert] Hello world!
[alert] Hello world!''',
            }),

            ('h', "Qayta e'lon qilish — xato"),
            ('p', "O'zgaruvchi faqat **bir marta** e'lon qilinadi. Xuddi o'sha o'zgaruvchini `let` bilan qayta e'lon qilish — xato. Keyingi murojaatlarda `let` siz ishlating."),
            ("code", {
                "run": False,
                "code": '''let message = "Bu";
let message = "Boshqa";   // SyntaxError''',
                "out": "❌ SyntaxError: Identifier 'message' has already been declared",
            }),

            ('h', "O'zgaruvchi nomlari"),
            ('p', "Nomga ikki cheklov bor: (1) faqat **harflar, raqamlar, `$` va `_`**; (2) birinchi belgi **raqam bo'lmasligi** kerak. Bir nechta so'zdan iborat nomda odatda **camelCase** ishlatiladi: `myVeryLongName`. `$` va `_` — oddiy belgilar, alohida ma'nosi yo'q. **Registr muhim**: `apple` va `APPLE` — ikki xil o'zgaruvchi."),
            ("code", {
                "files": {'index.html': '<p>Nomlar.</p>'},
                "code": '''let $ = 1;      // "$" nomli o'zgaruvchi
let _ = 2;      // "_" nomli o'zgaruvchi
alert($ + _);   // 3

let apple = "olma";
let APPLE = "OLMA";   // apple va APPLE - ikki xil''',
                "out": "[alert] 3",
            }),
            ('warn', "**Zaxiralangan so'zlar** (`let`, `class`, `return`, `function` ...) nom bo'la olmaydi — ularni tilning o'zi ishlatadi. Nolotin harflar (kirill, ieroglif) texnik ruxsat, lekin tavsiya etilmaydi — ingliz nomlari xalqaro an'ana."),
            ("code", {
                "run": False,
                "code": '''let let = 5;      // "let" - zaxiralangan so'z
let return = 5;   // "return" ham''',
                "out": "❌ SyntaxError: let is disallowed as a lexically bound name",
            }),

            ('h', "Konstantalar — const"),
            ('p', "O'zgarmas qiymat uchun `let` o'rniga `const` ishlatiladi. `const` bilan e'lon qilingan o'zgaruvchini **qayta yozib bo'lmaydi** — urinish xato beradi. Dasturchi qiymat hech qachon o'zgarmasligiga ishonsa, `const` bilan buni kafolatlaydi."),
            ("code", {
                "run": False,
                "code": '''const myBirthday = '18.04.1982';
console.log(myBirthday);

myBirthday = '01.01.2001';   // xato!''',
                "out": "❌ TypeError: Assignment to constant variable.",
            }),
            ('p', "**KATTA_HARFLI konstantalar** — skript ishlashidan oldin ma'lum, «qattiq kodlangan» qiymatlar uchun taxallus. Ularni eslab qolish va o'qish oson, xato qilish qiyin:"),
            ("code", {
                "code": '''const COLOR_RED = "#F00";
const COLOR_ORANGE = "#FF7F00";

let color = COLOR_ORANGE;
console.log(color);   // #FF7F00''',
                "out": "#FF7F00",
            }),

            ('h', "To'g'ri nom o'ylab toping"),
            ('p', "Nom aniq ma'noga ega bo'lib, ichida qanday ma'lumot borligini aytib tursin. `userName`, `shoppingCart` kabi o'qiladigan nomlar ishlating; `a`, `data`, `value` kabi hech narsa demaydigan nomlardan qoching. Qo'shimcha o'zgaruvchi — yaxshilik: bitta qutiga turli narsa solgan dasturchi debugda o'n barobar ko'p yo'qotadi."),
            ("code", {
                "code": '''// Yomon: nima saqlanishi noma'lum
let a = "Ali";
let x2 = ["olma", "non"];

// Yaxshi: darhol tushunarli
let userName = "Ali";
let shoppingCart = ["olma", "non"];
console.log(userName, shoppingCart);''',
                "out": "Ali [ 'olma', 'non' ]",
            }),

            ('summary', [
                "`let` — zamonaviy e'lon usuli; `var` — eskirgan; `const` — o'zgarmas qiymat.",
                "Qiymat `=` bilan beriladi; nusxalash qiymatni boshqa qutiga ko'chiradi.",
                "O'zgaruvchi **bir marta** e'lon qilinadi; `const` ni qayta yozib bo'lmaydi.",
                "Nom: harf/raqam/`$`/`_`, raqam bilan boshlanmaydi, registr muhim, camelCase.",
                "Nomlar aniq va tushunarli bo'lsin.",
            ]),
        ],
        "exercises": [
            ("Zamonaviy e'lon uchun qaysi kalit so'z ishlatiladi?", ['let']),
            ("O'zgarmas qiymat uchun qaysi kalit so'z?", ['const']),
            ("Qiymat berish operatori?", ['=']),
            ("Bir nechta so'zli nom uchun uslub (bitta so'z)?", ['camelCase', 'camel case']),
            ("`apple` va `APPLE` — bir xil o'zgaruvchimi? (ha/yo'q)", ["yo'q", 'yoq', 'yo`q']),
        ],
        "quiz": [
            ("O'zgaruvchi nima?", ["Ma'lumot uchun «nomlangan ombor»", 'Funksiya turi', 'HTML teg', 'Izoh turi'], "Nomlangan ombor."),
            ("Zamonaviy JavaScript'da o'zgaruvchi qaysi so'z bilan yaratiladi?", ['let', 'make', 'new', 'variable'], "let."),
            ("Qiymat qaysi operator bilan yoziladi?", ['=', '==', ':', '=>'], "Tayinlash."),
            ("Bir qatorda ko'p o'zgaruvchi tavsiya etiladimi?", ["Yo'q — har birini alohida qatorda yozish yaxshiroq", 'Ha, doim', 'Faqat 3 tadan ko\'p bo\'lsa', 'Mumkin emas'], "Alohida qator."),
            ("`var` haqida to'g'ri gap?", ['Eskirgan usul — let ga o\'xshaydi, nozik farqlari bor', 'Zamonaviy usul', 'Konstanta yaratadi', 'Faqat sonlar uchun'], "Eskirgan."),
            ("O'zgaruvchini `let` bilan qayta e'lon qilsa?", ['SyntaxError', 'Ishlaydi', 'Qiymatni o\'chiradi', 'Ogohlantirish'], "Bir marta."),
            ("`const` qiymatini qayta yozsa?", ['TypeError — o\'zgartirib bo\'lmaydi', 'Ishlaydi', 'undefined', 'Yangi quti'], "O'zgarmas."),
            ("Qaysi nom noto'g'ri?", ['1a', 'userName', '$price', '_temp'], "Raqam bilan boshlandi."),
        ],
    },
]

HOMEWORK = [
    "1) `let` bilan uchta o'zgaruvchi (ism, yosh, shahar) yaratib, konsolga chiqaring.",
    "2) Bir o'zgaruvchi qiymatini ikkinchisiga nusxalab, ikkalasini ko'rsating.",
    "3) `const` bilan konstanta yaratib, uni qayta yozishga urinib, xatoni ko'ring.",
]

EXTRA = [
    ("O'zgaruvchini qayta `let` bilan e'lon qilsa nima bo'ladi?", ['SyntaxError', 'Ishlayveradi', 'undefined', 'null'], "Bir marta."),
    ("camelCase qaysi nom?", ['myVeryLongName', 'my-very-long-name', 'MY_VERY_LONG', 'my very long'], "Tuya yozuvi."),
    ("Nom birinchi belgisi nima bo'la olmaydi?", ['Raqam', 'Harf', '$', '_'], "Raqam bilan emas."),
    ("KATTA_HARFLI nom odatda nimani bildiradi?", ['Qattiq kodlangan konstanta', 'Global funksiya', 'Xato', 'Massiv'], "Konstanta."),
    ("`apple` va `Apple`?", ['Ikki xil o\'zgaruvchi (registr muhim)', 'Bir xil', 'Xato', 'Faqat birinchisi ishlaydi'], "Registr muhim."),
]
