"""92-mavzu: Unicode, satrlarning ichki tuzilishi (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 92,
    "group": "Chuqur",
    "title": "Unicode, satrlarning ichki tuzilishi",
    "emoji": "🔬",
    "description": "Satrlar ichida qanday tuzilgan: \\xXX, \\uXXXX, \\u{X…XXXXXX} yozuvlari, UTF-16 va surrogat juftlar, codePointAt/fromCodePoint, satrni xavfsiz kesish, diakritik belgilar va normalize().",
}

LESSONS = [
    {
        "id": "92.1",
        "title": "Unicode, satrlarning ichki tuzilishi",
        "body": [
            ('idea', "Chuqur mavzu — emoji, kam uchraydıgan matematik belgilar, iyerogliflar bilan ishlasa kerak bo'ladı. Oddiy matn uchun shart emas."),

            ('h', 'Belgini kodı bilan yozιsh: \\xXX'),
            ('p', "JavaScript satrları **Unicode**'ga asoslangan. Belgini o'n oltilik kodı bilan yozιsh mumkın. **`\\xXX`** — ikkı o'n oltilik raqam (00–FF), faqat dastlabkı **256** belgı uchun."),
            ("code", {
                "code": r'''console.log("\x7A");   // z  (U+007A)
console.log("\xA9");   // (c) mualliflik huquqi belgisi''',
                "out": '''z
©''',
            }),

            ('h', '\\uXXXX'),
            ('p', "**`\\uXXXX`** — aynan **4** o'n oltilik raqam (0000–FFFF)."),
            ("code", {
                "code": r'''console.log("\u00A9");            // (c) — \xA9 bilan bir xil
console.log("\u2191");            // yuqoriga strelka
console.log("O\u02BBzbekiston");  // Oʻzbekiston — U+02BB tutuq belgisi''',
                "out": '''©
↑
Oʻzbekiston''',
            }),

            ('h', '\\u{X…XXXXXX}'),
            ('p', "**`\\u{…}`** — 1 dan 6 gacha raqam (0–10FFFF) — **barcha** Unicode belgilarnı ifodalaydı (U+FFFF dan katta bo'lsa ham)."),
            ("code", {
                "code": r'''console.log("\u{20331}");   // kam uchraydigan xitoy iyeroglifi
console.log("\u{1F60D}");   // kulib turgan yuz emoji''',
                "out": '''𠌱
😍''',
            }),

            ('h', 'Surrogat juftlar'),
            ('p', "JavaScript dastlab **UTF-16** (har belgı 2 bayt) edı, lekin 2 bayt faqat 65536 kombinatsiya — barcha belgilarga yetmaydi. Kam uchraydıgan belgilar **surrogat juft** (ikkı 2-baytli kod birligı) bilan kodlanadı. Yon ta'sir: bunday belgı **`length === 2`**."),
            ("code", {
                "code": r'''console.log("\u{1D4B3}".length);   // 2 — MATHEMATICAL SCRIPT CAPITAL X
console.log("\u{1F602}".length);   // 2 — FACE WITH TEARS OF JOY
console.log("\u{29DF6}".length);   // 2 — kam uchraydigan iyeroglif''',
                "out": '''2
2
2''',
            }),

            ('h', 'Juft qismlarını aniqlash'),
            ('p', "Surrogat juftnı **kodları bo'yicha** aniqlash mumkın: **yuqorı** qism `0xD800..0xDBFF`, **quyı** qism `0xDC00..0xDFFF` oralıgıda. Bu oralıqlar standart tomonidan faqat surrogatlar uchun ajratilgan."),
            ("code", {
                "code": r'''let s = "\u{1D4B3}";
let hi = s.charCodeAt(0), lo = s.charCodeAt(1);

console.log(hi.toString(16));                      // d835
console.log(lo.toString(16));                      // dcb3
console.log(hi >= 0xd800 && hi <= 0xdbff);         // true — yuqori surrogat
console.log(lo >= 0xdc00 && lo <= 0xdfff);         // true — quyi surrogat''',
                "out": '''d835
dcb3
true
true''',
            }),

            ('h', 'codePointAt va fromCodePoint'),
            ('p', "**`charCodeAt`/`fromCharCode`** surrogat juftnı **bilmaydi** (faqat 1 qismnı beradı). **`codePointAt`/`String.fromCodePoint`** esა **biladı** — butun belgını o'qiydı/yasaydı."),
            ("code", {
                "code": r'''let s = "\u{1D4B3}";

console.log(s.charCodeAt(0).toString(16));    // d835  — faqat 1-qism
console.log(s.codePointAt(0).toString(16));   // 1d4b3 — butun belgi

console.log(String.fromCodePoint(0x1d4b3));       // butun belgi
console.log(String.fromCharCode(0xd835, 0xdcb3)); // juftni qo'lda yig'ish''',
                "out": '''d835
1d4b3
𝒳
𝒳''',
            }),

            ('h', 'Satrnı tasodifiy joydan bo\'lιsh xavfli!'),
            ('p', "`slice`/`substring` kabilar surrogat juftnı **o'rtasıdan kesιshi** mumkın — «yetım» surrogat qoladı. **Xavfsız** usul: kod nuqtaları bo'yicha (**`[...str]`**, `for..of`, `Array.from` surrogat juftnı biladı)."),
            ("code", {
                "code": r'''let str = "hi \u{1F602}";

console.log(str.length);                      // 5 — kod birliklari
console.log([...str].length);                 // 4 — kod nuqtalari
console.log([...str].slice(0, 4).join(""));   // hi 😂 — xavfsiz kesish''',
                "out": '''5
4
hi 😂''',
            }),

            ('h', 'Diakritik belgilar'),
            ('p', "Belgı **asos + «bezovchı» belgı(lar)** dan iborat bo'lıshi mumkın. Masalan `S` + `\\u0307` (tepada nuqta) = Ṡ; yana `\\u0323` (pastda nuqta) qo'shsak — Ṩ (3 kod nuqtası)."),
            ("code", {
                "code": r'''console.log("S\u0307");         // tepada nuqtali S
console.log("S\u0307\u0323");   // tepada va pastda nuqtali S''',
                "out": '''Ṡ
Ṩ''',
            }),

            ('h', 'Bir xil ko\'rinadı, lekin teng emas'),
            ('p', "Ikkı satr **vizual bir xil**, lekin kod nuqtaları **tartibı har xil** bo'lsa, `==` **yolg'on** beradı."),
            ("code", {
                "code": r'''let s1 = "S\u0307\u0323";   // S + tepada + pastda nuqta
let s2 = "S\u0323\u0307";   // S + pastda + tepada nuqta

console.log(s1.length, s2.length);   // 3 3 — ikkalasi ham 3 kod nuqtasi
console.log(s1 == s2);               // false — ko'rinishi bir xil bo'lsa ham''',
                "out": '''3 3
false''',
            }),

            ('h', 'Normallashtirιsh: str.normalize()'),
            ('p', "**`str.normalize()`** har satrnı yagona **normal** ko'rinishga keltiradı (NFC — yig'ilgan, NFD — asos + belgilarga ajratilgan). Qidiruvda diakritiklarnı olıb tashlashda ham qulay."),
            ("code", {
                "code": r'''console.log("S\u0307\u0323".normalize() == "S\u0323\u0307".normalize()); // true
console.log("S\u0307\u0323".normalize().length);          // 1 — bitta belgiga yig'ildi
console.log("S\u0307\u0323".normalize() == "\u1E68");     // true

console.log("\u00E9".normalize("NFD").length);            // 2 — e + \u0301 (NFD ajratadi)

// diakritiklarni olib tashlash (qidiruv uchun):
console.log("Caf\u00E9 Se\u00F1or".normalize("NFD").replace(/[\u0300-\u036f]/g, ""));''',
                "out": '''true
1
true
2
Cafe Senor''',
            }),

            ('summary', [
                "Belgı kodı: **`\\xXX`** (00–FF), **`\\uXXXX`** (0000–FFFF), **`\\u{…}`** (0–10FFFF, barchası).",
                "Satrlar **UTF-16**: kam uchraydıgan belgilar **surrogat juft** (yuqorı `D800..DBFF` + quyı `DC00..DFFF`), `length === 2`.",
                "**`codePointAt`/`fromCodePoint`** surrogat juftnı to'g'rı biladı; `charCodeAt`/`fromCharCode` — yo'q.",
                "Tasodifiy joydan kesιsh (`slice`) juftnı buzadı — **`[...str]`**/`for..of` bilan xavfsız.",
                "**Diakritiklar**: bir xil ko'ringan satrlar teng bo'lmasligi mumkın — **`str.normalize()`** yagona ko'rinishga keltiradı.",
            ]),
        ],
        "exercises": [
            ("4 o'n oltilik raqamlı escape yozuvı?", ['\\uXXXX', 'uXXXX']),
            ("Barcha Unicode belgını beradıgan yozuv?", ['\\u{X…XXXXXX}', '\\u{}', 'u{}']),
            ("Emoji `length`ı (surrogat juft)?", ['2']),
            ("Surrogat juftnı biladıgan metod?", ['codePointAt', 'fromCodePoint']),
            ("Satrlarnı yagona ko'rinishga keltirιsh?", ['normalize', 'str.normalize', 'normalize()']),
        ],
        "quiz": [
            ("`\"\\x7A\"` nima?", ['z', 'x', '7A', '©'], "U+007A."),
            ("`\\xXX` qaysı diapazon?", ['00–FF (256 belgı)', '0000–FFFF', '0–10FFFF', 'Hamması'], "2 raqam."),
            ("Emoji `.length`?", ['2 (surrogat juft)', '1', '4', '0'], "UTF-16."),
            ("Yuqorı surrogat diapazonı?", ['D800–DBFF', 'DC00–DFFF', '0000–FFFF', '00–FF'], "Standart."),
            ("`charCodeAt` surrogat juftnı?", ['Bilmaydi (1 qism)', 'Biladı', 'Xato', 'Butun'], "codePointAt biladı."),
            ("`slice` bilan kesιsh xavfı?", ['Juftnı o\'rtasıdan kesadı', 'Tezlik', 'Xato yo\'q', 'Hech'], "[...str] xavfsız."),
            ("Vizual bir xil, kod har xil satrlar `==`?", ['false', 'true', 'Xato', '1'], "Normalize kerak."),
            ("`normalize()` nima qiladı?", ['Yagona normal ko\'rinιsh', 'Kesadı', 'Uzunlık', 'Xato'], "NFC/NFD."),
        ],
    },
]

HOMEWORK = [
    "1) Bitta emojını `\\u{…}` bilan yozıb, `length` va `[...str].length` farqını ko'ring.",
    "2) `codePointAt` va `charCodeAt` natijalarını surrogat juftlı belgıda solishtiring.",
    "3) `normalize(\"NFD\")` + `replace` bilan diakritiklarnı olıb tashlab, qidiruvga tayyorlang.",
]

EXTRA = [
    ("`\\uXXXX` nechta raqam?", ['Aynan 4', '2', '6', '1–6'], "0000–FFFF."),
    ("Nega emoji length 2?", ['UTF-16 surrogat juft', 'Xato', 'Ikkı belgı', 'Bayt'], "Eski kodlash."),
    ("`String.fromCodePoint(0x1F602)`?", ['Butun emojını yasaydı', 'Xato', '1 qism', 'Raqam'], "Surrogat juftnı biladı."),
    ("`[...\"hi 😂\"].length`?", ['4 (kod nuqtaları)', '5', '2', '3'], "Spread biladı."),
    ("NFC va NFD farqı?", ['Yig\'ilgan / ajratilgan', 'Tezlik', 'Xato', 'Til'], "normalize shaklları."),
]
