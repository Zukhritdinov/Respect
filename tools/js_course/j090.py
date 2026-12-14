"""90-mavzu: Bitli operatorlar (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 90,
    "group": "Chuqur",
    "title": "Bitli operatorlar",
    "emoji": "🔢",
    "description": "Bitli operatorlar operandlarni 32 bitli ketma-ketlik (nol va bir) sifatida talqin qilib, ikkilik ko'rinish ustida amal bajaradi: & | ^ ~ << >> >>>, qo'shimcha kod (two's complement), bit maskalari, yaxlitlash va -1 ni tekshirish.",
}

LESSONS = [
    {
        "id": "90.1",
        "title": "Bitli operatorlar",
        "body": [
            ('idea', "Bu **qo'shimcha** mavzu — unchalik muhim emas. Birinchı o'qishda o'tkazıb yuborıb, bitli operatorlar kerak bo'lganda qaytιshingiz mumkın."),

            ('h', '32 bitli ishorali butun son'),
            ('p', "Bitli operatorlar operandlarnı **32 bitli** ketma-ketlık (nol va bir) sifatıda ko'radı. Manfiy sonlar **qo'shimcha kod** (two's complement) bilan: eng chapdagı bit **ishora bitı** (0 — musbat, 1 — manfiy). Yordamchılar: **`parseInt(str, 2)`** (ikkilik satr → son), **`n.toString(2)`** (son → ikkilik satr)."),
            ("code", {
                "code": '''let access = parseInt("11000", 2);   // ikkilik satrdan son
console.log(access);                  // 24

console.log(access.toString(2));      // 11000 — sondan ikkilik satr

// 32 bitli ko'rinish (manfiylar uchun ham): >>> 0 va padStart
console.log((-314 >>> 0).toString(2).padStart(32, "0"));''',
                "out": '''24
11000
11111111111111111111111011000110''',
            }),

            ('h', '&, |, ^ (VA, YOKI, istisno YOKI)'),
            ('p', "**`&`** (VA) — ikkala bit 1 bo'lganda 1. **`|`** (YOKI) — kamıda bittası 1. **`^`** (XOR, istisno YOKI) — **faqat bittası** 1 (ikkalası emas)."),
            ("code", {
                "code": '''console.log(14 & 9);   // 8  — ikkala bit ham 1 bo'lgan joylar
console.log(14 | 9);   // 15 — kamida bittasi 1
console.log(14 ^ 9);   // 7  — faqat bittasi 1''',
                "out": '''8
15
7''',
            }),

            ('h', 'XOR shifrlashda'),
            ('p', "XOR **to'liq qaytariluvchı**: **`a ^ b ^ b == a`**. Bir xil kalıt bilan ikkı marta XOR asl qiymatnı beradı — oddiy shifrlash."),
            ("code", {
                "code": '''let key = 1220461917;
let data = 9;

let encrypted = data ^ key;
console.log(encrypted);           // 1220461908 — shifr

let decrypted = encrypted ^ key;
console.log(decrypted);           // 9 — asl (a ^ b ^ b == a)

// satrni belgima-belgi shifrlash
let message = "Salom";
let secret = [...message].map((ch) => ch.charCodeAt(0) ^ 42);
console.log(secret.join(","));    // shifrlangan kodlar
console.log(String.fromCharCode(...secret.map((c) => c ^ 42)));  // Salom''',
                "out": '''1220461908
9
121,75,70,69,71
Salom''',
            }),

            ('h', '~ (bitli EMAS)'),
            ('p', "**`~a`** har bir bitnı teskarisıga almashtiradı. Manfiy sonlarning ichkı ko'rinishı tufaylı **`~n == -(n + 1)`**."),
            ("code", {
                "code": '''console.log(~9);    // -10
console.log(~3);    // -4
console.log(~-1);   // 0  — ~n == -(n+1)''',
                "out": '''-10
-4
0''',
            }),

            ('h', '<< (chapga surιsh)'),
            ('p', "**`a << b`** — `a` nı `b` bitga chapga suradı (o'ngdan nollar). Taxminan **2 ga `b` marta ko'paytirιsh** (32 bit chegarasıda)."),
            ("code", {
                "code": '''console.log(9 << 2);   // 36
console.log(3 << 1);   // 6  — 2 ga ko'paytirish
console.log(3 << 2);   // 12 — 2 ga ikki marta
console.log(3 << 3);   // 24 — 2 ga uch marta

console.log(10000000000 << 1);   // -1474836480 — 32 bitdan oshdi, yuqori bit tashlandi
console.log(10000000000 * 2);    // 20000000000 — oddiy ko'paytirish''',
                "out": '''36
6
12
24
-1474836480
20000000000''',
            }),

            ('h', '>> va >>> (o\'ngga surιsh)'),
            ('p', "**`a >> b`** — ishoranı **saqlab** o'ngga suradı (taxminan 2 ga bo'lιsh, butun qism). **`a >>> b`** — chapdan **nollar** qo'shıb suradı; musbatlarda `>>` bilan bir xil, manfiylarda farqlı."),
            ("code", {
                "code": '''console.log(9 >> 2);    // 2
console.log(-9 >> 2);   // -3 — ishora saqlandi
console.log(100 >> 1);  // 50 — 2 ga bo'lish
console.log(100 >> 3);  // 12 — butun qism

console.log(9 >>> 2);   // 2 — musbat: >> bilan bir xil
console.log(-9 >>> 2);  // 1073741821 — chapdan nollar''',
                "out": '''2
-3
50
12
2
1073741821''',
            }),

            ('h', 'Ehtiyot bo\'ling — ustuvorlık!'),
            ('p', "Bitli operatorlarning **ustuvorlıgı past** — `==` dan ham pastroq. Shuning uchun **qavslar** zarur."),
            ("code", {
                "code": '''let a = 5, b = 5;

console.log(a == b ^ 0);     // 1    — (a == b) ^ 0 → true ^ 0 → 1
console.log(a == (b ^ 0));   // true — qavslar bilan to'g'ri tartib''',
                "out": '''1
true''',
            }),

            ('h', 'Maska (ruxsatlar)'),
            ('p', "Har bir ruxsat — alohida **bit**. **`|`** bilan birlashtiramız, **`&`** bilan tekshiramız."),
            ("code", {
                "code": '''const ACCESS_ADMIN = 1;          // 00001
const ACCESS_GOODS_EDIT = 2;     // 00010
const ACCESS_GOODS_VIEW = 4;     // 00100
const ACCESS_ARTICLE_EDIT = 8;   // 01000
const ACCESS_ARTICLE_VIEW = 16;  // 10000

const editor = ACCESS_ARTICLE_VIEW | ACCESS_GOODS_VIEW | ACCESS_ARTICLE_EDIT | ACCESS_GOODS_EDIT;
const admin = editor | ACCESS_ADMIN;

console.log(editor);   // 30
console.log(admin);    // 31

console.log(editor & ACCESS_ADMIN);        // 0 — ruxsat yo'q
console.log(editor & ACCESS_ARTICLE_EDIT); // 8 — ruxsat bor

const check = ACCESS_GOODS_VIEW | ACCESS_GOODS_EDIT; // 6
console.log(admin & check);   // 6 — 0 emas, demak ruxsat bor''',
                "out": '''30
31
0
8
6''',
            }),

            ('h', 'Yaxlitlash va -1 ni tekshirιsh'),
            ('p', "**`~~x`** yoki **`x ^ 0`** sonnı **nolga qarab** yaxlitlaydı (`Math.trunc` kabı). **`~n`** — `indexOf` natijasını tekshirιshda qulay: `indexOf` **-1** qaytarsa `~(-1) === 0` (yolg'on), topilsa musbat (rost)."),
            ("code", {
                "code": '''console.log(~~12.345);        // 12
console.log(12.345 ^ 0);      // 12
console.log(-12.5 ^ 0);       // -12 — nolga qarab (Math.trunc), floor emas

let str = "Tekshirish";
if (~str.indexOf("shir")) console.log("topildi!");   // ~3 = -4 (rost)
if (~str.indexOf("yoq")) console.log("..."); else console.log("topilmadi");  // ~(-1)=0''',
                "out": '''12
12
-12
topildi!
topilmadi''',
            }),

            ('summary', [
                "Bitli operatorlar **32 bitli** ishoralı butun sonlar (two's complement) bilan ishlaydı.",
                "**`&`** VA, **`|`** YOKI, **`^`** XOR (qaytariluvchı — shifrlashda), **`~`** EMAS (`~n == -(n+1)`).",
                "**`<<`** chapga (×2), **`>>`** ishoranı saqlab o'ngga (÷2), **`>>>`** nollar bilan o'ngga.",
                "Ustuvorlıgı **past** — `==` bilan ishlatganda qavslar zarur.",
                "Amaliy: **maskalar** (ruxsatlar), **`~~x`/`x^0`** yaxlitlash, **`~indexOf`** topilgannı tekshirιsh.",
            ]),
        ],
        "exercises": [
            ("Nechta bitli ketma-ketlık?", ['32', '32 bit']),
            ("Ikkala bit 1 bo'lganda 1 (operator)?", ['&', 'a & b']),
            ("Faqat bittası 1 bo'lganda 1 (XOR)?", ['^', 'a ^ b']),
            ("Chapga surιsh (×2) operatorı?", ['<<', 'a << b']),
            ("`~5` qiymatı?", ['-6']),
        ],
        "quiz": [
            ("`14 & 9`?", ['8', '15', '7', '9'], "Ikkala bit 1."),
            ("`14 | 9`?", ['15', '8', '7', '14'], "Kamıda bittası 1."),
            ("`14 ^ 9`?", ['7', '8', '15', '5'], "Faqat bittası 1."),
            ("`~n` nimaga teng?", ['-(n+1)', 'n+1', '-n', 'n-1'], "~9 = -10."),
            ("`a ^ b ^ b`?", ['a (qaytariluvchı)', 'b', '0', 'a^b'], "XOR shifr."),
            ("`9 << 2`?", ['36', '18', '11', '2'], "2 ga 2 marta."),
            ("`-9 >> 2`?", ['-3 (ishora saqlandi)', '1073741821', '2', '-2'], "Arifmetik surιsh."),
            ("`a == b ^ 0` nega 1?", ['Ustuvorlık: (a==b)^0', 'Xato', 'true', 'Qavs'], "`^` past."),
        ],
    },
]

HOMEWORK = [
    "1) `&`, `|`, `^` nı turlı sonlarda sinab, `toString(2)` bilan ikkilik ko'rinishını chiqaring.",
    "2) XOR shifr bilan qisqa satrnı shifrlab, keyin asliga qaytaring.",
    "3) `~~x` va `x ^ 0` bilan kasr sonlarnı yaxlitlab, `Math.floor` bilan farqını ko'ring.",
]

EXTRA = [
    ("`parseInt(\"11000\", 2)`?", ['24', '11000', '8', '16'], "Ikkilik satr."),
    ("`>>>` qaysı sonlarda `>>` dan farq qiladı?", ['Manfiy', 'Musbat', 'Nol', 'Hech'], "Chapdan nollar."),
    ("`~indexOf` nega qulay?", ['topilsa rost, -1 da yolg\'on', 'Tezlik', 'Xato', 'Doim rost'], "~(-1)=0."),
    ("`x ^ 0` qanday yaxlitlaydı?", ['Nolga qarab (trunc)', 'Yuqorıga', 'floor', 'round'], "-12.5 → -12."),
    ("Bitli operatorlar ustuvorlıgı?", ['Past (== dan ham)', 'Yuqorı', 'O\'rtा', 'Birinchı'], "Qavs kerak."),
]
