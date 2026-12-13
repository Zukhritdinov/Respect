"""48-mavzu: Qoldiq parametrlar va yoyish operatori (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 48,
    "group": "Chuqur",
    "title": "Qoldiq parametrlar va yoyish operatori",
    "emoji": "✨",
    "description": "Uch nuqta ... — ikki xil ma'no: qoldiq parametrlar funksiyaga berilgan ortiqcha argumentlarni massivga yig'adi, yoyish operatori esa massiv (yoki iteratsiyalanuvchi obyekt)ni argumentlar ro'yxatiga yoyadi. Shuningdek, eski arguments psevdomassivi.",
}

LESSONS = [
    {
        "id": "48.1",
        "title": "Qoldiq parametrlar va yoyish operatori",
        "body": [
            ('h', 'Ixtiyorıy sondagi argumentlar'),
            ('p', "Funksiyani **istalgan** sondagi argument bilan chaqırısh mumkın — ortiqchaları xato bermaydı, lekin e'lon qilingan parametrlargina hisobga olinadı. Ko'p o'rnatilgan funksiyalar (`Math.max`, `Object.assign`) ixtiyorıy argumentni qo'llaydı."),
            ("code", {
                "code": '''function sum(a, b) { return a + b; }
console.log(sum(1, 2, 3, 4, 5));   // 3 - faqat a, b hisoblanadi''',
                "out": "3",
            }),

            ('h', 'Qoldıq parametrlar (...)'),
            ('p', "**Qoldıq parametrlar** `...` bilan belgilanadı: «qolgan parametrlarni **yig'ıb, massivga joyla**». Birinchı bir nechta parametrni alohida olıb, qolganini massivga yig'ısh mumkın. **`...rest` doim oxirida** bo'lışı kerak — aks holda `SyntaxError`."),
            ("code", {
                "code": '''function sumAll(...args) {   // args - massiv
  let sum = 0;
  for (let arg of args) sum += arg;
  return sum;
}
console.log(sumAll(1), sumAll(1, 2), sumAll(1, 2, 3));

function showName(first, last, ...titles) {
  return first + " " + last + " (" + titles.join(", ") + ")";
}
console.log(showName("Yuliy", "Sezar", "Konsul", "Imperator"));''',
                "out": '''1 3 6
Yuliy Sezar (Konsul, Imperator)''',
            }),
            ("code", {
                "run": False,
                "code": '''function f(arg1, ...rest, arg2) {  // arg2 ...rest dan keyin?!
  // ...
}''',
                "out": "❌ SyntaxError: Rest parameter must be last formal parameter",
            }),

            ('h', "«arguments» psevdomassivı"),
            ('p', "Funksiyaning **barcha** argumentları eski `arguments` psevdomassivida ham bor. U massivga o'xshaydı (`length`, indekslar, `for..of`), lekin **massiv emas** — `map` kabı metodları yo'q, qismini olıb bo'lmaydı. Shuning uchun **qoldıq parametrlar afzal**. Strelkalı funksiyaning **o'z `arguments` i yo'q** — tashqı funksiyanikini oladı."),
            ("code", {
                "code": '''function f() {
  console.log(arguments.length, arguments[0]);
  console.log(Array.isArray(arguments));          // false - massiv emas
  console.log(Array.from(arguments).map(x => x * 2));  // massivga aylantirsa bo'ladi
}
f(1, 2, 3);''',
                "out": '''3 1
false
[ 2, 4, 6 ]''',
            }),

            ('h', 'Yoyısh operatorı (spread)'),
            ('p', "**Yoyısh operatorı** — teskarisı: `...arr` funksiya chaqiruvida iteratsiyalanuvchı obyektni **argumentlar ro'yxatiga yoyadı**. `Math.max(arr)` → `NaN` (massivni kutmaydı), lekin `Math.max(...arr)` → to'g'rı. Bir nechta massiv va oddiy qiymatlarni aralashtirıb, massivlarni **birlashtirısh** ham mumkın."),
            ("code", {
                "code": '''let arr = [3, 5, 1];
console.log(Math.max(arr));      // NaN
console.log(Math.max(...arr));   // 5

let a = [3, 5, 1], b = [8, 9, 15];
console.log([0, ...a, 2, ...b].join(","));  // birlashtirish
console.log(Math.max(1, ...a, 2, ...b));    // aralash''',
                "out": '''NaN
5
0,3,5,1,2,8,9,15
15''',
            }),

            ('h', "Iteratsiyalanuvchı obyekt va Array.from"),
            ('p', "Yoyısh operatorı **har qanday iteratsiyalanuvchı** obyekt bilan ishlaydı (xuddı `for..of` kabı) — masalan satrni belgilar massiviga aylantiradı: `[...str]`. **`Array.from`** ham shuni qiladı, lekin u **psevdomassivlar bilan ham** ishlaydı (yoyısh faqat iteratsiyalanuvchı bilan). Shuning uchun universalroq — `Array.from`."),
            ("code", {
                "code": '''console.log([..."Salom"]);          // ['S','a','l','o','m']

let arrayLike = { 0: "a", 1: "b", length: 2 };
console.log(Array.from(arrayLike)); // ['a','b'] - ishlaydi
try { console.log([...arrayLike]); }
catch (e) { console.log(e.name); }  // TypeError - iteratsiyalanmaydi''',
                "out": '''[ 'S', 'a', 'l', 'o', 'm' ]
[ 'a', 'b' ]
TypeError''',
            }),

            ('summary', [
                "`...` **parametrlar oxirida** → **qoldıq parametrlar**: ortiqcha argumentlarni **massivga yig'adı**.",
                "`...` **chaqiruv/literalda** → **yoyısh operatorı**: massivni elementlarga **yoyadı**.",
                "`...rest` doım **oxirgı** parametr bo'lışı kerak.",
                "Eski `arguments` — psevdomassiv (massiv emas); strelkalıda yo'q; qoldıq parametr afzal.",
                "`Array.from` psevdomassiv va iteratsiyalanuvchı bilan; yoyısh faqat iteratsiyalanuvchı bilan.",
            ]),
        ],
        "exercises": [
            ("Ortiqcha argumentlarni massivga yig'adıgan `...` — ... ?", ['qoldiq parametrlar', 'qoldiq parametr', 'rest']),
            ("Massivni argumentlarga yoyadıgan `...` — ... ?", ['yoyish operatori', 'spread', 'yoyish']),
            ("`...rest` qaysı o'rinda bo'lışı kerak?", ['oxirida', 'oxirgi', 'eng oxirida']),
            ("Eski barcha argumentlar qaysı psevdomassivda?", ['arguments']),
            ("Psevdomassivni ham massivga aylantiradıgan metod?", ['Array.from']),
        ],
        "quiz": [
            ("`...` parametrlar oxirida nima?", ['Qoldıq parametrlar (yig\'adı)', 'Yoyısh (yoyadı)', 'Xato', 'Izoh'], "Yig'adı."),
            ("`...` chaqiruvda nima?", ['Yoyısh operatorı (yoyadı)', 'Qoldıq parametr', 'Xato', 'Izoh'], "Yoyadı."),
            ("`Math.max(arr)` natijası (arr - massiv)?", ['NaN', '5', 'arr', 'Xato'], "Massiv kutmaydı."),
            ("`Math.max(...arr)` nima qiladı?", ['Massivni argumentlarga yoyadı', 'NaN qaytaradı', 'Massiv qaytaradı', 'Xato'], "Spread."),
            ("`arguments` massivmi?", ['Yo\'q - psevdomassiv', 'Ha', 'Faqat strictda', 'Faqat strelkalıda'], "map yo'q."),
            ("Strelkalı funksiyaning `arguments` i?", ['Yo\'q - tashqını oladı', 'O\'z arguments i bor', 'Bo\'sh', 'Xato'], "O'zı yo'q."),
            ("`...rest` dan keyin parametr bo'lsa?", ['SyntaxError', 'Ishlaydı', 'undefined', 'NaN'], "Oxirida bo'lsin."),
            ("`Array.from` yoyıshdan nimasi bilan farq qiladı?", ['Psevdomassiv bilan ham ishlaydı', 'Tezroq', 'Qisqaroq', 'Farq yo\'q'], "Universalroq."),
        ],
    },
]

HOMEWORK = [
    "1) `...args` bilan istalgan sondagi sonning o'rtacha qiymatini qaytaradıgan funksiya yozing.",
    "2) Ikki massivni yoyısh operatorı bilan bitta massivga birlashtiring.",
    "3) Satrni `[...str]` va `Array.from(str)` bilan massivga aylantırıb, natijani solishtiring.",
]

EXTRA = [
    ("`function f(...a)` da `a` nima?", ['Massiv', 'Son', 'Obyekt', 'String'], "Qoldıq → massiv."),
    ("`[...arr1, ...arr2]` nima qiladı?", ['Ikki massivni birlashtiradı', 'Xato', 'NaN', 'Obyekt'], "Spread."),
    ("`arguments.map(...)` ishlaydımı?", ["Yo'q - massiv emas", 'Ha', 'Faqat strictda', 'Faqat bitta'], "Metodlar yo'q."),
    ("`[...arrayLike]` (iteratsiyalanmaydıgan) natijası?", ['TypeError', 'Massiv', 'Psevdomassiv', 'undefined'], "Faqat iteratsiyalanuvchı."),
    ("Qoldıq parametr `arguments` dan nega afzal?", ['Haqiqiy massiv, qismini olısh mumkın', 'Tezroq', 'Eski', 'Qisqaroq nom'], "Massiv metodları."),
]
