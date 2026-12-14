"""88-mavzu: Karring (currying) (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 88,
    "group": "Chuqur",
    "title": "Karring (currying)",
    "emoji": "🍛",
    "description": "Karring — funksiyani f(a, b, c) o'rniga f(a)(b)(c) ko'rinishida argument qabul qiladigan qilib o'zgartirish. U funksiyani chaqirmaydi — faqat o'zgartiradi. Oddiy curry, ko'p argumentli «ilg'or» variant va qisman qo'llanish.",
}

_CURRY = '''function curry(func) {
  return function curried(...args) {
    if (args.length >= func.length) {
      return func.apply(this, args);              // (1) yetarli — chaqiramiz
    } else {
      return function (...args2) {
        return curried.apply(this, args.concat(args2));  // (2) qisman — yig'amiz
      };
    }
  };
}'''

LESSONS = [
    {
        "id": "88.1",
        "title": "Karring (currying)",
        "body": [
            ('h', 'Karring nima?'),
            ('p', "**Karring (currying)** — funksiyanı shunday o'zgartirιshkı, u argumentlarnı `f(a, b, c)` emas, **`f(a)(b)(c)`** ko'rinishıda qabul qilsın. Karring funksiyanı **chaqirmaydi** — faqat **o'zgartiradı**. Ikkı argumentlı oddiy `curry(f)` — ikkita o'rovchı: birinchı chaqiruv `a` nı leksik muhitda eslaydı, ikkinchisı asl funksiyanı chaqiradı."),
            ("code", {
                "code": '''function curry(f) {
  return function (a) {
    return function (b) {
      return f(a, b);
    };
  };
}

function sum(a, b) { return a + b; }

let curriedSum = curry(sum);
console.log(curriedSum(1)(2));   // 3''',
                "out": "3",
            }),

            ('h', 'Ilg\'or amalga oshirιsh (ikkı xil chaqiruv)'),
            ('p', "Ilg'orroq `curry` (lodash'ning `_.curry` kabı) funksiyanı **ham odatdagidek**, **ham qisman** chaqirιsh imkonını beradı: argumentlar yetarlı bo'lsa — darhol chaqiradı, aks holda **qisman qo'llanilgan** funksiyanı qaytaradı."),
            ("code", {
                "code": _CURRY + '''

function sum(a, b) { return a + b; }

let curriedSum = curry(sum);
console.log(curriedSum(1, 2));   // 3 — odatdagidek
console.log(curriedSum(1)(2));   // 3 — qisman''',
                "out": '''3
3''',
            }),

            ('h', 'Karring? Nima uchun? (qisman qo\'llash)'),
            ('p', "Karring **qisman funksiyalarnı** oson yasaydı. Masalan, `log(time, level, message)` — karringdan keyin **hamon odatdagidek** ishlaydı, lekin birinchı argumentnı qotirıb (`logNow = log(\"10:00\")`) qulay yordamchı funksiyalar yasaymız."),
            ("code", {
                "code": _CURRY + '''

function log(time, level, message) {
  return "[" + time + "] [" + level + "] " + message;
}

log = curry(log);

console.log(log("10:00", "DEBUG", "ishga tushdi"));   // to'liq
console.log(log("10:00")("DEBUG")("ishga tushdi"));   // karringli

let logNow = log("10:00");          // birinchi argument qotirildi
console.log(logNow("INFO", "xabar"));

let debugNow = logNow("DEBUG");     // yana bir qisman qo'llash
console.log(debugNow("xabar"));''',
                "out": '''[10:00] [DEBUG] ishga tushdi
[10:00] [DEBUG] ishga tushdi
[10:00] [INFO] xabar
[10:00] [DEBUG] xabar''',
            }),

            ('h', 'Ilg\'or karring — qanday ishlaydı'),
            ('p', "`curried(...args)`: agar **`args.length >= func.length`** (argumentlar yetarlı) bo'lsa — asl funksiyanı chaqiradı **(1)**; aks holda oldingı argumentlarnı yangilarıga **qo'shıb** `curried` nı qayta chaqiradıgan o'rovchı qaytaradı **(2)**. `sum(a,b,c)` da `sum.length = 3`, shuning uchun argumentlar har xil guruhlansa ham, funksiya **faqat 3 ta yig'ilgach** chaqiladi."),
            ("code", {
                "code": _CURRY + '''

function sum(a, b, c) { return a + b + c; }

let curriedSum = curry(sum);
console.log(curriedSum(1, 2, 3));   // 6 — odatdagidek
console.log(curriedSum(1)(2, 3));   // 6 — guruhlangan
console.log(curriedSum(1)(2)(3));   // 6 — to'liq karring''',
                "out": '''6
6
6''',
            }),

            ('h', 'Faqat argumentları soni qat\'iy funksiyalar'),
            ('p', "Karring uchun funksiyanıng argumentları soni **qat'iy** bo'lιshi kerak. **Qoldıq parametrlı** (`f(...args)`) funksiyanı karring qilıb bo'lmaydi — uning **`length`'ı 0**, shuning uchun u darhol chaqiladı."),
            ("code", {
                "code": _CURRY + '''

function sumAll(...nums) {
  return nums.reduce((a, b) => a + b, 0);
}
console.log(sumAll.length);   // 0

let c = curry(sumAll);
console.log(c(1));   // 1 — args.length (1) >= 0, darhol chaqirildi

try {
  c(1)(2);   // c(1) son qaytardi — uni chaqirib bo'lmaydi
} catch (e) {
  console.log(e.name);   // TypeError
}''',
                "out": '''0
1
TypeError''',
            }),

            ('summary', [
                "**Karring** — `f(a, b, c)` nı **`f(a)(b)(c)`** ga aylantiradı; funksiyanı **chaqirmaydi**, o'zgartiradı.",
                "Oddiy `curry` — bir nechta o'rovchı; har chaqiruv argumentnı **leksik muhitda** eslaydı.",
                "Ilg'or `curry` **ikkı xil** chaqiruvnı qo'llaydı: yetarlı bo'lsa chaqiradı, aks holda **qisman** qaytaradı.",
                "Karring **qisman funksiyalarnı** oson yasaydı (`logNow = log(\"10:00\")`).",
                "Karring uchun argumentları soni **qat'iy** bo'lsın — qoldıq parametrlı (`length = 0`) funksiya mos emas.",
            ]),
        ],
        "exercises": [
            ("f(a,b,c) nı f(a)(b)(c) ga aylantirιsh?", ['karring', 'currying', 'curry']),
            ("Karring funksiyanı chaqiradımı?", ['yo\'q', 'chaqirmaydi', 'faqat o\'zgartiradi']),
            ("Argument qotirιb yasalgan funksiya nomı?", ['qisman', 'qisman funksiya', 'partial']),
            ("Ilg'or curry nechanchı argumentda chaqiradı?", ['func.length ga yetganda', 'yetarlı bo\'lganda', 'barchası kelganda']),
            ("Qoldıq parametrlı funksiyaning length'ı?", ['0', 'nol']),
        ],
        "quiz": [
            ("Karring nima qiladı?", ['Funksiyanı o\'zgartiradı (f(a)(b))', 'Chaqiradı', 'Tezlashtiradı', 'O\'chiradı'], "Chaqirmaydi."),
            ("`curriedSum(1)(2)` oddiy curry'da?", ['3', '1', 'Funksiya', 'Xato'], "Ikkı o'rovchı."),
            ("Ilg'or curry'da `curriedSum(1, 2)`?", ['3 (odatdagidek)', 'Funksiya', 'Xato', '1'], "Yetarlı argument."),
            ("Argument yetarlı bo'lmasa?", ['Qisman funksiya qaytaradı', 'Xato', 'undefined', '0'], "Keyin chaqiriladı."),
            ("`log = curry(log)` dan keyin `log(a,b,c)`?", ['Hamon ishlaydı', 'Xato', 'Qisman', 'undefined'], "Ikkı xil chaqiruv."),
            ("`func.length` nimani bildiradı?", ['E\'londagi argumentlar soni', 'Chaqiruvlar', 'Natija', 'Uzunlık'], "Qat'iy son."),
            ("Qoldıq parametrlı funksiya karring?", ['Mos emas (length=0)', 'Mos', 'Tezroq', 'Xato yo\'q'], "Darhol chaqiladi."),
            ("Qisman qo'llashning foydası?", ['Qulay yordamchı funksiyalar', 'Tezlik', 'Xotira', 'Xato kam'], "logNow kabı."),
        ],
    },
]

HOMEWORK = [
    "1) Ikkı argumentlı oddiy `curry(f)` yozıb, `curriedSum(1)(2)` nı sinang.",
    "2) Ilg'or `curry` bilan 3 argumentlı funksiyanı har xil guruhlab chaqiring.",
    "3) `log(time, level, message)` nı karring qilıb, `logNow` qisman funksiyasını yasang.",
]

EXTRA = [
    ("Oddiy curry nechta o'rovchı qaytaradı?", ['Argument soni qancha', 'Bitta', 'Hech', 'Ikkı doim'], "Har argument uchun."),
    ("Argumentlar qayerda eslanadı?", ['Leksik muhitda (closure)', 'Global', 'Massiv', 'Faylda'], "Closure."),
    ("`func.apply(this, args)` nega?", ['Barcha argument bilan chaqirιsh', 'Tezlik', 'Qisman', 'Xato'], "Yetganda."),
    ("`args.concat(args2)` nima qiladı?", ['Eski + yangı argument', 'O\'chiradı', 'Chaqiradı', 'Teskarı'], "Yig'adı."),
    ("Karring qaysı texnika?", ['Funksional dasturlash', 'OOP', 'Asinxron', 'DOM'], "Boshqa tillarda ham."),
]
