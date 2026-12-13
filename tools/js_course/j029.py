"""29-mavzu: Turlarni aylantirish (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 29,
    "group": "Fundamental",
    "title": "Turlarni aylantirish",
    "emoji": "🔄",
    "description": "Qiymatlar qachon va qanday boshqa turga aylanadi: satrga (String), songa (Number), mantiqiy turga (Boolean). Qoidalar jadvali va xato qilinadigan holatlar: undefined -> NaN, \"0\" -> true.",
}

LESSONS = [
    {
        "id": "29.1",
        "title": "Turlarni aylantirish",
        "body": [
            ('h', 'Avtomatik va aniq aylantirish'),
            ('p', "Ko'pincha operatorlar va funksiyalar qiymatlarni **avtomatik** kerakli turga aylantiradi. Masalan `alert` istalgan qiymatni **satr**ga, matematik operatorlar esa **son**ga aylantiradi. Ba'zan qiymatni o'zimiz **aniq** (qo'lda) aylantiramiz: `String(v)`, `Number(v)`, `Boolean(v)`. (Bu bobda faqat **primitiv** qiymatlar; obyektlar keyinroq.)"),
            ("code", {
                "code": '''console.log("6" / "2");                      // 3 - matematik operator songa aylantiradi
console.log(String(123), Number("42"), Boolean(1)); // 123 42 true''',
                "out": '''3
123 42 true''',
            }),

            ('h', 'Satrga aylantirish — String'),
            ('p', "Biror narsani satr ko'rinishida ifodalash kerak bo'lganda sodir bo'ladi (masalan `alert(value)`). `String(value)` bilan aniq bajariladi. Natija **ko'rinib turgan** tarzda: `false → \"false\"`, `null → \"null\"`, `undefined → \"undefined\"`."),
            ("code", {
                "code": '''let value = true;
console.log(typeof value);        // boolean
value = String(value);            // endi "true" satri
console.log(typeof value);        // string

console.log(String(false), String(null), String(undefined), String(12.5));''',
                "out": '''boolean
string
false null undefined 12.5''',
            }),

            ('h', 'Songa aylantirish — Number'),
            ('p', "Matematik amallarda sodir bo'ladi; `Number(value)` bilan aniq bajariladi. Ko'pincha satrli kontekstdan (forma maydoni, `prompt`) son kutganimizda ishlatiladi. Satrni songa aylantirib bo'lmasa — natija **`NaN`**."),
            ("code", {
                "code": '''let str = "123";
let num = Number(str);
console.log(num, typeof num);     // 123 number

console.log(Number("Son emas"));  // NaN - aylantirish muvaffaqiyatsiz''',
                "out": '''123 number
NaN''',
            }),
            ('h3', 'Songa aylantirish qoidalari'),
            ("table", [
                ["Qiymat", "Songa aylanadi…"],
                ["undefined", "NaN"],
                ["null", "0"],
                ["true / false", "1 / 0"],
                ["string", "chetdagi bo'shliqlar olib tashlanadi; bo'sh qolsa → 0, aks holda sonni «o'qiydi», xato bo'lsa → NaN"],
            ]),
            ("code", {
                "code": '''console.log(Number("   123   ")); // 123 - chetdagi bo'shliqlar olib tashlanadi
console.log(Number("123z"));      // NaN - "z" da o'qish xatosi
console.log(Number(true));        // 1
console.log(Number(null));        // 0
console.log(Number(undefined));   // NaN - null dan FARQLI!
console.log(Number(""));          // 0 - bo'sh satr''',
                "out": '''123
NaN
1
0
NaN
0''',
            }),
            ('warn', "Eng ko'p xato qilinadigan holat: **`null` → `0`**, lekin **`undefined` → `NaN`**. Ular turlicha ishlaydi!"),

            ('h', 'Mantiqiy aylantirish — Boolean'),
            ('p', "Mantiqiy amallarda sodir bo'ladi; `Boolean(value)` bilan aniq bajariladi. Qoida: intuitiv «**bo'sh**» qiymatlar — `0`, bo'sh satr `\"\"`, `null`, `undefined`, `NaN` — **`false`** ga aylanadi; **qolgan barchasi** — **`true`**."),
            ("code", {
                "code": '''console.log(Boolean(1), Boolean(0));          // true false
console.log(Boolean("Salom"), Boolean(""));   // true false
console.log(Boolean(null), Boolean(undefined), Boolean(NaN)); // false false false''',
                "out": '''true false
true false
false false false''',
            }),
            ('idea', "Ba'zi tillar (PHP) `\"0\"` satrini `false` deb oladi. **JavaScript'da esa satr bo'sh bo'lmasa doim `true`** — hatto `\"0\"` ham, hatto bo'shliq `\" \"` ham (bo'shliq ham belgi!)."),
            ("code", {
                "code": '''console.log(Boolean("0"));   // true - bo'sh bo'lmagan satr!
console.log(Boolean(" "));   // true - bo'shliq ham belgi
console.log(Boolean(""));    // false - faqat bo'sh satr''',
                "out": '''true
true
false''',
            }),

            ('summary', [
                "Uch aylantirish: **satrga** (`String`), **songa** (`Number`), **mantiqiy**ga (`Boolean`).",
                "Son: `undefined→NaN`, `null→0`, `true/false→1/0`, satr — chetlar tozalanadi, bo'sh→0, xato→NaN.",
                "Boolean: `0`, `\"\"`, `null`, `undefined`, `NaN` → `false`; qolganlar → `true`.",
                "Yodda tutilsin: `undefined` songa → **NaN** (0 emas).",
                "`\"0\"` va `\" \"` — mantiqiy aylantirishda doim **`true`**.",
            ]),
        ],
        "exercises": [
            ("`alert(value)` qiymatni qaysi turga aylantiradi?", ['satr', 'satrga', 'string']),
            ("Songa aniq aylantiruvchi funksiya?", ['Number', 'Number()']),
            ("`Number(undefined)` natijasi?", ['NaN']),
            ("`Number(null)` natijasi?", ['0']),
            ("`Boolean(\"0\")` natijasi?", ['true']),
        ],
        "quiz": [
            ("`alert(value)` qaysi turga aylantiradi?", ['Satrga', 'Songa', 'Mantiqiy', 'Aylantirmaydi'], "Satr."),
            ("Matematik operatorlar qaysi turga aylantiradi?", ['Songa', 'Satrga', 'Mantiqiy', 'Obyektga'], "Son."),
            ("`\"6\" / \"2\"` natijasi?", ['3', '"3"', 'NaN', '62'], "Songa."),
            ("Satrga aniq aylantiruvchi funksiya?", ['String(value)', 'Number(value)', 'Boolean(value)', 'Text(value)'], "String."),
            ("`String(null)` natijasi?", ['"null"', '""', 'null', '"0"'], "Ko'rinishicha."),
            ("Songa aniq aylantiruvchi funksiya?", ['Number(value)', 'Int(value)', 'String(value)', 'Num(value)'], "Number."),
            ("`Number(undefined)` natijasi?", ['NaN', '0', 'undefined', 'null'], "NaN."),
            ("`Boolean(\" \")` (bir bo'shliq) natijasi?", ['true', 'false', '0', 'NaN'], "Bo'sh emas."),
        ],
    },
]

HOMEWORK = [
    "1) `Number` bilan `\"123\"`, `\"12px\"`, `\"\"`, `null`, `undefined` ni aylantirib, natijalarni solishtiring.",
    "2) `Boolean` bilan `0`, `\"0\"`, `\"\"`, `\" \"`, `\"false\"` ni aylantirib, qaysilari `true` ekanini ko'ring.",
    "3) `prompt` dan olgan satrni `Number` bilan songa aylantirib, 10 ga qo'shib ko'ring.",
]

EXTRA = [
    ("`Number(\"12px\")` natijasi?", ['NaN', '12', '0', '12px'], "O'qish xatosi."),
    ("`Number(true)` natijasi?", ['1', '0', 'true', 'NaN'], "true → 1."),
    ("`Boolean(0)` natijasi?", ['false', 'true', '0', 'NaN'], "Bo'sh."),
    ("`Boolean(\"false\")` natijasi?", ['true', 'false', '0', 'Xato'], "Bo'sh bo'lmagan satr."),
    ("`String(undefined)` natijasi?", ['"undefined"', '""', 'null', 'NaN'], "Ko'rinishicha."),
]
