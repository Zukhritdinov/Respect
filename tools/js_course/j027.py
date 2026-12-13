"""27-mavzu: Ma'lumot turlari (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 27,
    "group": "Fundamental",
    "title": "Ma'lumot turlari",
    "emoji": "🔤",
    "description": "JavaScript'dagi 8 ta asosiy tur: number (Infinity, NaN), bigint, string va shablon satrlar, boolean, null, undefined, symbol, object — hamda typeof operatori va uning mashhur «xatosi».",
}

LESSONS = [
    {
        "id": "27.1",
        "title": "Ma'lumot turlari",
        "body": [
            ('h', 'Dinamik tiplash'),
            ('p', "JavaScript'da qiymat doim muayyan **turga** tegishli. Jami **8 ta** asosiy ma'lumot turi bor. O'zgaruvchi istalgan turni saqlay oladi: bir paytda satr, boshqa paytda — son. Bunday tillar **«dinamik tiplashtirilgan»** deyiladi — turlar bor, lekin o'zgaruvchilar ularning biriga bog'lanmagan."),
            ("code", {
                "code": '''let message = "hello";
console.log(typeof message);  // string

message = 123456;
console.log(typeof message);  // number - o'zgaruvchi turga bog'lanmagan''',
                "out": '''string
number''',
            }),

            ('h', 'Son — number'),
            ('p', "`number` turi butun ham, kasr ham sonlarni ifodalaydi. Oddiy sonlardan tashqari **maxsus qiymatlar** bor: `Infinity` (∞, istalgan sondan katta — masalan nolga bo'lishda), `-Infinity` va `NaN` (hisoblash xatosi). `NaN` **«yopishqoq»**: u bilan har qanday amal `NaN` beradi (yagona istisno: `NaN ** 0` → `1`)."),
            ("code", {
                "code": '''console.log(1 / 0);          // Infinity
console.log("son emas" / 2); // NaN - hisoblash xatosi
console.log(NaN + 1);        // NaN
console.log(3 * NaN);        // NaN - yopishqoq
console.log(NaN ** 0);       // 1 - yagona istisno''',
                "out": '''Infinity
NaN
NaN
NaN
1''',
            }),
            ('idea', "JavaScript'da matematik amallar **xavfsiz**: skript halokatli xato bilan to'xtamaydi («o'lmaydi»). Eng yomon holda natija `NaN` bo'ladi. `typeof NaN` va `typeof Infinity` — ikkalasi ham `\"number\"`."),

            ('h', 'BigInt'),
            ('p', "`number` butun sonlarni faqat **±(2⁵³−1)** (ya'ni `9007199254740991`) diapazonida **aniq** saqlaydi; undan tashqarida aniqlik yo'qoladi. Ixtiyoriy uzunlikdagi butun sonlar uchun **`bigint`** turi bor — sonli literal oxiriga `n` qo'shiladi. (Kriptografiya, mikrosekundli timestamplar uchun kerak.)"),
            ("code", {
                "code": '''console.log(9007199254740991 + 1);  // 9007199254740992
console.log(9007199254740991 + 2);  // 9007199254740992 - xuddi shu! aniqlik yo'qoldi

const big = 1234567890123456789012345678901234567890n;
console.log(typeof big);            // bigint
console.log(9007199254740991n + 2n);// 9007199254740993n - aniq''',
                "out": '''9007199254740992
9007199254740992
bigint
9007199254740993n''',
            }),

            ('h', 'Satr — string va shablon'),
            ('p', "Satr **qo'shtirnoq** ichida bo'ladi. Uch turi bor: qo'sh `\"...\"`, bittalik `'...'` (ikkisi bir xil), va **teskari** `` `...` ``. Teskari qo'shtirnoq kengaytirilgan: `${...}` ichiga **ifoda** joylashga imkon beradi — ifoda hisoblanib, natija satrga qo'shiladi. Boshqa qo'shtirnoqlarda bunday joylash **ishlamaydi**. Alohida «belgi» (char) turi yo'q — hamma narsa `string`."),
            ("code", {
                "code": '''let name = "Ivan";
console.log(`Salom, ${name}!`);   // Salom, Ivan!
console.log(`natija: ${1 + 2}`);  // natija: 3
console.log("natija: ${1 + 2}");  // natija: ${1 + 2} - oddiy qo'shtirnoq joylamaydi''',
                "out": '''Salom, Ivan!
natija: 3
natija: ${1 + 2}''',
            }),

            ('h', 'boolean, null, undefined'),
            ('p', "**`boolean`** faqat ikki qiymat: `true`/`false` (taqqoslash natijasi ham bo'ladi). **`null`** — «hech narsa», «bo'sh», «noma'lum» ni bildiruvchi maxsus qiymat (boshqa tillardagi «nol ko'rsatkich» EMAS). **`undefined`** — «qiymat berilmagan»: e'lon qilingan, lekin qiymat berilmagan o'zgaruvchi `undefined` bo'ladi. Odatda «bo'sh» uchun `null`, «berilmagan» uchun `undefined` ishlatiladi."),
            ("code", {
                "code": '''let isGreater = 4 > 1;
console.log(isGreater);       // true (taqqoslash natijasi)

let age = null;
console.log(age);             // null

let x;
console.log(x);               // undefined - qiymat berilmagan''',
                "out": '''true
null
undefined''',
            }),

            ('h', "obyekt, symbol va typeof"),
            ('p', "Yuqoridagi yettisi **primitiv**. Sakkizinchisi — **`object`** — primitiv EMAS: ma'lumotlar to'plami va murakkabroq tuzilmalar uchun. **`symbol`** — obyektlarda noyob identifikator yaratish uchun. **`typeof`** operatori argument turini satr sifatida qaytaradi (`typeof x` yoki `typeof(x)`)."),
            ("code", {
                "files": {'index.html': '<p>typeof.</p>'},
                "code": '''console.log(typeof 0);          // number
console.log(typeof 10n);        // bigint
console.log(typeof "foo");      // string
console.log(typeof true);       // boolean
console.log(typeof undefined);  // undefined
console.log(typeof Symbol("id"));// symbol
console.log(typeof {a: 1});     // object
console.log(typeof null);       // object  <- TILDAGI XATO!
console.log(typeof alert);      // function''',
                "out": '''number
bigint
string
boolean
undefined
symbol
object
object
function''',
            }),
            ('warn', "`typeof null === \"object\"` — bu JavaScript yaratilgan paytdan qolgan **rasmiy tan olingan xato** (moslik uchun saqlab qolingan). Aslda `null` obyekt emas — alohida turdagi maxsus qiymat. `null` ni tekshirish uchun `x === null` ishlating. `typeof alert` esa `\"function\"` qaytaradi — funksiyalar texnik jihatdan obyekt, lekin `typeof` ularni alohida belgiláydi."),
            ("table", [
                ["Tur", "Nima", "Primitivmi?"],
                ["number", "butun/kasr, Infinity, NaN", "ha"],
                ["bigint", "ixtiyoriy uzunlikdagi butun (10n)", "ha"],
                ["string", "satrlar \"…\" '…' `…`", "ha"],
                ["boolean", "true / false", "ha"],
                ["null", "«hech narsa», «noma'lum»", "ha"],
                ["undefined", "«qiymat berilmagan»", "ha"],
                ["symbol", "noyob identifikatorlar", "ha"],
                ["object", "murakkab tuzilmalar (funksiya ham)", "YO'Q"],
            ]),

            ('summary', [
                "JavaScript'da **8** tur: 7 primitiv (number, bigint, string, boolean, null, undefined, symbol) + `object`.",
                "`number` butun sonlarni ±(2⁵³−1) gacha aniq; undan kattaroq butun — `bigint` (`10n`).",
                "Teskari qo'shtirnoq `${...}` bilan ifoda joylaydi.",
                "`null` — bo'sh/noma'lum; `undefined` — qiymat berilmagan.",
                "`typeof` tur nomini satr qaytaradi; `typeof null` → `\"object\"` — tildagi xato.",
            ]),
        ],
        "exercises": [
            ("JavaScript'da nechta asosiy ma'lumot turi bor?", ['8', 'sakkiz']),
            ("Ixtiyoriy uzunlikdagi butun son turi?", ['bigint', 'BigInt']),
            ("Qaysi qo'shtirnoq `${...}` bilan ifoda joylaydi? (bitta so'z)", ['teskari', 'backtick', 'teskari qo`shtirnoq']),
            ("`typeof null` natijasi?", ['object', '"object"']),
            ("Argument turini qaytaradigan operator?", ['typeof']),
        ],
        "quiz": [
            ("JavaScript'da nechta asosiy tur bor?", ['8', '5', '7', '10'], "Yetti primitiv + object."),
            ("«Dinamik tiplashtirilgan» til nima?", ["Turlar bor, lekin o'zgaruvchilar ularga bog'lanmagan", 'Turlar yo\'q', 'Har o\'zgaruvchi bitta turga bog\'langan', 'Faqat sonlar'], "Turga bog'lanmagan."),
            ("`number` qanday sonlarni ifodalaydi?", ['Butun va kasr', 'Faqat butun', 'Faqat kasr', 'Faqat musbat'], "Ikkalasini."),
            ("`1 / 0` natijasi?", ['Infinity', 'Xato', '0', 'NaN'], "Cheksizlik."),
            ("`NaN + 1` natijasi?", ['NaN', '1', 'NaN1', 'Xato'], "Yopishqoq."),
            ("`NaN ** 0` natijasi?", ['1', 'NaN', '0', 'Xato'], "Yagona istisno."),
            ("Matematik amal xatosi skriptni to'xtatadimi?", ["Yo'q — eng yomoni NaN", 'Ha, har doim', 'Faqat nolga bo\'lishda', 'Faqat strictda'], "Xavfsiz."),
            ("`${...}` qaysi qo'shtirnoqda ishlaydi?", ['Teskari `...`', 'Qo\'sh "..."', "Bittalik '...'", 'Barchasida'], "Faqat teskari."),
        ],
    },
]

HOMEWORK = [
    "1) Bir o'zgaruvchiga avval satr, keyin son berib, har safar `typeof` ni chiqaring.",
    "2) Teskari qo'shtirnoq bilan `Mening yoshim ${age}` kabi satr yasang.",
    "3) `null`, `undefined` va `NaN` uchun `typeof` natijalarini konsolda solishtiring.",
]

EXTRA = [
    ("`typeof \"salom\"` natijasi?", ['string', 'text', 'char', 'str'], "Satr."),
    ("`10n` qaysi tur?", ['bigint', 'number', 'string', 'symbol'], "n qo'shimchasi."),
    ("`null` nimani bildiradi?", ["«hech narsa»/«noma'lum»", 'Nol son', 'Bo\'sh massiv', 'Xato'], "Bo'sh qiymat."),
    ("`undefined` qachon paydo bo'ladi?", ["O'zgaruvchiga qiymat berilmaganda", 'Nolga bo\'lishda', 'Satr bo\'sh bo\'lganda', 'Hech qachon'], "Berilmagan."),
    ("`typeof alert` natijasi?", ['function', 'object', 'alert', 'undefined'], "Funksiya."),
]
