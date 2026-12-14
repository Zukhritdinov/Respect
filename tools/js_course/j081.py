"""81-mavzu: Generatorlar (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 81,
    "group": "Chuqur",
    "title": "Generatorlar",
    "emoji": "⏯",
    "description": "Oddiy funksiyalar bitta qiymat qaytaradi. Generatorlar esa talab bo'yicha birin-ketin ko'p qiymat «hosil qiladi» (yield). Ular iteratsiya qilinadigan obyektlar bilan ishlaydi, yield* bilan kompozitsiya qilinadi va tashqi kod bilan ikki tomonlama ma'lumot almashadi (next(value), throw).",
}

LESSONS = [
    {
        "id": "81.1",
        "title": "Generatorlar",
        "body": [
            ('h', 'Generator funksiya'),
            ('p', "Oddiy funksiya **bitta** qiymat qaytaradı. **Generator** esა talab bo'yicha **birin-ketin ko'p qiymat** hosil qiladı (**yield**). E'lon qilιsh: **`function*`** («generator funksiya»). Chaqirilganda u kodını **bajarmaydi** — bajarilishnı boshqarιsh uchun maxsus **«generator» obyektı** qaytaradı."),
            ("code", {
                "code": '''function* generateSequence() {
  yield 1;
  yield 2;
  return 3;
}

// "generator funksiya" "generator" obyektini yaratadi (kod hali ishlamadi)
let generator = generateSequence();
console.log(String(generator));   // [object Generator]''',
                "out": "[object Generator]",
            }),

            ('h', 'next() metodı'),
            ('p', "Asosiy metod — **`next()`**: u kodnı eng yaqın **`yield`** gacha bajaradı va **to'xtaydı**, qiymatnı tashqarıga qaytaradı. Natija har doim ikkı xususiyatlı obyekt: **`value`** (yield qiymati) va **`done`** (tugasa `true`, aks holda `false`). `return` qiymati **`done: true`** bilan keladı; keyingı chaqiruvlar **`{value: undefined, done: true}`**."),
            ("code", {
                "code": '''function* generateSequence() {
  yield 1;
  yield 2;
  return 3;
}

let generator = generateSequence();
console.log(JSON.stringify(generator.next()));   // {value:1, done:false}
console.log(JSON.stringify(generator.next()));   // {value:2, done:false}
console.log(JSON.stringify(generator.next()));   // {value:3, done:true}
console.log(JSON.stringify(generator.next()));   // {done:true} — endi tugagan''',
                "out": '''{"value":1,"done":false}
{"value":2,"done":false}
{"value":3,"done":true}
{"done":true}''',
            }),

            ('h', 'Generatorlarnı iteratsiya qilιsh (for..of)'),
            ('p', "`next()` borlιgi sabablı, generatorlar **iteratsiya qilinadıgan** obyektlar — ularnı **`for..of`** bilan aylanıb chiqamız. E'tibor: `for..of` **`done: true`** li oxirgı qiymatnı (ya'nı `return`nı) **e'tiborsız** qoldiradı — barcha qiymat kerak bo'lsa, ularnı **`yield`** bilan qaytaring."),
            ("code", {
                "code": '''function* gen() { yield 1; yield 2; return 3; }
for (let v of gen()) console.log(v);        // 1, 2 — 3 CHIQMAYDI!

function* genAll() { yield 1; yield 2; yield 3; }
for (let v of genAll()) console.log(v);     // 1, 2, 3''',
                "out": '''1
2
1
2
3''',
            }),

            ('h', 'Yoyιsh operatorı (...)'),
            ('p', "Generator iteratsiya qilinadıgan bo'lgani uchun **yoyιsh operatorı `...`** bilan ham ishlaydı — uni massivga aylantiradı."),
            ("code", {
                "code": '''function* gen() { yield 1; yield 2; yield 3; }

let sequence = [0, ...gen()];
console.log(sequence.join(","));   // 0,1,2,3''',
                "out": "0,1,2,3",
            }),

            ('h', 'Iteratsiya qilinadıgan obyektlar uchun generatorlar'),
            ('p', "Generatorlar JS'ga aynan **iteratsiya qilinadıgan obyektlarnı soddalashtirιsh** uchun qo'shilgan. `range` obyektıning iteratorını generator bilan **ancha ixcham** yozamız — `*[Symbol.iterator]()`."),
            ("code", {
                "code": '''let range = {
  from: 1,
  to: 5,

  *[Symbol.iterator]() {   // [Symbol.iterator]: function*() qisqa yozuvi
    for (let value = this.from; value <= this.to; value++) {
      yield value;
    }
  },
};

console.log([...range].join(","));   // 1,2,3,4,5''',
                "out": "1,2,3,4,5",
            }),

            ('h', 'Cheksız generatorlar'),
            ('p', "Generator qiymatnı **cheksız** qaytarishı mumkin (`while (true)`). Bunday generator bo'yicha `for..of` da **`break`** (yoki `return`) **shart** — aks holda tsikl abadiy davom etadı va skript «qotıb qoladı»."),
            ("code", {
                "code": '''function* naturals() {
  let n = 1;
  while (true) yield n++;    // cheksiz!
}

let result = [];
for (let n of naturals()) {
  if (n > 5) break;          // to'xtatamiz!
  result.push(n * n);
}
console.log(result.join(","));   // 1,4,9,16,25''',
                "out": "1,4,9,16,25",
            }),

            ('h', 'Generatorlar kompozitsiyası: yield*'),
            ('p', "**`yield*`** bajarilishnı **boshqa generatorga topshiradı** (delegatsiya): u ichkı generatornı aylanıb chiqıb, chiqishını shaffof tashqarıga yo'naltiradı — go'yo qiymatlar tashqı generator tomonıdan hosil qilingandek. Qo'shimcha xotira ishlatmaydi."),
            ("code", {
                "code": '''function* generateSequence(start, end) {
  for (let i = start; i <= end; i++) yield i;
}

function* generatePasswordCodes() {
  yield* generateSequence(48, 57);   // 0..9
  yield* generateSequence(65, 90);   // A..Z
  yield* generateSequence(97, 122);  // a..z
}

let str = "";
for (let code of generatePasswordCodes()) str += String.fromCharCode(code);
console.log(str);''',
                "out": "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz",
            }),

            ('h', 'yield — ikkı tomonlama yo\'l'),
            ('p', "`yield` nafaqat natijanı tashqarıga **qaytaradı**, balkı tashqarıdan qiymatnı generatorga **uzatadı** ham. **`generator.next(arg)`** da `arg` o'sha `yield` ning **natijasıga** aylanadı. Birinchı `next()` — har doim argumentsız (bajarilishnı boshlaydı)."),
            ("code", {
                "code": '''function* gen() {
  let result = yield "2 + 2 = ?";   // (*) savol beramiz, javobni kutamiz
  console.log("generator oldi: " + result);
}

let generator = gen();

let question = generator.next().value;   // <-- yield qiymat qaytardi
console.log(question);                    // 2 + 2 = ?

generator.next(4);                        // --> 4 ni generatorga uzatamiz''',
                "out": '''2 + 2 = ?
generator oldi: 4''',
            }),

            ('h', '«Ping-pong»'),
            ('p', "Har bir **`next(value)`** generatorga qiymat uzatadı — u joriy `yield` natijasıga aylanadı, bajarilιsh davom etadı va **keyingı `yield`** ifodasını oladı. Shundaı qilıb tashqı kod va generator **navbat bilan** ma'lumot almashadı."),
            ("code", {
                "code": '''function* gen() {
  let ask1 = yield "2 + 2 = ?";
  console.log("ask1 = " + ask1);
  let ask2 = yield "3 * 3 = ?";
  console.log("ask2 = " + ask2);
}

let generator = gen();
console.log(generator.next().value);    // 2 + 2 = ?
console.log(generator.next(4).value);   // 3 * 3 = ?
console.log(generator.next(9).done);    // true''',
                "out": '''2 + 2 = ?
ask1 = 4
3 * 3 = ?
ask2 = 9
true''',
            }),

            ('h', 'generator.throw — xatonı uzatιsh'),
            ('p', "Tashqı kod generatorga faqat natijanı emas, **xatonı** ham uzata oladı: **`generator.throw(err)`** — `err` o'sha `yield` qatorıda **istisno** sifatıda yuz beradı. Uni generator ichidagi **`try..catch`** ushlaydı."),
            ("code", {
                "code": '''function* gen() {
  try {
    let result = yield "2 + 2 = ?";       // (1) shu qatorda istisno
    console.log("bu qatorga yetmaydi");
  } catch (e) {
    console.log("ushladi: " + e.message);
  }
}

let generator = gen();
console.log(generator.next().value);                       // 2 + 2 = ?
generator.throw(new Error("Javob bazamda topilmadi"));     // (2)''',
                "out": '''2 + 2 = ?
ushladi: Javob bazamda topilmadi''',
            }),

            ('h', 'Xato generatordan chiqsa'),
            ('p', "Generator ichida **ushlanmasa**, xato oddiy istisno kabı `generator.throw` qatorıga «tushıb chiqadı» — uni **tashqı kodda** `try..catch` bilan ushlash mumkın."),
            ("code", {
                "code": '''function* generate() {
  let result = yield "2 + 2 = ?";    // shu qatorda xato (ushlanmaydi)
}

let generator = generate();
generator.next();

try {
  generator.throw(new Error("Javob bazamda topilmadi"));
} catch (e) {
  console.log("tashqarida ushladi: " + e.message);
}''',
                "out": "tashqarida ushladi: Javob bazamda topilmadi",
            }),

            ('summary', [
                "Generatorlar **`function* f() {…}`** bilan yaratiladi; ichida **`yield`** operatorı ishlatiladi.",
                "**`next()`** kodnı eng yaqın `yield` gacha bajaradı va **`{value, done}`** qaytaradı; `return` → `done: true`.",
                "Generator **iteratsiya qilinadıgan** — `for..of` va `...` bilan ishlaydı (`for..of` `return`nı o'tkazıb yuboradı).",
                "**`yield*`** boshqa generatorga delegatsiya qiladı (kompozitsiya); cheksız generatorda `for..of` ga **`break`** kerak.",
                "`yield` **ikkı tomonlama**: `next(value)` qiymatnı, **`throw(err)`** xatonı generatorga uzatadı.",
            ]),
        ],
        "exercises": [
            ("Generator funksiya qanday e'lon qilinadı?", ['function*', 'function *', 'function* f']),
            ("Generator ichidagi operator?", ['yield']),
            ("Generatornı davom ettiradıgan metod?", ['next', 'next()']),
            ("Boshqa generatorga delegatsiya?", ['yield*']),
            ("Generatorga xato uzatιsh?", ['throw', 'generator.throw', 'throw()']),
        ],
        "quiz": [
            ("`function* f()` chaqirilsa nima qaytadı?", ['Generator obyektı', 'Natija', 'undefined', 'Massiv'], "Kod hali ishlamaydi."),
            ("`next()` nimani qaytaradı?", ['{value, done}', 'Faqat qiymat', 'Faqat done', 'Massiv'], "Ikkı xususiyat."),
            ("`return 3` — `next()` da?", ['{value:3, done:true}', '{value:3, done:false}', 'Xato', '3'], "done true."),
            ("`for..of` generatorda `return`?", ['O\'tkazıb yuboradı', 'Chiqaradı', 'Xato', 'To\'xtatadı'], "done:true e'tiborsız."),
            ("`yield*` nima qiladı?", ['Boshqa generatorga delegatsiya', 'Qiymat qaytaradı', 'To\'xtatadı', 'Xato'], "Kompozitsiya."),
            ("Cheksız generatorda `for..of`?", ['break kerak', 'O\'zı tugaydı', 'Xato', 'Avtomatık'], "Aks holda qotadı."),
            ("`next(4)` — `4` nima bo'ladı?", ['yield natijası', 'Yangı qiymat', 'Xato', 'done'], "Ikkı tomonlama."),
            ("`generator.throw(e)`?", ['yield qatorıda istisno', 'Qiymat uzatadı', 'To\'xtatadı', 'return'], "try..catch ushlaydı."),
        ],
    },
]

HOMEWORK = [
    "1) `function*` bilan 1..3 ni `yield` qiladıgan generator yozıb, `for..of` bilan chiqaring.",
    "2) `range` obyektının iteratorını `*[Symbol.iterator]()` generatorı bilan yozing.",
    "3) `yield` orqalı tashqı koddan javob olıb, `next(value)` bilan uzatıb ko'ring (ping-pong).",
]

EXTRA = [
    ("`function* f` vs `function *f`?", ['Farqı yo\'q (ikkalası to\'g\'rı)', 'Birinchisi xato', 'Ikkinchisi xato', 'Har xil ishlaydı'], "Odatda birinchı."),
    ("Generator necha marta iteratsiya qilinadı?", ['Bir marta (tugasa tamom)', 'Cheksız', 'Ikkı marta', 'Doim'], "Qayta yaratιsh kerak."),
    ("`...gen()` nima beradı?", ['Massiv (qiymatlar)', 'Generator', 'undefined', 'Xato'], "Yoyιsh."),
    ("`yield*` xotira ishlatadımı?", ['Yo\'q (oraliq saqlamaydi)', 'Ha, ko\'p', 'Faqat massivda', 'Doim'], "Shaffof."),
    ("Birinchı `next(arg)` dagi arg?", ['E\'tiborsız (bajarilishnı boshlaydı)', 'yield natijası', 'Xato', 'return'], "Faqat 2-dan boshlab."),
]
