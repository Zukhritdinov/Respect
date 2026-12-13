"""49-mavzu: O'zgaruvchilar ko'rinish sohasi, yopilish (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 49,
    "group": "Chuqur",
    "title": "O'zgaruvchilar ko'rinish sohasi, yopilish",
    "emoji": "🔒",
    "description": "Bloklar va ichma-ich funksiyalar, lug'aviy muhit (LexicalEnvironment): Environment Record va outer havola, o'zgaruvchini qidirish zanjiri, yashirin [[Environment]] xususiyati, yopilish (closure) — JavaScript'da barcha funksiyalar yopilish ekanligi.",
}

LESSONS = [
    {
        "id": "49.1",
        "title": "O'zgaruvchilar ko'rinish sohasi, yopilish",
        "body": [
            ('h', 'Kod bloklari va ichma-ich funksiyalar'),
            ('p', "`{...}` blok ichida `let`/`const` bilan e'lon qilingan o'zgaruvchi faqat **shu blok ichida** ko'rinadi — `if`, `for`, `while` bloklari uchun ham. Bu kodni izolyatsiya qilishga yordam beradি. Funksiya boshqa funksiya ichida yaratilsa — **ichma-ich funksiya**; u tashqı o'zgaruvchilarga kira oladি."),
            ("code", {
                "code": '''{
  let message = "Salom";
  console.log(message);   // Salom
}
try { console.log(message); }
catch (e) { console.log(e.name); }   // ReferenceError - blokdan tashqarida yo'q

function sayHiBye(first, last) {
  function getFullName() { return first + " " + last; }  // ichma-ich
  console.log("Salom, " + getFullName());
}
sayHiBye("Ali", "Valiyev");''',
                "out": '''Salom
ReferenceError
Salom, Ali Valiyev''',
            }),

            ('h', 'Ichma-ich funksiyani qaytarish: makeCounter'),
            ('p', "Ichma-ich funksiya **qaytarilishi** mumkin va istalgan joyda ishlatiladi — u baribir **o'zi yaratilgan** tashqı o'zgaruvchilarni «ko'radි». `makeCounter` har chaqirilganda mustaqil «hisoblagich» yaratadি:"),
            ("code", {
                "code": '''function makeCounter() {
  let count = 0;
  return function() { return count++; };
}
let counter = makeCounter();
let counter2 = makeCounter();
console.log(counter(), counter(), counter());   // 0 1 2
console.log(counter2());                         // 0 - mustaqil''',
                "out": '''0 1 2
0''',
            }),

            ('h', 'Lug\'aviy muhit (LexicalEnvironment)'),
            ('p', "Har bir funksiya, `{...}` blok va skript bilan yashirin **lug'aviy muhit** obyektı bog'langan. U ikki qismdan iborat: **Environment Record** (lokal o'zgaruvchilar xususiyat sifatida) va **`outer`** — tashqı muhitga havola. Kod o'zgaruvchiga murojaat qilsa, avval **ichki** muhitda, keyin `outer` bo'ylab tashqiga, globalgacha **qidiradি**."),
            ('idea', "**Hoisting farqi**: `Function Declaration` lug'aviy muhit yaratilishi bilan **darhol to'liq tayyor** — e'londan oldın chaqirish mumkin. `let` esa e'longacha **«initsializatsiya qilinmagan»** holatda — undan oldın murojaat → xato."),
            ("code", {
                "code": '''say("Ali");   // e'londan oldin ishlaydi (Function Declaration)
function say(name) { console.log("Salom, " + name); }''',
                "out": "Salom, Ali",
            }),
            ("code", {
                "run": False,
                "code": '''console.log(phrase);   // let e'longacha
let phrase = "Hello";''',
                "out": "❌ ReferenceError: Cannot access 'phrase' before initialization",
            }),

            ('h', 'Yopilish (closure)'),
            ('p', "**Yopilish (closure)** — o'zining **tashqı o'zgaruvchilarini eslab qoladigan** va ularga murojaat qila oladigan funksiya. Texnik jihatdan har funksiyada yashirin **`[[Environment]]`** xususiyati bor — u funksiya **yaratilgan** muhitga havola saqlaydী (bir marta, abadiy). **JavaScript'da barcha funksiyalar — yopilishlar** (bitta istisno — `new Function`)."),
            ("code", {
                "code": '''function makeGreeter(greeting) {
  return function(name) { return greeting + ", " + name + "!"; };
}
let hello = makeGreeter("Salom");
let hi = makeGreeter("Assalomu alaykum");
console.log(hello("Ali"));   // greeting yaratilgan joydan eslab qolindi
console.log(hi("Vali"));''',
                "out": '''Salom, Ali!
Assalomu alaykum, Vali!''',
            }),

            ('h', 'Chiqindi yig\'ish (garbage collection)'),
            ('p', "Funksiya o'z muhitiga havola saqlaganda, o'sha muhit o'zgaruvchilari **xotirada** qoladি. Havola yo'qolsa (`g = null`) — muhit xotiradan **tozalanادি**. V8 kabi dvigatellar **ishlatilmaydigan** o'zgaruvchilarni optimallashtirib olib tashlaydi."),
            ("code", {
                "code": '''function f() {
  let value = 123;
  return function() { return value; };
}
let g = f();
console.log(g());   // 123 - value hamon xotirada
g = null;           // endi muhitga havola yo'q - tozalanadi
console.log("tozalandi");''',
                "out": '''123
tozalandi''',
            }),

            ('summary', [
                "`let`/`const` — **blokli** ko'rinish: faqat `{...}` ichida.",
                "Ichma-ich funksiya tashqı o'zgaruvchilarni ko'radि va **qaytarilishi** mumkin.",
                "**Lug'aviy muhit** = Environment Record + `outer`; qidiruv ichkidan tashqiga.",
                "**`Function Declaration`** darhol tayyor; **`let`** e'longacha ishlatib bo'lmaydi.",
                "**Yopilish** — tashqı o'zgaruvchilarni eslab qoladıgan funksiya; JS'da hammasi yopilish.",
            ]),
        ],
        "exercises": [
            ("`let`/`const` qaysı doirada ko'rinadi?", ['blokda', 'blok ichida', 'faqat blokda']),
            ("Boshqa funksiya ichida yaratilgan funksiya — ... ?", ["ichma-ich funksiya", 'ichki funksiya']),
            ("Tashqı o'zgaruvchilarni eslab qoladıgan funksiya — ... ?", ['yopilish', 'closure']),
            ("Funksiya yaratilgan muhitga havola saqlovchı yashirin xususiyat?", ['[[Environment]]', 'Environment']),
            ("Lug'aviy muhitda tashqiga havola nomı?", ['outer']),
        ],
        "quiz": [
            ("`{ let x = 1; }` dan tashqarida `x`?", ['ReferenceError - ko\'rinmaydı', '1', 'undefined', 'null'], "Blokli."),
            ("Ikki `makeCounter()` hisoblagichı?", ['Mustaqıl - har biri o\'z count i', 'Umumiy count', 'Xato', 'Bir xil son'], "Alohida muhit."),
            ("Lug'aviy muhit nimadan iborat?", ['Environment Record + outer', 'Faqat o\'zgaruvchilar', 'Stek', 'Massiv'], "Ikki qism."),
            ("`Function Declaration` ni e'londan oldın chaqırısh?", ['Ishlaydı (darhol tayyor)', 'ReferenceError', 'undefined', 'SyntaxError'], "Hoisting."),
            ("`let` ni e'longacha ishlatısh?", ['ReferenceError', 'undefined', 'Ishlaydı', 'null'], "Initsializatsiya yo'q."),
            ("Yopilish nima eslab qoladı?", ['Tashqı o\'zgaruvchilarını', 'Faqat o\'zını', 'Hech narsa', 'Global'], "Muhitını."),
            ("JS'da qancha funksiya yopilish?", ['Barchası (new Function dan tashqarı)', 'Hech qaysı', 'Faqat ichma-ich', 'Faqat strelkalı'], "Hammasi."),
            ("`g = null` qilinsa (yagona havola)?", ['Muhit xotiradan tozalanادı', 'Xato', 'Qoladı', 'Ikkilanادı'], "GC."),
        ],
    },
]

HOMEWORK = [
    "1) `makeMultiplier(k)` yozing — `k` ga ko'paytiruvchi funksiya qaytarsın (yopilish).",
    "2) `makeCounter` dan ikki hisoblagich yaratıb, mustaqılligını tekshiring.",
    "3) Blok ichida `let` e'lon qilıb, uning tashqarida ko'rinmasligını ko'rsating.",
]

EXTRA = [
    ("Ichma-ich funksiya tashqı o'zgaruvchiga kira oladımı?", ['Ha', "Yo'q", 'Faqat global', 'Faqat strictda'], "Yopilish."),
    ("`[[Environment]]` havolası qachon o'rnatiladi?", ['Funksiya yaratilganda (bir marta)', 'Har chaqiruvda', 'Hech qachon', 'Global'], "Abadiy."),
    ("O'zgaruvchı qidiruvı qayerdan boshlanadi?", ['Ichki muhitdan', 'Globaldan', 'outer dan', 'Tasodifiy'], "Ichkidan tashqiga."),
    ("`new Function` yopilishmi?", ["Yo'q (istisno)", 'Ha', 'Faqat strictda', 'Doim'], "Alohida."),
    ("V8 ishlatilmaydigan o'zgaruvchini?", ['Optimallashtirib olib tashlaydi', 'Saqlaydı', 'Xato beradı', 'Ikkilaydı'], "GC."),
]
