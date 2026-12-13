"""54-mavzu: Rejalashtirish: setTimeout va setInterval (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 54,
    "group": "Chuqur",
    "title": "Rejalashtirish: setTimeout va setInterval",
    "emoji": "⏱️",
    "description": "Funksiyani hozir emas, keyinroq chaqirish — rejalashtirish: setTimeout / clearTimeout, setInterval / clearInterval, ichma-ich setTimeout va uning aniqligi, chiqindi yig'ish, nol kechikish hamda brauzerdagi minimal 4 ms cheklovi.",
}

LESSONS = [
    {
        "id": "54.1",
        "title": "Rejalashtirish: setTimeout va setInterval",
        "body": [
            ('h', 'setTimeout'),
            ('p', "Funksiyani **hozir emas, keyinroq** chaqirish — «rejalashtirish». **`setTimeout`** — belgilangan vaqtdan keyin **bir marta** chaqiradi. Sintaksis: `setTimeout(func, [delay], [arg1], [arg2], ...)` — `delay` millisekundda (standart 0). `setTimeout` **kutib turmaydi** — keyingı qator darhol bajariladi."),
            ("code", {
                "run": False,
                "code": '''function sayHi(phrase, who) {
  console.log(phrase + ", " + who);
}
setTimeout(sayHi, 1000, "Salom", "Jon");   // 1s dan keyin: Salom, Jon
console.log("kod kutmasdan davom etdi");''',
                "out": '''kod kutmasdan davom etdi
Salom, Jon''',
            }),
            ('warn', "**Funksiyani bering, ishga tushirmang!** `setTimeout(sayHi, 1000)` — to'g'rı (havola). `setTimeout(sayHi(), 1000)` — **xato**: `sayHi()` **darhol** bajarilib, natijası (`undefined`) uzatiladi — hech narsa rejalashtirilmaydi."),

            ('h', 'clearTimeout bilan bekor qilish'),
            ('p', "`setTimeout` **taymer identifikatorini** (`timerId`) qaytaradi — undan **`clearTimeout(timerId)`** bilan rejalashtirilgan chaqiruvni bekor qilish mumkin. Brauzerda `timerId` — son, Node.js'da — obyekt."),
            ("code", {
                "run": False,
                "code": '''let timerId = setTimeout(() => console.log("ishlamaydi"), 1000);
clearTimeout(timerId);   // bekor qilindi - hech narsa chiqmaydi''',
                "out": "// (hech narsa chiqmaydi)",
            }),

            ('h', 'setInterval'),
            ('p', "**`setInterval`** — `setTimeout` bilan bir xil sintaksis, lekin funksiyani **muntazam, davriy** chaqirادı. To'xtatish uchun **`clearInterval(timerId)`**."),
            ("code", {
                "run": False,
                "code": '''let timerId = setInterval(() => console.log("tick"), 2000);
// 5s dan keyin to'xtatish
setTimeout(() => { clearInterval(timerId); console.log("stop"); }, 5000);
// chiqadi: tick (2s), tick (4s), stop (5s)''',
                "out": '''tick
tick
stop''',
            }),

            ('h', 'Ichma-ich setTimeout va aniqlik'),
            ('p', "Muntazam chaqirishning ikki usulı: `setInterval` va **ichma-ich `setTimeout`** (keyingı chaqiruvni **joriysı tugagach** rejalashtirادı). Ichma-ich `setTimeout` **moslashuvchanroq** — keyingı kechikishni oldingı natijaga qarab o'zgartirish mumkin (masalan server band bo'lsa 5→10→20s). U, shuningdek, chaqiruvlar orasidagi **aniq kechikishni kafolatlaydı**, `setInterval` esa funksiya bajarilish vaqtını kechikish ichiga **qo'shadı**."),
            ("code", {
                "run": False,
                "code": '''// setInterval: func(i) har 100 ms (func vaqti kechikishni "yeydi")
setInterval(() => func(i), 100);

// ichma-ich setTimeout: aniq 100 ms tanaffus (joriysi tugagach)
setTimeout(function run() {
  func(i);
  setTimeout(run, 100);
}, 100);''',
                "out": "// setInterval - haqiqiy tanaffus < 100ms; setTimeout - aniq 100ms",
            }),

            ('h', 'Nol kechikishlı setTimeout'),
            ('p', "**`setTimeout(func, 0)`** (yoki `setTimeout(func)`) — funksiyani **joriy kod tugagach** iloji boricha tezroq chaqirادı. Shuning uchun quyida avval «Salom», keyin «Dunyo» chiqadı — garchı `setTimeout` birinchı yozilgan bo'lsa ham."),
            ("code", {
                "run": False,
                "code": '''setTimeout(() => console.log("Dunyo"));   // 0 ms
console.log("Salom");
// Avval joriy kod (Salom), keyin rejalashtirilgan (Dunyo)''',
                "out": '''Salom
Dunyo''',
            }),
            ('idea', "Brauzerda **beshta va undan ko'p ichma-ich** `setTimeout` (yoki `setInterval` 5-chaqiruvdan) orasidagi kechikish kamida **4 ms** bilan cheklanadi (tarixiy sabab). Node.js'da bu cheklov yo'q (`setImmediate` ham bor)."),

            ('h', 'Chiqindı yig\'ish va callback'),
            ('p', "Funksiya `setInterval`/`setTimeout` ga berilganda, rejalashtiruvchı unga **ichki havola** saqlaydı — shuning uchun funksiya (va u havola qilgan tashqı o'zgaruvchilar) **xotirada qoladi** (`setInterval` uchun `clearInterval` gacha). Muntazam chaqiruv kerak bo'lmasa, uni **bekor qiling** — aks holda katta ma'lumotlar xotirada qoladı."),

            ('summary', [
                "`setTimeout(func, delay, ...args)` — **bir marta**; `setInterval(...)` — **muntazam**.",
                "Funksiyani **bering** (`sayHi`), chaqirmang (`sayHi()`).",
                "Bekor qilish: `clearTimeout` / `clearInterval` + qaytarilgan `timerId`.",
                "**Ichma-ich `setTimeout`** — `setInterval` dan moslashuvchanroq, aniq kechikish beradı.",
                "`setTimeout(func, 0)` — joriy kod tugagach; brauzerda ichma-ich taymer min **4 ms**.",
            ]),
        ],
        "exercises": [
            ("Funksiyani bir marta keyinroq chaqiruvchı metod?", ['setTimeout']),
            ("Funksiyani muntazam chaqiruvchı metod?", ['setInterval']),
            ("`setTimeout` ni bekor qiluvchı metod?", ['clearTimeout']),
            ("`setInterval` ni bekor qiluvchı metod?", ['clearInterval']),
            ("`setTimeout(func, 0)` qachon bajariladi?", ['joriy kod tugagach', 'kod tugagach', 'darhol kod tugagach']),
        ],
        "quiz": [
            ("`setTimeout(sayHi(), 1000)` nega xato?", ['sayHi() darhol bajariladi, natija uzatiladi', 'Sintaksis xato', 'delay katta', 'Xato emas'], "Havola kerak."),
            ("`setTimeout` keyingı qatornı kutadımı?", ["Yo'q - darhol davom etadı", 'Ha', 'Ba\'zan', 'Faqat 0 da'], "Asinxron."),
            ("`setInterval` nima qiladı?", ['Muntazam davriy chaqiradı', 'Bir marta', 'Hech qachon', 'Darhol'], "Takroriy."),
            ("Rejalashtirishni qanday bekor qilamiz?", ['clearTimeout/clearInterval + timerId', 'return', 'break', 'Imkonsiz'], "timerId bilan."),
            ("Ichma-ich `setTimeout` `setInterval` dan?", ['Moslashuvchanroq, aniq kechikish', 'Sekinroq', 'Bir xil', 'Eski'], "Joriysı tugagach."),
            ("`setTimeout(() => ..., 0)` va `console.log` tartibı?", ['Avval sync kod, keyin timeout', 'Avval timeout', 'Bir vaqtda', 'Tasodifiy'], "Kod tugagach."),
            ("Brauzerda ichma-ich taymer min kechikishı?", ['4 ms', '0 ms', '100 ms', '1000 ms'], "5-chaqiruvdan."),
            ("Rejalashtirilgan funksiya xotirada qoladımı?", ['Ha - bekor qilinmaguncha', "Yo'q", 'Ba\'zan', 'Hech qachon'], "Ichki havola."),
        ],
    },
]

HOMEWORK = [
    "1) `setTimeout` bilan 2 soniyadan keyin xabar chiqaring.",
    "2) `setInterval` bilan har soniyada sanab, 5 da `clearInterval` bilan to'xtating.",
    "3) `setTimeout(func, 0)` va oddiy `console.log` tartibını tushuntiring.",
]

EXTRA = [
    ("`setTimeout` delay standart qiymatı?", ['0', '100', '1000', '4'], "Ms."),
    ("Node.js'da `timerId` nima?", ['Obyekt', 'Son', 'String', 'null'], "Brauzerda son."),
    ("Server band bo'lsa kechikishni oshirish — qaysı usul?", ['Ichma-ich setTimeout', 'setInterval', 'clearTimeout', 'Hech qaysı'], "Moslashuvchan."),
    ("`setInterval` da funksiya vaqtı kechikishga?", ['Qo\'shiladi (tanaffus kichrayادı)', 'Ta\'sir qilmaydi', 'Ayriladi', 'Nol'], "Interval ichida."),
    ("Rejalashtirilgan funksiyani bekor qilmasak?", ['Xotirada qoladı', 'O\'chadı', 'Tezlashadı', 'Xato'], "GC tushmaydi."),
]
