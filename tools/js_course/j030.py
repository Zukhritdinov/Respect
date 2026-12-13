"""30-mavzu: Asosiy operatorlar, matematika (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 30,
    "group": "Fundamental",
    "title": "Asosiy operatorlar, matematika",
    "emoji": "➗",
    "description": "Unar va binar operatorlar, % va **, satrlarni + bilan birlashtirish, unar plyus, operatorlar ustuvorligi, tayinlash qiymat qaytarishi, +=, ++/-- (prefiks va postfiks).",
}

LESSONS = [
    {
        "id": "30.1",
        "title": "Asosiy operatorlar, matematika",
        "body": [
            ('h', 'Atamalar: unar, binar, operand'),
            ('p', "**Operand** — operator qo'llanadigan narsa (`5 * 2` da 5 va 2 — operandlar). **Unar** operator bitta operandga qo'llanadi (masalan unar minus `-x` ishorani teskarisiga o'zgartiradi). **Binar** operator ikki operandga qo'llanadi (masalan ayirish `a - b`)."),
            ("code", {
                "code": '''let x = 1;
console.log(-x);        // -1 - unar minus

let a = 1, b = 3;
console.log(b - a);     // 2 - binar minus''',
                "out": '''-1
2''',
            }),

            ('h', 'Matematika: % va **'),
            ('p', "Operatorlar: `+`, `-`, `*`, `/`, qoldiq `%`, daraja `**`. **`%`** — foizga aloqasi yo'q: `a % b` — `a` ni `b` ga butun bo'lgandagi **qoldiq**. **`**`** — darajaga ko'tarish (`a ** b` = aᵇ); butun bo'lmagan daraja ham ishlaydi (`4 ** 0.5` — kvadrat ildiz)."),
            ("code", {
                "code": '''console.log(5 % 2);       // 1 - qoldiq
console.log(8 % 3);       // 2
console.log(2 ** 10);     // 1024
console.log(4 ** (1/2));  // 2 - kvadrat ildiz
console.log(27 ** (1/3)); // 3 - kub ildiz''',
                "out": '''1
2
1024
2
3''',
            }),

            ('h', "Binar + satrlarni birlashtiradi"),
            ('p', "Odatda `+` sonlarni qo'shadi. Lekin operandlardan **kamida bittasi satr** bo'lsa, `+` ularni **birlashtiradi** (ikkinchisini ham satrga aylantiradi). Boshqa arifmetik operatorlar esa **doim songa** aylantiradi. `2 + 2 + '1'` → `\"41\"` (chapdan o'ngga: avval `2+2=4`, keyin `4 + '1' = '41'`)."),
            ("code", {
                "code": '''console.log('1' + 2);        // "12"
console.log(2 + '1');        // "21"
console.log(2 + 2 + '1');    // "41" - "221" emas!
console.log(6 - '2');        // 4 - minus songa aylantiradi
console.log('6' / '2');      // 3''',
                "out": '''12
21
41
4
3''',
            }),

            ('h', 'Unar + — songa aylantirish'),
            ('p', "Unar plyus songa hech narsa qilmaydi, lekin operand son bo'lmasa — uni **songa aylantiradi** (`Number(...)` bilan bir xil, faqat qisqaroq). Forma maydonlari satr bo'lgani uchun qo'lay: `+apples + +oranges` — avval unar plyuslar satrni songa aylantiradi, keyin binar `+` qo'shadi."),
            ("code", {
                "code": '''console.log(+true);    // 1
console.log(+"");      // 0

let apples = "2", oranges = "3";
console.log(apples + oranges);     // "23" - birlashtirish
console.log(+apples + +oranges);   // 5 - songa aylantirib qo'shish''',
                "out": '''1
0
23
5''',
            }),

            ('h', 'Operatorlar ustuvorligi'),
            ('p', "Ifodada bir nechta operator bo'lsa, tartib **ustuvorlik** bilan belgilanadi. Raqami kattaroq oldinroq bajariladi; tenglik bo'lsa — **chapdan o'ngga**. **Qavslar** ustuvorlikdan kuchli. Unar operatorlar (unar +/−: 15) mos binar operatorlardan (12/13) yuqori; `**` (14) `*` (13) dan yuqori; tayinlash `=` (2) eng past."),
            ("table", [
                ["Ustuvorlik", "Nomi", "Belgi"],
                ["15", "unar plyus / minus", "+  -"],
                ["14", "daraja", "**"],
                ["13", "ko'paytirish / bo'lish", "*  /"],
                ["12", "qo'shish / ayirish", "+  -"],
                ["2", "tayinlash", "="],
            ]),
            ("code", {
                "code": '''console.log(1 + 2 * 2);    // 5 - ko'paytirish oldin
console.log((1 + 2) * 2);  // 6 - qavs kuchli
console.log(2 ** 3 * 2);   // 16 - daraja oldin''',
                "out": '''5
6
16''',
            }),

            ('h', 'Tayinlash qiymat qaytaradi, zanjir'),
            ('p', "`=` ham operator: `x = value` — qiymatni `x` ga yozadi **va uni qaytaradi**. Shu tufayli **zanjirli tayinlash** ishlaydi: `a = b = c = 2 + 2` o'ngdan chapga — avval `2+2`, keyin `c`, `b`, `a` ga. (Bunday hiylalar kodni o'qishni osonlashtirmaydi — odatda alohida qatorda yozgan ma'qul.)"),
            ("code", {
                "code": '''let a, b, c;
a = b = c = 2 + 2;
console.log(a, b, c);   // 4 4 4''',
                "out": "4 4 4",
            }),

            ('h', "Qisqartma: +=, va ++/--"),
            ('p', "`n = n + 5` ni `n += 5` deb qisqartirish mumkin (`-=`, `*=`, `/=`, `**=` ham). Ularning ustuvorligi oddiy tayinlash kabi past: `n *= 3 + 5` → `n *= 8`. **Inkrement `++`** o'zgaruvchini 1 ga oshiradi, **dekrement `--`** 1 ga kamaytiradi (faqat o'zgaruvchiga — `5++` xato)."),
            ("code", {
                "code": '''let n = 2;
n += 5;        // 7
n *= 2;        // 14
console.log(n);

let m = 2;
m *= 3 + 5;    // m *= 8 -> 16
console.log(m);''',
                "out": '''14
16''',
            }),

            ('h', 'Prefiks va postfiks'),
            ('p', "`++`/`--` o'zgaruvchidan **oldin** (prefiks: `++counter`) yoki **keyin** (postfiks: `counter++`) turishi mumkin. Ikkalasi ham 1 ga oshiradi — farq faqat **qaytaradigan qiymatda**: **prefiks** yangi qiymatni, **postfiks** eski (oshirishdan oldingi) qiymatni qaytaradi."),
            ("code", {
                "code": '''let a = 1;
let x = ++a;    // prefiks: oshiradi va YANGI qiymatni qaytaradi
console.log(x, a);   // 2 2

let b = 1;
let y = b++;    // postfiks: ESKI qiymatni qaytaradi, keyin oshiradi
console.log(y, b);   // 1 2''',
                "out": '''2 2
1 2''',
            }),
            ('tip', "`++`/`--` ni ifoda ichida ishlatish mumkin, lekin kodni **kamroq o'qiladigan** qiladi. «Bir qator — bitta amal» uslubini afzal ko'ring. Bitli operatorlar (`&`, `|`, `^`, `~`, `<<`, `>>`) va «vergul» operatori kam ishlatiladi."),

            ('summary', [
                "Unar — bitta operand, binar — ikki operand.",
                "`%` — qoldiq, `**` — daraja.",
                "Binar `+` satr bilan — **birlashtiradi**; qolgan amallar **songa** aylantirادi.",
                "Unar `+` — songa aylantirish (`Number` kabi).",
                "Ustuvorlik tartibni belgilaydi; qavs kuchli; prefiks — yangi, postfiks — eski qiymat.",
            ]),
        ],
        "exercises": [
            ("`7 % 3` natijasi?", ['1']),
            ("`2 ** 5` natijasi?", ['32']),
            ("`2 + 2 + '1'` natijasi?", ['41', '"41"']),
            ("Songa aylantiruvchi unar operator belgisi?", ['+']),
            ("Postfiks `b++` qaysi qiymatni qaytaradi?", ['eski', 'eskisini', 'oldingi']),
        ],
        "quiz": [
            ("`%` operatori nima qaytaradi?", ['Qoldiqni', 'Foizni', 'Bo\'linmani', 'Darajani'], "Qoldiq."),
            ("`2 ** 4` natijasi?", ['16', '8', '6', '24'], "Daraja."),
            ("`2 + 2 + '1'` natijasi?", ['"41"', '"221"', '5', '"5"'], "Chapdan o'ngga."),
            ("Binar `+` bir operand satr bo'lsa?", ['Birlashtiradi (ikkinchisini ham satrga)', 'Songa qo\'shadi', 'Xato', 'NaN'], "Konkatenatsiya."),
            ("Unar `+` son bo'lmagan operandni?", ['Songa aylantiradi', 'Satrga aylantiradi', 'O\'zgartirmaydi', 'Xato'], "Number kabi."),
            ("Qaysi ustuvorlik yuqori?", ['** (daraja)', '* (ko\'paytirish)', '+ (qo\'shish)', '= (tayinlash)'], "Daraja 14."),
            ("Prefiks `++a` qaysi qiymatni qaytaradi?", ['Yangi (oshirilgan)', 'Eski', 'undefined', '0'], "Yangi."),
            ("`5++` nima bo'ladi?", ['Xato — faqat o\'zgaruvchiga', '6', '5', 'NaN'], "Faqat o'zgaruvchiga."),
        ],
    },
]

HOMEWORK = [
    "1) `% ` va `**` bilan bir nechta ifoda hisoblab ko'ring.",
    "2) `+apples + +oranges` va `apples + oranges` farqini ikki satr qiymat bilan ko'ring.",
    "3) Prefiks va postfiks `++` ni `let a=5` ga qo'llab, qaytgan qiymatlarni solishtiring.",
]

EXTRA = [
    ("`10 % 4` natijasi?", ['2', '2.5', '0', '40'], "Qoldiq."),
    ("`3 ** 3` natijasi?", ['27', '9', '6', '33'], "Daraja."),
    ("`'5' - 2` natijasi?", ['3', '"52"', '"3"', 'NaN'], "Minus songa."),
    ("`'5' + 2` natijasi?", ['"52"', '7', '3', '52'], "Plyus birlashtirادi."),
    ("`=` operatorining ustuvorligi?", ['Eng past — amallardan keyin', 'Eng yuqori', 'O\'rtada', 'Yo\'q'], "2."),
]
