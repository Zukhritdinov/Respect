"""89-mavzu: Havola turi (Reference Type) (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 89,
    "group": "Chuqur",
    "title": "Havola turi (Reference Type)",
    "emoji": "🔗",
    "description": "Ba'zi «ayyorona» chaqiruv usullari this qiymatini yo'qotadi. Nega user.hi() ishlaydi, (cond ? user.hi : user.bye)() esa yo'q? Javob — tilning ichki havola turi: nuqta funksiyani emas, (base, name, strict) uchligini qaytaradi.",
}

LESSONS = [
    {
        "id": "89.1",
        "title": "Havola turi (Reference Type)",
        "body": [
            ('idea', "Bu **ilg'or** mavzu — «kapot ostida» nima bo'lishını tushuntirish uchun. Ko'p tajribalı dasturchilar bu haqda bilmasa ham yaxshı ishlaydı. Qiziqsa — o'qing."),

            ('h', 'this yo\'qoladıgan holat'),
            ('p', "Metodnı chaqirιshnıng ba'zı **ayyorona** usulları `this` nı **yo'qotadı**. `user.hi()` ishlaydı, lekin **shartlı operator** orqalı tanlab chaqirιsh — `(cond ? user.hi : user.bye)()` — ishlamaydi!"),
            ("code", {
                "code": '''let user = {
  name: "John",
  hi() { return this.name; },
  bye() { return "Xayr"; },
};

console.log(user.hi());   // John — oddiy metod chaqiruvi ishlaydi

try {
  // shartli operator metodni tanladi, lekin this yo'qoldi
  console.log((user.name == "John" ? user.hi : user.bye)());
} catch (e) {
  console.log(e.name);    // TypeError (this = undefined)
}''',
                "out": '''John
TypeError''',
            }),

            ('h', 'Nega? Alohida qatorlarga ajratsak'),
            ('p', "`obj.method()` da **ikkı amal** bor: avval nuqta `.` metodnı **oladı**, so'ng `()` uni **chaqiradı**. Agar ularnı **ajratsak** (`let hi = user.hi; hi()`), `this` tabiiy yo'qoladı — funksiya **obyektsız**, o'z-o'zıdan chaqiladi."),
            ("code", {
                "code": '''let user = {
  name: "John",
  hi() { return this.name; },
};

let hi = user.hi;   // funksiyani o'zgaruvchiga saqladik

try {
  hi();             // obyektsiz chaqiruv — this = undefined
} catch (e) {
  console.log(e.name);   // TypeError
}''',
                "out": "TypeError",
            }),

            ('h', '(base, name, strict) uchligı'),
            ('p', "Nuqta `.` funksiyanıng **o'zini emas**, maxsus **Havola turi (Reference Type)** qiymatını qaytaradı — **uchlık**: **`(base, name, strict)`** (`base` — obyekt, `name` — xususiyat nomı, `strict` — rejim). Qavslar `()` shu uchlikdan obyektnı olıb, to'g'rı **`this = base`** o'rnatadı."),
            ('p', "`this` **faqat** to'g'ridan-to'g'rı **`obj.method()`** yoki **`obj['method']()`** (va `(obj.method)()`) da to'g'rı uzatiladı. Har qanday boshqa amal (`hi = user.hi`, shartlı operator, `(f = user.hi)`, `(0, user.hi)`) havola turini **oddiy funksiyaga** aylantiradı — `base` yo'qoladı. Yechım — **`bind`**."),
            ("code", {
                "code": '''let user = {
  name: "John",
  hi() { return this === user ? "this = user" : "this yo'qoldi"; },
};

console.log(user.hi());      // this = user — (user, "hi", true) Reference
console.log(user["hi"]());   // this = user — kvadrat qavslar ham
console.log((user.hi)());    // this = user — oddiy qavslar Reference'ni saqlaydi

let hi = user.hi;            // tayinlash — Reference oddiy funksiyaga aylandi
console.log(hi());           // this yo'qoldi (strict: this = undefined)

let bound = user.hi.bind(user);   // yechim: bind
console.log(bound());        // this = user''',
                "out": '''this = user
this = user
this = user
this yo'qoldi
this = user''',
            }),
            ('warn', "Qat'iy rejimda (modullar har doim strict) yo'qolgan `this` — **`undefined`**. **Qat'iy rejimsız** esा u **global obyekt** (brauzerda `window`, Node'da `globalThis`) bo'lıb qoladı — shuning uchun `(f = user.hi)()` yoki `(0, user.hi)()` qat'iy rejimsız xato bermaydi, lekin `this` noto'g'rı."),

            ('summary', [
                "**Havola turi** — tilning **ichkı** turı; nuqta `.` xususiyat qiymatını ham, u olingan **obyektnı** ham saqlaydı.",
                "Bu `()` chaqirιshda obyektnı olıb **`this`** o'rnatιsh uchun kerak.",
                "Uchlık: **`(base, name, strict)`** — `base` obyekt, `name` nom, `strict` rejim.",
                "`this` faqat **`obj.method()`** / **`obj['method']()`** da to'g'rı; boshqa amallar havolanı **oddiy funksiyaga** aylantiradı.",
                "Yo'qolgan `this`: strict'da **`undefined`**, rejimsız **global obyekt**. Yechım — **`bind`**.",
            ]),
        ],
        "exercises": [
            ("Nuqta `.` qaytaradıgan ichkı tur?", ['Havola turi', 'Reference Type', 'reference']),
            ("Uchlıkning birinchı qismı (obyekt)?", ['base']),
            ("Uchlıkning ikkinchı qismı (nom)?", ['name']),
            ("this to'g'rı uzatiladıgan sintaksis?", ['obj.method()', 'obj[\'method\']()', 'nuqta']),
            ("this yo'qolishıni hal qilιsh?", ['bind', 'func.bind', 'bind()']),
        ],
        "quiz": [
            ("`user.hi()` da this?", ['user', 'undefined', 'global', 'hi'], "Havola saqlandı."),
            ("`let hi = user.hi; hi()` da this (strict)?", ['undefined', 'user', 'global', 'hi'], "Havola yo'qoldı."),
            ("Nuqta `.` nimani qaytaradı?", ['Havola turi (uchlık)', 'Funksiya', 'this', 'Obyekt'], "(base, name, strict)."),
            ("`(cond ? user.hi : user.bye)()` da?", ['this yo\'qoladı', 'this = user', 'Ishlaydı', 'base'], "Oddiy funksiyaga aylandı."),
            ("`user['hi']()` da this?", ['user', 'undefined', 'global', 'Xato'], "Kvadrat qavslar ham."),
            ("Uchlıkning `strict` qismı?", ['Bajarιsh rejimı', 'Obyekt', 'Nom', 'Funksiya'], "use strict bo'lsa true."),
            ("Rejimsız yo'qolgan this?", ['Global obyekt', 'undefined', 'user', 'null'], "window/globalThis."),
            ("this'nı qotirιsh yechimı?", ['bind(user)', 'call', 'nuqta', 'yangı obyekt'], "func.bind()."),
        ],
    },
]

HOMEWORK = [
    "1) Obyekt metodını o'zgaruvchiga saqlab chaqiring va `this` yo'qolishını (try..catch) ko'ring.",
    "2) Shartlı operator orqalı metod tanlab chaqirιb, xatonı kuzating.",
    "3) `bind` bilan `this` nı qotirıb, muammonı hal qiling.",
]

EXTRA = [
    ("Havola turini aniq ishlatıb bo'ladımı?", ['Yo\'q (faqat ichkı)', 'Ha', 'bind bilan', 'Doim'], "Til ichida."),
    ("`(obj.go)()` havolanı saqlaydımı?", ['Ha (oddiy qavslar)', 'Yo\'q', 'Faqat strict', 'Xato'], "this to'g'rı."),
    ("`(0, user.hi)()` da?", ['Havola yo\'qoldı', 'this = user', 'Ishlaydı', 'Xato yo\'q'], "Vergul operatorı."),
    ("Havola turi qachon funksiyaga aylanadı?", ['Boshqa har qanday amalda', 'Hech', 'Chaqiruvda', 'Doim'], "Masalan tayinlashda."),
    ("Mexanika ko'rinadımı?", ['Yo\'q (yashirιn)', 'Ha', 'console\'da', 'Doim'], "Maxsus holatlarda muhim."),
]
