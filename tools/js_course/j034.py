"""34-mavzu: Nullish operatorlar: '??', '??=' (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 34,
    "group": "Fundamental",
    "title": "Nullish operatorlar: '??', '??='",
    "emoji": "❓",
    "description": "Nullish birlashtirish operatori ?? — birinchi aniqlangan (null/undefined bo'lmagan) qiymatni tanlaydi; uning || dan farqi (0, \"\", false), ustuvorligi va ??= tayinlash operatori.",
}

LESSONS = [
    {
        "id": "34.1",
        "title": "Nullish operatorlar: '??', '??='",
        "body": [
            ('h', 'Nullish birlashtirish operatori (??)'),
            ('p', "**`??`** (ikki so'roq belgisi) `null` va `undefined` ni bir xil ishlaydि — ularni «**aniqlanmagan**» deymiz, qolganini «**aniqlangan**». `a ?? b` — `a` aniqlangan bo'lsa **`a`** ni, aks holda **`b`** ni qaytaradی. Ya'ni `a` `null`/`undefined` bo'lsa `b`, aks holda `a`. Teng yozuvi: `(a !== null && a !== undefined) ? a : b`."),
            ("code", {
                "code": '''let a = null, b = "zaxira";
console.log(a ?? b);   // "zaxira" - a aniqlanmagan

let c = 0;
console.log(c ?? b);   // 0 - c aniqlangan (null/undefined emas)''',
                "out": '''zaxira
0''',
            }),
            ('p', "Odatda aniqlanmagan o'zgaruvchiga **standart qiymat** berishda ishlatiladi; `??` ketma-ketligi ro'yxatdan **birinchi aniqlangan** qiymatni oladি:"),
            ("code", {
                "code": '''let firstName = null;
let lastName = null;
let nickName = "Superkoder";

console.log(firstName ?? lastName ?? nickName ?? "Anonim"); // Superkoder''',
                "out": "Superkoder",
            }),

            ('h', '|| bilan farqi'),
            ('p', "`||` ham o'xshash, lekin muhim **farq** bor: `||` birinchi **truthy** qiymatni, `??` esa birinchi **aniqlangan** qiymatni qaytaradი. `||` uchun `false`, `0`, `\"\"` ham «yolg'on» — u ularni tashlab yuboradi; `??` esa faqat `null`/`undefined` ni tashlaydi. `0` haqiqiy qiymat bo'lsa (masalan balandlik 0), `??` to'g'ri tanlov."),
            ("code", {
                "code": '''let height = 0;
console.log(height || 100);  // 100 - 0 falsy, || uni "yo'q" deb biladi
console.log(height ?? 100);  // 0   - 0 aniqlangan, ?? uni saqlaydi''',
                "out": '''100
0''',
            }),

            ('h', 'Ustuvorlik va qavslar'),
            ('p', "`??` ustuvorligi `||` bilan bir xil (past) — `=` va `?` dan oldin, lekin `*`, `+` kabi amallardan keyin. Shuning uchun ifodada **qavslar** kerak. Xavfsizlik uchun `??` ni `&&`/`||` bilan **qavssiz** ishlatish **taqiqlangan** (SyntaxError)."),
            ("code", {
                "code": '''let height = null, width = null;

let area = (height ?? 100) * (width ?? 50);
console.log(area);   // 5000

let x = (1 && 2) ?? 3;   // qavs bilan - xatosiz
console.log(x);          // 2''',
                "out": '''5000
2''',
            }),
            ('warn', "`let x = 1 && 2 ?? 3;` — **SyntaxError**. `??` ni `&&`/`||` bilan aralashtirsangiz, ustuvorlikni **qavs** bilan aniq ko'rsating."),

            ('h', 'Nullish tayinlash (??=)'),
            ('p', "`x ??= y` — `x` **aniqlanmagan** (`null`/`undefined`) bo'lsa unga `y` ni tayinlaydi. `if (x === null || x === undefined) x = y;` ning qisqa yozuvi. Qisqartirilgan hisoblash: `x` aniqlangan bo'lsa o'ng tomon bajarilmaydi."),
            ("code", {
                "code": '''let count = 0;
count ??= 10;        // 0 aniqlangan - o'zgarmaydi
console.log(count);  // 0

let title;
title ??= "Nomsiz";  // undefined - tayinlanadi
console.log(title);  // Nomsiz''',
                "out": '''0
Nomsiz''',
            }),

            ('summary', [
                "`a ?? b` — `a` aniqlangan (`null`/`undefined` emas) bo'lsa `a`, aks holda `b`.",
                "`??` birinchi **aniqlangan**, `||` birinchi **truthy** qiymatni qaytaradi.",
                "`0`, `\"\"`, `false` — `??` uchun aniqlangan (saqlanadi), `||` uchun yolg'on (tashlanadi).",
                "`??` ustuvorligi past — ifodada qavs kerak; `&&`/`||` bilan qavssiz — xato.",
                "`x ??= y` — `x` aniqlanmagan bo'lsa `y` ni tayinlaydi.",
            ]),
        ],
        "exercises": [
            ("Nullish birlashtirish operatori belgisi?", ['??']),
            ("`0 ?? 100` natijasi?", ['0']),
            ("`0 || 100` natijasi?", ['100']),
            ("`null ?? 'x'` natijasi?", ['x', "'x'"]),
            ("Nullish tayinlash operatori?", ['??=']),
        ],
        "quiz": [
            ("`a ?? b` qachon `b` ni qaytaradი?", ['a null/undefined bo\'lganda', 'a falsy bo\'lganda', 'Doim', 'Hech qachon'], "Aniqlanmaganda."),
            ("`??` birinchi qanday qiymatni qaytaradი?", ['Aniqlangan (null/undefined emas)', 'Truthy', 'Falsy', 'Oxirgi'], "Aniqlangan."),
            ("`0 ?? 5` natijasi?", ['0', '5', 'null', 'NaN'], "0 aniqlangan."),
            ("`0 || 5` natijasi?", ['5', '0', 'null', 'true'], "0 falsy."),
            ("`??` va `||` farqi?", ['?? faqat null/undefined ni tashlaydi, || hamma falsy ni', 'Farqi yo\'q', '?? tezroq', '|| yangiroq'], "Nullish vs truthy."),
            ("`??` ni `&&` bilan qavssiz?", ['SyntaxError', 'Ishlaydi', 'undefined', 'null'], "Qavs kerak."),
            ("`x ??= y` qachon tayinlaydi?", ['x null/undefined bo\'lganda', 'x truthy bo\'lganda', 'Doim', 'Hech qachon'], "Aniqlanmaganda."),
            ("`\"\" ?? \"bo'sh\"` natijasi?", ['""', '"bo\'sh"', 'null', 'undefined'], "\"\" aniqlangan."),
        ],
    },
]

HOMEWORK = [
    "1) `user ?? \"Anonim\"` bilan aniqlanmagan o'zgaruvchiga standart qiymat bering.",
    "2) `0 || 100` va `0 ?? 100` ni solishtirib, nega farq qilishini tushuntiring.",
    "3) `title ??= \"Nomsiz\"` ni `title` bo'sh (`undefined`) va to'ldirilgan hollarda sinang.",
]

EXTRA = [
    ("`null ?? undefined ?? 'ok'` natijasi?", ["'ok'", 'null', 'undefined', 'false'], "Birinchi aniqlangan."),
    ("`false ?? 'x'` natijasi?", ['false', "'x'", 'null', 'true'], "false aniqlangan."),
    ("`false || 'x'` natijasi?", ["'x'", 'false', 'null', 'true'], "false falsy."),
    ("`??` ustuvorligi?", ['Past — = va ? dan biroz yuqori', 'Eng yuqori', '* bilan teng', 'Yo\'q'], "Past."),
    ("`height ?? 100` — height=0 bo'lsa?", ['0', '100', 'null', 'NaN'], "0 saqlanadi."),
]
