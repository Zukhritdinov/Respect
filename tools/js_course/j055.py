"""55-mavzu: Dekoratorlar va chaqiruvni yo'naltirish, call/apply (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 55,
    "group": "Chuqur",
    "title": "Dekoratorlar va chaqiruvni yo'naltirish, call/apply",
    "emoji": "🎁",
    "description": "Funksiyani o'zgartirmasdan unga yangi xatti-harakat qo'shadigan dekoratorlar (o'ramalar): shaffof keshlash, kontekstni uzatish uchun func.call, ko'p argumentlar uchun func.apply, chaqiruvni yo'naltirish va metodni «qarzga olish».",
}

LESSONS = [
    {
        "id": "55.1",
        "title": "Dekoratorlar va chaqiruvni yo'naltirish, call/apply",
        "body": [
            ('h', 'Shaffof keshlash (dekorator)'),
            ('p', "**Dekorator** — boshqa funksiyani qabul qilıb, uning **xatti-harakatını o'zgartiradıgan** o'rama (wrapper) funksiya. Masalan resurs talab qiluvchı, lekin barqaror natijalı `slow(x)` ni keshlovchı o'ramaga o'raymiz. Keshlash mantiqı **alohida** — asl kodni toza saqlaydı, va dekoratorni **istalgan funksiyaga** qayta ishlatish mumkin."),
            ("code", {
                "code": '''function slow(x) { return x * 100; }

function cachingDecorator(func) {
  let cache = new Map();
  return function(x) {
    if (cache.has(x)) return cache.get(x);
    let result = func(x);
    cache.set(x, result);
    return result;
  };
}
slow = cachingDecorator(slow);
console.log(slow(2));   // 200 (hisoblandi)
console.log(slow(2));   // 200 (keshdan)''',
                "out": '''200
200''',
            }),

            ('h', 'Kontekst muammosi va func.call'),
            ('p', "Yuqoridagi dekorator **obyekt metodlari** bilan ishlamaydi: `func(x)` chaqiruvı `this` ni **yo'qotadi**. Yechim — **`func.call(context, ...args)`** — funksiyani `this` ni **aniq belgilab** chaqiradı. `func.call(obj, 1, 2)` = `func(1, 2)`, lekin qo'shimcha `this = obj`."),
            ("code", {
                "code": '''function sayHi() { return this.name; }
let user = { name: "John" };
let admin = { name: "Admin" };
console.log(sayHi.call(user));    // John
console.log(sayHi.call(admin));   // Admin

function say(phrase) { return this.name + ": " + phrase; }
console.log(say.call(user, "Salom"));   // John: Salom''',
                "out": '''John
Admin
John: Salom''',
            }),
            ('idea', "Dekorator ichida `func(x)` o'rniga **`func.call(this, x)`** yozilsa, `this` to'g'rı uzatiladi — obyekt metodı ham keshlanadi."),

            ('h', 'Ko\'p argument va func.apply'),
            ('p', "Ko'p argumentlı funksiyani keshlash uchun: (1) `arguments` dan **xeshlash funksiyası** bilan bitta kalit yasaymız (`\"3,5\"`), (2) barcha argumentlarni uzatamız. **`func.apply(context, args)`** — `func.call(context, ...args)` bilan deyarli teng, faqat `apply` **psevdomassiv** (`arguments`) qabul qiladı. Barcha argumentlarni `this` bilan uzatısh — **chaqiruvni yo'naltirish** (call forwarding)."),
            ("code", {
                "code": '''function sum(a, b) { return this.prefix + (a + b); }
let ctx = { prefix: "Natija: " };
console.log(sum.call(ctx, 3, 5));    // call - ro'yxat
console.log(sum.apply(ctx, [3, 5])); // apply - massiv

// Chaqiruvni yo'naltirish (call forwarding):
let wrapper = function() { return sum.apply(this, arguments); };
console.log(wrapper.call(ctx, 10, 20));''',
                "out": '''Natija: 8
Natija: 8
Natija: 30''',
            }),

            ('h', 'Metodni qarzga olish'),
            ('p', "`arguments` — psevdomassiv, shuning uchun `arguments.join()` **ishlamaydi**. Lekin massiv metodını **qarzga olish** mumkin: **`[].join.call(arguments)`**. Bu ishlaydı, chunki `arr.join` ichki algoritmı `this[0]`, `this[1]`... ni birlashtiradı — u ataylab istalgan psevdomassiv `this` ga ruxsat beradı."),
            ("code", {
                "code": '''function hash() {
  try { return arguments.join(); }
  catch (e) { return e.name; }   // TypeError - psevdomassiv
}
console.log(hash(1, 2));

function hash2() {
  return [].join.call(arguments);   // metodni qarzga olish
}
console.log(hash2(1, 2));   // 1,2''',
                "out": '''TypeError
1,2''',
            }),

            ('summary', [
                "**Dekorator** — funksiyani o'zgartirmasdan xatti-harakat qo'shadıgan o'rama.",
                "**`func.call(ctx, a1, a2)`** — `this = ctx` bilan chaqiradı (argumentlar ro'yxat).",
                "**`func.apply(ctx, args)`** — xuddı shu, lekin `args` — **psevdomassiv**.",
                "**Chaqiruvni yo'naltirish**: `func.apply(this, arguments)` — kontekst + barcha argument.",
                "**Metodni qarzga olish**: `[].join.call(arguments)` — massiv metodını psevdomassivda.",
            ]),
        ],
        "exercises": [
            ("Funksiyani o'ramaga olıb xatti-harakatini o'zgartiradıgan — ... ?", ['dekorator', 'o`rama', 'wrapper']),
            ("`this` ni aniq belgilab chaqiradıgan metod (ro'yxat)?", ['call', 'func.call']),
            ("`this` ni belgilab psevdomassiv argumentlı metod?", ['apply', 'func.apply']),
            ("Massiv metodını psevdomassivda ishlatish — ... ?", ['metodni qarzga olish', 'qarzga olish', 'method borrowing']),
            ("`arguments.join()` ishlaydımı? (ha/yo'q)", ["yo'q", 'yoq']),
        ],
        "quiz": [
            ("Dekorator nima?", ['Funksiyani o\'raydıgan funksiya', 'Primitiv', 'Massiv', 'Obyekt metodı'], "Wrapper."),
            ("`func.call(obj, 1, 2)` nima qiladı?", ['this=obj bilan func(1,2)', 'Obyekt yaratadı', 'Xato', 'Massiv'], "Kontekst."),
            ("`call` va `apply` farqı?", ['call - ro\'yxat, apply - psevdomassiv', 'Teng', 'call tezroq doim', 'Farq yo\'q'], "Argument shakli."),
            ("Dekoratorda `this` ni qanday uzatamız?", ['func.call(this, ...)', 'func(...)', 'return', 'bind'], "To'g'rı kontekst."),
            ("Chaqiruvni yo'naltirish eng oddiy shaklı?", ['func.apply(this, arguments)', 'func()', 'return func', 'call()'], "Call forwarding."),
            ("`arguments.join()` nega xato?", ['Psevdomassiv - massiv emas', 'join yo\'q', 'arguments bo\'sh', 'Xato emas'], "Metodlar yo'q."),
            ("`[].join.call(arguments)` nima?", ['Metodni qarzga olish', 'Yangi massiv', 'Xato', 'Dekorator'], "Borrowing."),
            ("Dekoratorning afzalligı?", ['Qayta ishlatiladi, kod toza', 'Tezroq', 'Qisqa', 'Xato kam'], "Ajratilgan mantiq."),
        ],
    },
]

HOMEWORK = [
    "1) `cachingDecorator` yozıb, oddiy funksiyani keshlang.",
    "2) `sayHi.call(obj)` bilan bir funksiyani turlı obyekt kontekstida chaqiring.",
    "3) `[].join.call(arguments)` bilan `arguments` ni birlashtiring.",
]

EXTRA = [
    ("Dekorator asl funksiyani o'zgartiradımı?", ["Yo'q - o'raydı", 'Ha', 'Ba\'zan', 'Doim'], "Tashqaridan."),
    ("`func.call` birinchı argumentı?", ['Kontekst (this)', 'Argument', 'Massiv', 'null doim'], "this."),
    ("`func.apply` ikkinchı argumentı?", ['Argumentlar (psevdo)massivı', 'Kontekst', 'Son', 'Funksiya'], "args."),
    ("Nega `arr.join` psevdomassivda ishlaydı?", ['this[0], this[1]... ni oladı', 'Tasodifan', 'Faqat massivda', 'Ishlamaydi'], "Universal."),
    ("Dekorator asl funksiya xususiyatlarını?", ['Taqdim etmaydi (o\'rama)', 'Taqdim etadı', 'Nusxalaydı', 'O\'chiradı'], "Ehtiyot bo'ling."),
]
