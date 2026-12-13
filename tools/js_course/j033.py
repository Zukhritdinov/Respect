"""33-mavzu: Mantiqiy operatorlar (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 33,
    "group": "Fundamental",
    "title": "Mantiqiy operatorlar",
    "emoji": "🔗",
    "description": "|| (YOKI), && (VA), ! (EMAS) va ||=, &&=: klassik mantiq, «birinchi truthy / birinchi falsy qiymatni topish», qisqartirilgan hisoblash, ustuvorlik va !! bilan boolean'ga aylantirish.",
}

LESSONS = [
    {
        "id": "33.1",
        "title": "Mantiqiy operatorlar",
        "body": [
            ('h', 'Mantiqiy operatorlar'),
            ('p', "JavaScript'da: **`||`** (YOKI), **`&&`** (VA), **`!`** (EMAS), hamda tayinlash shakllari `||=`, `&&=` va nullish `??`, `??=` (keyingi mavzu). Nomiga qaramay, bu operatorlar **istalgan turdagi** qiymat bilan ishlaydi va natija ham istalgan turda bo'lishi mumkin."),
            ("code", {
                "code": '''console.log(true || false);   // true
console.log(true && false);   // false
console.log(!true);           // false
console.log("salom" || 0);    // "salom" - istalgan tur
console.log(0 && "salom");    // 0''',
                "out": '''true
false
false
salom
0''',
            }),

            ('h', '|| — birinchi truthy qiymatni topadi'),
            ('p', "An'anaviy YOKI: ikki argumentدan biri `true` bo'lsa `true`. JavaScript'da esa `a || b || c` — operandlarni **chapdan o'ngga** tekshiradi, birinchi **truthy** qiymatni topsa **to'xtaydi va uning asl qiymatini** qaytaradi; hammasi falsy bo'lsa — **oxirgisini**. Bu ro'yxatdan birinchi to'ldirilgan qiymatni olishga qulay."),
            ("code", {
                "code": '''console.log(null || 1);              // 1
console.log(null || 0 || 1);         // 1 - birinchi truthy
console.log(undefined || null || 0); // 0 - hammasi falsy, oxirgisi

let firstName = "";
let lastName = "";
let nickName = "Superkoder";
console.log(firstName || lastName || nickName || "Anonim"); // Superkoder''',
                "out": '''1
1
0
Superkoder''',
            }),
            ('idea', "**Qisqartirilgan hisoblash** (short-circuit): `||` birinchi truthy'ga yetgach to'xtaydi — o'ng tomondagi ifoda (masalan funksiya chaqiruvi) **umuman bajarilmaydi**. `true || f()` da `f()` ishlamaydi."),

            ('h', '||= (mantiqiy YOKI tayinlash)'),
            ('p', "`a ||= b` — `a || (a = b)` bilan bir xil: `a` **falsy** bo'lsa, unga `b` tayinlanadi. «Sintaktik shakar» — `if (!a) a = b;` ning qisqa yozuvi."),
            ("code", {
                "code": '''let manufacturer = "";    // bo'sh satr - falsy
manufacturer ||= "Noma'lum";
console.log(manufacturer);   // Noma'lum

let city = "Toshkent";    // truthy - o'zgarmaydi
city ||= "Noma'lum";
console.log(city);           // Toshkent''',
                "out": '''Noma'lum
Toshkent''',
            }),

            ('h', '&& — birinchi falsy qiymatni topadi'),
            ('p', "An'anaviy VA: ikkalasi `true` bo'lsa `true`. JavaScript'da `a && b && c` — chapdan o'ngga, birinchi **falsy** qiymatda to'xtab **uni** qaytaradi; hammasi truthy bo'lsa — **oxirgisini**. Ya'ni VA birinchi **falsy**, YOKI birinchi **truthy** qiymatni qaytaradi."),
            ("code", {
                "code": '''console.log(1 && 5);            // 5 - ikkalasi truthy, oxirgisi
console.log(null && 5);         // null - birinchi falsy
console.log(1 && 2 && null && 3); // null - birinchi falsy
console.log(1 && 2 && 3);       // 3 - hammasi truthy''',
                "out": '''5
null
null
3''',
            }),
            ('warn', "**`&&` ustuvorligi `||` dan yuqori**: `a && b || c && d` — `(a && b) || (c && d)` bilan bir xil. `!` ustuvorligi esa hammadan yuqori."),
            ("code", {
                "code": '''console.log(null || 2 && 3 || 4);   // 3 - (2 && 3) = 3
console.log(false && true || true); // true - (false && true) || true''',
                "out": '''3
true''',
            }),

            ('h', '&&= va ! (EMAS)'),
            ('p', "`a &&= b` — `a` **truthy** bo'lganda unga `b` tayinlanadi (`||=` ning aksi, kam ishlatiladi). **`!value`** — argumentni boolean'ga aylantirib **teskarisini** qaytaradi. **`!!value`** — ikki marta EMAS — qiymatni boolean'ga aylantirادi (`Boolean(value)` kabi)."),
            ("code", {
                "code": '''console.log(!true);     // false
console.log(!0);        // true

console.log(!!"salom"); // true - bo'sh bo'lmagan satr
console.log(!!null);    // false
console.log(Boolean("salom")); // true - xuddi shu''',
                "out": '''false
true
true
false
true''',
            }),

            ('summary', [
                "`||` — birinchi **truthy** qiymat (yoki oxirgisini); `&&` — birinchi **falsy** (yoki oxirgisini).",
                "**Qisqartirilgan hisoblash**: keraksiz operandlar bajarilmaydi.",
                "`a ||= b` — `a` falsy bo'lsa `b`; `a &&= b` — `a` truthy bo'lsa `b`.",
                "`&&` ustuvorligi `||` dan yuqori; `!` eng yuqori.",
                "`!!x` — boolean'ga aylantirish (`Boolean(x)` kabi).",
            ]),
        ],
        "exercises": [
            ("YOKI operatori belgisi?", ['||']),
            ("VA operatori belgisi?", ['&&']),
            ("`null || 0 || 'a'` natijasi?", ['a', "'a'"]),
            ("`1 && 2 && 3` natijasi?", ['3']),
            ("Qiymatni boolean'ga aylantiruvchi ikki belgi?", ['!!']),
        ],
        "quiz": [
            ("`||` nimani qaytaradi?", ['Birinchi truthy (yoki oxirgisini)', 'Doim true', 'Birinchi falsy', 'Doim oxirgisini'], "Truthy."),
            ("`&&` nimani qaytaradi?", ['Birinchi falsy (yoki oxirgisini)', 'Doim false', 'Birinchi truthy', 'Doim birinchisini'], "Falsy."),
            ("`null || 1` natijasi?", ['1', 'null', 'true', '0'], "Birinchi truthy."),
            ("`1 && 5` natijasi?", ['5', '1', 'true', '0'], "Oxirgi truthy."),
            ("«Qisqartirilgan hisoblash» nima?", ["Keraksiz operand bajarilmaydi", 'Kod qisqarادi', 'Tezroq sikl', 'Xato'], "Short-circuit."),
            ("`a ||= b` qachon tayinlaydi?", ['a falsy bo\'lganda', 'a truthy bo\'lganda', 'Doim', 'Hech qachon'], "Falsy."),
            ("Qaysi ustuvorlik yuqori?", ['! (EMAS)', '&& (VA)', '|| (YOKI)', 'Teng'], "EMAS."),
            ("`!!null` natijasi?", ['false', 'true', 'null', 'NaN'], "Boolean(null)."),
        ],
    },
]

HOMEWORK = [
    "1) `firstName || lastName || \"Anonim\"` kabi birinchi to'ldirilgan qiymatni toping.",
    "2) `||=` bilan bo'sh o'zgaruvchiga standart qiymat bering.",
    "3) `!!` bilan `0`, `\"0\"`, `null`, `\"salom\"` ni boolean'ga aylantirib, natijalarni ko'ring.",
]

EXTRA = [
    ("`0 || \"\" || \"ok\"` natijasi?", ['"ok"', '0', '""', 'false'], "Birinchi truthy."),
    ("`\"a\" && \"b\"` natijasi?", ['"b"', '"a"', 'true', 'false'], "Oxirgi truthy."),
    ("`true || alert('x')` — alert ishlaydimi?", ["Yo'q — qisqartirilgan hisoblash", 'Ha', 'Xato', 'Faqat bir marta'], "Short-circuit."),
    ("`!5` natijasi?", ['false', 'true', '5', '-5'], "5 truthy → false."),
    ("`a &&= b` qachon tayinlaydi?", ['a truthy bo\'lganda', 'a falsy bo\'lganda', 'Doim', 'Hech qachon'], "Truthy."),
]
