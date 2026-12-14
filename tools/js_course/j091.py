"""91-mavzu: BigInt (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 91,
    "group": "Chuqur",
    "title": "BigInt",
    "emoji": "🔢",
    "description": "BigInt — ixtiyoriy uzunlikdagi butun sonlar bilan ishlash uchun maxsus sonli tur. Yaratish (n qo'shimchasi, BigInt()), matematik amallar, number bilan aralashtirmaslik, taqqoslash, mantiqiy amallar, cheklovlar va polifillar.",
}

LESSONS = [
    {
        "id": "91.1",
        "title": "BigInt",
        "body": [
            ('h', 'BigInt nima va qanday yaratiladi'),
            ('p', "**`number`** — 64 bitli kasr son (IEEE-754): butun sonlar faqat **±(2⁵³−1) = ±9007199254740991** gacha aniq. **`bigint`** — **uzunlıgı cheklanmagan** butun son, har doim aniq (xotira yetguncha). Yaratιsh: literal oxiriga **`n`** (`10n`) yoki **`BigInt(arg)`** (son yoki satrdan)."),
            ('tip', "Node'da `console.log(5n)` bigintnı **`5n`** ko'rinishida chiqaradı (oxirıda `n`). Shuning uchun bu misollarda qiymatnı **`String(...)`** bilan o'rab, sof sonnı ko'rsatamız."),
            ("code", {
                "code": '''const big = 1234567890123456789012345678901234567890n;
const same = BigInt("1234567890123456789012345678901234567890");

console.log(String(big));          // uzun son
console.log(big === same);         // true
console.log(typeof BigInt(10));    // bigint

// Nega kerak? number aniq saqlaydigan eng katta butun son:
console.log(Number.MAX_SAFE_INTEGER);       // 9007199254740991 (2^53 - 1)
console.log(9007199254740993);              // 9007199254740992 — aniqlik yo'qoldi!
console.log(String(9007199254740993n));     // 9007199254740993 — BigInt aniq''',
                "out": '''1234567890123456789012345678901234567890
true
bigint
9007199254740991
9007199254740992
9007199254740993''',
            }),

            ('h', 'Matematik operatorlar'),
            ('p', "BigInt'nı oddiy sonlar kabı ishlatιsh mumkın. **Bo'lιsh** kasr qismsız (nolga qarab kesiladi). Barcha amallar **bigint** qaytaradı. Bitli `& | ^ ~ << >>` ham ishlaydı, lekin **`>>>` yo'q** (bigint'da «ishorasız» tushunchası yo'q)."),
            ("code", {
                "code": '''console.log(String(1n + 2n));    // 3  — qo'shish
console.log(String(5n / 2n));    // 2  — butun qism, kasr tashlanadi
console.log(String(2n ** 64n));  // 18446744073709551616 — daraja, aniq
console.log(String(7n % 3n));    // 1  — qoldiq
console.log(String(-7n / 2n));   // -3 — nolga qarab kesiladi''',
                "out": '''3
2
18446744073709551616
1
-3''',
            }),

            ('h', 'BigInt va number\'nı aralashtirıb bo\'lmaydi'),
            ('p', "Matematik amallarda bigint va number'nı **aralashtirıb bo'lmaydi** — aniq aylantirιsh kerak: **`BigInt()`** yoki **`Number()`**. Diqqat: juda katta bigint'nı `Number`'ga aylantirganda **aniqlık yo'qoladi**."),
            ("code", {
                "code": '''try {
  1n + 2;   // Cannot mix BigInt and other types
} catch (e) {
  console.log(e.name);   // TypeError
}

let bigint = 1n, number = 2;
console.log(String(bigint + BigInt(number)));   // 3 — number -> bigint
console.log(Number(bigint) + number);           // 3 — bigint -> number

// Ehtiyot: juda katta bigint number'ga sig'maydi
console.log(Number(2n ** 64n + 1n));             // 18446744073709552000 (taxminiy)''',
                "out": '''TypeError
3
3
18446744073709552000''',
            }),

            ('h', 'Unar plyus ishlamaydi'),
            ('p', "Unar **`+value`** «bu number» kafolatı sifatıda ishlatiladi (asm.js va b.), shuning uchun bigint uchun **ataylab taqiqlangan**. BigInt → number uchun **`Number()`** ishlating."),
            ("code", {
                "code": '''let bigint = 1n;

try {
  +bigint;   // Cannot convert a BigInt value to a number
} catch (e) {
  console.log(e.name);   // TypeError
}

console.log(Number(bigint));   // 1 — to'g'ri usul''',
                "out": '''TypeError
1''',
            }),

            ('h', 'Taqqoslash amalları'),
            ('p', "**`<`, `>`** oddiy ishlaydı. Diqqat: bigint va number **har xil tur** — ular faqat **nostrikt `==`** da teng bo'lıshi mumkın, `===` da emas."),
            ("code", {
                "code": '''console.log(2n > 1n);    // true
console.log(2n > 1);     // true
console.log(1 == 1n);    // true  — nostrikt
console.log(1 === 1n);   // false — turlar har xil

// aralash massivni saralash ham ishlaydi (taqqoslash orqali)
let arr = [3n, 1, 2n];
arr.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
console.log(arr.map(String).join(","));   // 1,2,3''',
                "out": '''true
true
true
false
1,2,3''',
            }),

            ('h', 'Mantiqiy amallar'),
            ('p', "`if` va mantiqiy operatorlarda bigint oddiy son kabı: **`0n`** — yolg'on, qolganları rost."),
            ("code", {
                "code": '''if (0n) console.log("bu chiqmaydi");   // 0n yolg'on

console.log(String(1n || 2));   // 1 — 1n rost
console.log(String(0n || 2));   // 2 — 0n yolg'on
console.log(Boolean(0n));       // false
console.log(!!5n);              // true''',
                "out": '''1
2
false
true''',
            }),

            ('h', 'Cheklovlar (qo\'shimcha)'),
            ('p', "**`Math.*`** faqat number bilan. **`JSON.stringify`** bigint'nı bilmaydi — satrga aylantirιsh kerak. **`BigInt(1.5)`** → `RangeError`. bigint amallar number'dan **sekinroq** — faqat haqiqatan katta butun sonlar (ID, kriptografiya) uchun."),
            ("code", {
                "code": '''try { Math.max(1n, 2n); } catch (e) { console.log(e.name); }      // TypeError
try { JSON.stringify({ id: 1n }); } catch (e) { console.log(e.name); }  // TypeError

// Yechim: replacer bilan satrga aylantirish
console.log(JSON.stringify(
  { id: 12345678901234567890n },
  (k, v) => (typeof v === "bigint" ? v.toString() : v)
));

try { BigInt(1.5); } catch (e) { console.log(e.name); }   // RangeError

console.log(String(BigInt("0x1f")));   // 31 — boshqa sanoq tizimlari
console.log((255n).toString(2));       // 11111111''',
                "out": '''TypeError
TypeError
{"id":"12345678901234567890"}
RangeError
31
11111111''',
            }),

            ('h', 'Polifillar (JSBI)'),
            ('p', "BigInt polifilı murakkab — ko'p operatorlar bigint'da boshqacha ishlaydı. **JSBI** kutubxonası katta sonlarnı **o'z metodları** bilan amalga oshiradı (`JSBI.add`, `JSBI.subtract`...), keyin Babel plagini ularnı o'rnatilgan `BigInt`'ga almashtiradı. Quyıda — JSBI uslubıning soddalashtirilgan namunası."),
            ("code", {
                "code": '''const JSBI = {
  BigInt: (x) => BigInt(x),
  add: (a, b) => a + b,
  subtract: (a, b) => a - b,
  multiply: (a, b) => a * b,
};

let a = JSBI.BigInt(789);
let b = JSBI.BigInt(11);

console.log(String(JSBI.add(a, b)));       // 800
console.log(String(JSBI.subtract(a, b)));  // 778
console.log(String(JSBI.multiply(a, b)));  // 8679''',
                "out": '''800
778
8679''',
            }),

            ('summary', [
                "**`bigint`** — cheklanmagan uzunlikdagı **aniq** butun son; `number` faqat ±(2⁵³−1) gacha aniq.",
                "Yaratιsh: **`123n`** yoki **`BigInt(arg)`**; bo'lιsh kasrsız, barcha amallar bigint qaytaradı.",
                "bigint va number'nı **aralashtirιb bo'lmaydi** — `BigInt()`/`Number()` bilan aylanting; unar `+` taqiqlानgan.",
                "`<`/`>` ishlaydı; `==` teng bo'lıshi mumkın, **`===` emas** (turlar har xil). `0n` — yolg'on.",
                "Cheklovlar: `Math.*`/`JSON.stringify` yo'q, `BigInt(1.5)` xato, sekinroq — faqat katta sonlar uchun.",
            ]),
        ],
        "exercises": [
            ("BigInt literal qo'shimchası?", ['n', 'n qo\'shimcha']),
            ("`typeof 1n`?", ['bigint', '"bigint"']),
            ("bigint → number aylantirιsh?", ['Number', 'Number()']),
            ("number aniq saqlaydıgan eng katta butun son nomı?", ['Number.MAX_SAFE_INTEGER', 'MAX_SAFE_INTEGER']),
            ("`5n / 2n`?", ['2', '2n']),
        ],
        "quiz": [
            ("`typeof 10n`?", ['bigint', 'number', 'object', 'int'], "Maxsus tur."),
            ("`5n / 2n`?", ['2 (butun qism)', '2.5', '3', '2.5n'], "Kasr tashlanadi."),
            ("`1n + 2` nima bo'ladı?", ['TypeError', '3', '3n', '12'], "Aralashtirıb bo'lmaydi."),
            ("`1 == 1n`?", ['true', 'false', 'Xato', '1'], "Nostrikt teng."),
            ("`1 === 1n`?", ['false', 'true', 'Xato', '1'], "Turlar har xil."),
            ("`+bigint`?", ['TypeError', 'number', 'bigint', '1'], "Unar + taqiqlangan."),
            ("`if (0n)`?", ['Yolg\'on', 'Rost', 'Xato', 'undefined'], "0n false."),
            ("`BigInt(1.5)`?", ['RangeError', '1n', '2n', '1.5n'], "Faqat butun."),
        ],
    },
]

HOMEWORK = [
    "1) `n` literal va `BigInt()` bilan katta son yasab, `===` bilan tengligini tekshiring.",
    "2) `number` va `bigint` ni `BigInt()`/`Number()` bilan aylantirıb qo'shing.",
    "3) `JSON.stringify` da bigint'nı replacer orqalı satrga aylantirıb seriyalashtiring.",
]

EXTRA = [
    ("bigint bo'lιsh qanday yaxlitlaydı?", ['Nolga qarab (kesadı)', 'Yuqorıga', 'Pastga', 'Yaqınga'], "-7n/2n = -3n."),
    ("Qaysı bitli operator bigint'da yo'q?", ['>>>', '<<', '&', '^'], "Ishorasız yo'q."),
    ("Juda katta bigint → number?", ['Aniqlık yo\'qoladi', 'Xato', 'Aniq', 'null'], "Ortiqcha bitlar tashlanadi."),
    ("`Math.max(1n, 2n)`?", ['TypeError', '2n', '2', '1n'], "Math faqat number."),
    ("bigint qachon ishlatιsh kerak?", ['Haqiqatan katta butun sonlar', 'Doim', 'Kasrlar', 'Tezlik'], "ID, kriptografiya."),
]
