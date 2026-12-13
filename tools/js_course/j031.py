"""31-mavzu: Taqqoslash operatorlari (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 31,
    "group": "Fundamental",
    "title": "Taqqoslash operatorlari",
    "emoji": "⚖️",
    "description": "> < >= <= == != va qat'iy === !==: natija boolean, satrlarni Unicode bo'yicha taqqoslash, turlarni songa aylantirish, null/undefined ning g'alati xatti-harakati va muammolardan qochish.",
}

LESSONS = [
    {
        "id": "31.1",
        "title": "Taqqoslash operatorlari",
        "body": [
            ('h', 'Taqqoslash operatorlari'),
            ('p', "JavaScript'da: katta/kichik `a > b`, `a < b`; katta/kichik yoki teng `a >= b`, `a <= b`; teng `a == b` (**qo'sh** tenglik — bittasi `=` tayinlash bo'lardi); teng emas `a != b`. **Natija doim boolean** (`true`/`false`) — uni o'zgaruvchiga saqlash mumkin."),
            ("code", {
                "code": '''console.log(2 > 1);    // true
console.log(2 == 1);   // false
console.log(2 != 1);   // true

let result = 5 > 4;
console.log(result);   // true''',
                "out": '''true
false
true
true''',
            }),

            ('h', 'Satrlarni taqqoslash'),
            ('p', "Satrlar **belgima-belgi**, leksikografik («alifbo») tartibda taqqoslanadi: avval birinchi belgilar, teng bo'lsa — keyingilari. Biri tugasa, **uzunroq** satr katta. Muhim: **registr muhim** — ichki Unicode jadvalida kichik harflar kodi kattaroq, shuning uchun `'a' > 'A'` (97 > 65)."),
            ("code", {
                "code": '''console.log('Z' > 'A');          // true
console.log('Kotlar' > 'Kod');   // true - K=K, o=o, t>d
console.log('Uyqu' > 'Uy');      // true - uzunroq katta
console.log('a' > 'A');          // true - kichik harf kodi kattaroq
console.log('a'.codePointAt(0), 'A'.codePointAt(0)); // 97 65''',
                "out": '''true
true
true
true
97 65''',
            }),

            ('h', 'Turli turlarni taqqoslash'),
            ('p', "Turli turdagi qiymatlar taqqoslanganda JavaScript ularni **songa** aylantirادi. Mantiqiy `true → 1`, `false → 0`. Shuning uchun `'01' == 1` → true (satr songa)."),
            ("code", {
                "code": '''console.log('2' > 1);     // true - '2' -> 2
console.log('01' == 1);   // true - '01' -> 1
console.log(true == 1);   // true
console.log(false == 0);  // true''',
                "out": '''true
true
true
true''',
            }),

            ('h', "Qat'iy taqqoslash — === va !=="),
            ('p', "Oddiy `==` turlarni songa aylantirgani uchun `0` ni `false` dan, bo'sh satrni `false` dan farqlamaydi. **Qat'iy tenglik `===`** turni **aylantirmasdan** tekshiradi: turlar har xil bo'lsa darhol `false`. `!==` — qat'iy tengsizlik. Kodni aniqroq qiladi — odatda `===` ni ishlating."),
            ("code", {
                "code": '''console.log(0 == false);    // true - == aylantiradi
console.log('' == false);   // true
console.log(0 === false);   // false - turlar har xil
console.log('' === false);  // false
console.log(1 !== "1");     // true - qat'iy tengsizlik''',
                "out": '''true
true
false
false
true''',
            }),

            ('h', 'null va undefined'),
            ('p', "`null` va `undefined` taqqoslash — alohida: `===` da ular **har xil** (turlar har xil); `==` da esa faqat **bir-biriga** teng va boshqa hech narsaga emas (tilning maxsus qoidasi). `< > <= >=` da songa aylantiriladi: `null → 0`, `undefined → NaN`."),
            ("code", {
                "code": '''console.log(null === undefined); // false - turlar har xil
console.log(null == undefined);  // true - maxsus qoida
console.log(+null, +undefined);  // 0 NaN''',
                "out": '''false
true
0 NaN''',
            }),
            ('warn', "**`null` va 0 ning g'alati taqqoslanishi:** `null >= 0` → **true** (taqqoslash `null` ni `0` deb ko'radi), lekin `null == 0` → **false** (`==` da `null` hech narsaga aylantirilmaydi). Ya'ni «katta yoki teng», lekin na katta, na teng!"),
            ("code", {
                "code": '''console.log(null > 0);   // false
console.log(null == 0);  // false
console.log(null >= 0);  // true  (!)''',
                "out": '''false
false
true''',
            }),

            ('h', "Taqqoslab bo'lmaydigan undefined"),
            ('p', "`undefined` ning son bilan **har qanday** taqqoslanishi `false`: `< > <= >=` da u `NaN` ga aylanadi, `NaN` esa har qanday taqqoslashda `false` beradi (hatto `NaN == NaN` → `false`!); `==` da esa `undefined` faqat `null`/`undefined` ga teng."),
            ("code", {
                "code": '''console.log(undefined > 0);   // false - NaN
console.log(undefined < 0);   // false - NaN
console.log(undefined == 0);  // false
console.log(NaN == NaN);      // false - NaN o'ziga ham teng emas!''',
                "out": '''false
false
false
false''',
            }),
            ('idea', "**Muammolardan qochish:** `null`/`undefined` bo'lishi mumkin o'zgaruvchilar bilan `>= > < <=` ishlatmang — avval `=== null` yoki `=== undefined` deb alohida tekshiring. Umuman `==` o'rniga `===` ni odat qiling."),

            ('summary', [
                "Taqqoslash natijasi — **boolean**.",
                "Satrlar belgima-belgi (Unicode) taqqoslanadi; registr muhim.",
                "Turli turlar songa aylantiriladi — istisno: `===`/`!==`.",
                "`null == undefined` → true; boshqa hech narsaga teng emas.",
                "`NaN` hech narsaga (o'ziga ham) teng emas; `null/undefined` bilan `>=<=` dan ehtiyot bo'ling.",
            ]),
        ],
        "exercises": [
            ("Taqqoslash operatorlari qaysi turdagi qiymat qaytaradi?", ['boolean', 'mantiqiy', 'mantiqiy']),
            ("Qat'iy tenglik operatori?", ['===']),
            ("`null == undefined` natijasi?", ['true']),
            ("`NaN == NaN` natijasi?", ['false']),
            ("`'a' > 'A'` natijasi? (true/false)", ['true']),
        ],
        "quiz": [
            ("Taqqoslash natijasi qaysi tur?", ['boolean', 'number', 'string', 'object'], "Mantiqiy."),
            ("Satrlar qanday taqqoslanadi?", ['Belgima-belgi (Unicode)', 'Uzunlik bo\'yicha', 'Tasodifiy', 'Songa aylantirib'], "Leksikografik."),
            ("`'a' > 'A'` natijasi?", ['true', 'false', 'NaN', 'Xato'], "Kichik kodi kattaroq."),
            ("Turli turlar `==` da qanday taqqoslanadi?", ['Songa aylantiriladi', 'Satrga', 'Taqqoslanmaydi', 'Har doim false'], "Songa."),
            ("`0 === false` natijasi?", ['false', 'true', '0', 'NaN'], "Turlar har xil."),
            ("`null == undefined` natijasi?", ['true', 'false', 'null', 'Xato'], "Maxsus qoida."),
            ("`null >= 0` natijasi?", ['true', 'false', 'null', 'NaN'], "Songa: 0 >= 0."),
            ("`NaN == NaN` natijasi?", ['false', 'true', 'NaN', 'Xato'], "O'ziga ham teng emas."),
        ],
    },
]

HOMEWORK = [
    "1) `0 == false`, `0 === false`, `'' == false` natijalarini konsolda solishtiring.",
    "2) `null > 0`, `null == 0`, `null >= 0` ni chiqarib, nega g'alati ekanini tushuntiring.",
    "3) Ikki satrni `>` bilan taqqoslab, `codePointAt(0)` bilan birinchi belgilar kodini ko'ring.",
]

EXTRA = [
    ("`2 == '2'` natijasi?", ['true', 'false', 'NaN', 'Xato'], "== aylantirादi."),
    ("`2 === '2'` natijasi?", ['false', 'true', 'NaN', 'Xato'], "Turlar har xil."),
    ("`'B' > 'A'` natijasi?", ['true', 'false', 'NaN', 'Xato'], "Unicode."),
    ("`undefined == null` natijasi?", ['true', 'false', 'NaN', 'Xato'], "Maxsus qoida."),
    ("Qaysi operator turni aylantirmaydi?", ['===', '==', '>', '<='], "Qat'iy."),
]
