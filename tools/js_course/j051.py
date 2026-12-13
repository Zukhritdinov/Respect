"""51-mavzu: Global obyekt (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 51,
    "group": "Chuqur",
    "title": "Global obyekt",
    "emoji": "🌐",
    "description": "Dasturning istalgan joyida mavjud o'zgaruvchi va funksiyalarni saqlovchi global obyekt: brauzerda window, Node.js'da global, universal nomi — globalThis. Qaysi e'lonlar uning xususiyatiga aylanadi va polifillar uchun foydalanish.",
}

LESSONS = [
    {
        "id": "51.1",
        "title": "Global obyekt",
        "body": [
            ('h', 'Global obyekt nima?'),
            ('p', "**Global obyekt** dasturning istalgan joyida mavjud o'zgaruvchı va funksiyalarني (tilga yoki muhitga o'rnatilganlar) taqdim etadি. Brauzerda u **`window`**, Node.js'da — **`global`**. Yaqinda standartlashtirilgan universal nom — **`globalThis`** qo'shildi (istalgan muhitda ishlaydi). Uning xususiyatlariga to'g'ridan-to'g'rı murojaat qilish mumkin."),
            ("code", {
                "code": '''console.log(typeof globalThis.Array);   // function - o'rnatilgan obyekt
console.log(typeof globalThis.Math);    // object
console.log("Array" in globalThis);     // true''',
                "out": '''function
object
true''',
            }),
            ('idea', "Brauzerda `alert(\"Salom\")` aslida `window.alert(\"Salom\")` — `alert` global obyektning xususiyatı. Brauzerda `window === globalThis`, Node.js'da `global === globalThis`."),

            ('h', "var va Function Declaration → window (faqat brauzer)"),
            ('p', "**Brauzerda** (modul emas skriptda) `var` bilan va `Function Declaration` bilan e'lon qilingan **global** o'zgaruvchı/funksiyalar global obyekt (`window`) xususiyatiga aylanadি. `let`/`const` va `Function Expression` esa **aylanmaydი**. Bu faqat moslik uchun — **tayanmang**. Zamonaviy **modullarda** (`<script type=\"module\">`) `var` ham aylanmaydi."),
            ("code", {
                "run": False,
                "code": '''// Brauzerda, global skriptda:
var gVar = 5;
console.log(window.gVar);     // 5 - xususiyatga aylandi

function gFunc() {}
console.log(window.gFunc);    // ƒ gFunc

let gLet = 5;
console.log(window.gLet);     // undefined - let aylanmaydi''',
                "out": "// 5, ƒ gFunc, undefined (faqat brauzer global skriptida)",
            }),

            ('h', 'Global ma\'lumotni aniq saqlash'),
            ('p', "Agar biror qiymat **butun dastur** uchun kerak bo'lsa, uni global obyektga **to'g'ridan-to'g'rı** yozing: `window.currentUser = {...}` (Node'da `globalThis.x = ...`). Shu nomli lokal o'zgaruvchı bo'lsa, `window.currentUser` bilan **aniq** olish xavfsiz. Lekin global o'zgaruvchilarni **iloji boricha kam** ishlating — parametr olıb natija qaytaradigan funksiya **tozaroq va testlash uchun qulayroq**."),
            ("code", {
                "code": '''globalThis.currentUser = { name: "John" };
console.log(currentUser.name);          // John
console.log(globalThis.currentUser.name); // John - aniq (xavfsiz)''',
                "out": '''John
John''',
            }),

            ('h', 'Polifillar uchun foydalanish'),
            ('p', "Global obyekt yordamida zamonaviy imkoniyat **qo'llab-quvvatlanishini** tekshirib, yo'q bo'lsa **polifil** qo'shish mumkin: `if (!globalThis.Promise) { globalThis.Promise = ... }`. (Bu g'oya «Polifillar va transpilyatorlar» mavzusida batafsil.)"),
            ("code", {
                "code": '''if (!globalThis.Promise) {
  console.log("Brauzer juda eski!");
} else {
  console.log("Promise bor - zamonaviy");
}
// Polifil g'oyasi: yo'q bo'lsa qo'shamiz
if (!globalThis.sayHello) {
  globalThis.sayHello = (name) => "Salom, " + name;
}
console.log(sayHello("Ali"));''',
                "out": '''Promise bor - zamonaviy
Salom, Ali''',
            }),

            ('summary', [
                "**Global obyekt** — dasturning istalgan joyida mavjud o'zgaruvchı/funksiyalarni saqlaydi.",
                "Universal nom — **`globalThis`**; muhitga xos: `window` (brauzer), `global` (Node.js).",
                "Brauzerda `var`/`Function Declaration` global obyekt xususiyatiga aylanadι (modulda yo'q).",
                "Global ma'lumotni **aniq** (`window.x`) saqlang; global o'zgaruvchilarni **kam** ishlating.",
                "Polifil: `if (!globalThis.X) { globalThis.X = ... }`.",
            ]),
        ],
        "exercises": [
            ("Global obyektning universal nomı?", ['globalThis']),
            ("Brauzerda global obyekt nomı?", ['window']),
            ("Node.js'da global obyekt nomı?", ['global']),
            ("`let` global obyekt xususiyatiga aylanadımı? (ha/yo'q)", ["yo'q", 'yoq']),
            ("Brauzerda `alert(x)` aslida qaysı obyekt metodı?", ['window', 'window.alert']),
        ],
        "quiz": [
            ("Global obyektning universal nomı?", ['globalThis', 'window', 'global', 'self'], "Barcha muhitda."),
            ("Node.js'da global obyekt?", ['global', 'window', 'document', 'self'], "window yo'q."),
            ("Brauzerda `var gVar = 5` (global skript)?", ['window.gVar == 5', 'window.gVar undefined', 'Xato', 'null'], "Aylanadı."),
            ("Brauzerda `let gLet = 5`?", ['window.gLet undefined', 'window.gLet == 5', 'Xato', 'null'], "let aylanmaydi."),
            ("Modulda `var` global obyektga aylanadımı?", ["Yo'q", 'Ha', 'Faqat strictda', 'Doim'], "Modul sohası."),
            ("Global ma'lumotni qanday saqlash yaxshi?", ['Aniq: window.x = ...', 'Tasodifiy', 'let bilan', 'Hech qanday'], "To'g'ridan-to'g'rı."),
            ("Global o'zgaruvchilar haqida tavsiya?", ['Iloji boricha kam ishlating', 'Ko\'proq ishlating', 'Doim', 'Majburiy'], "Toza dizayn."),
            ("Polifil qanday qo'shiladi?", ['if (!globalThis.X) globalThis.X = ...', 'Doim qo\'shamiz', 'let X = ...', 'Hech qachon'], "Yo'q bo'lsa."),
        ],
    },
]

HOMEWORK = [
    "1) `globalThis` orqali `Array`, `Math`, `JSON` borligini tekshiring.",
    "2) `globalThis` ga bir xususiyat yozıb, uni boshqa joydan o'qing.",
    "3) `if (!globalThis.X)` shabloni bilan oddiy polifil yozing.",
]

EXTRA = [
    ("`window === globalThis` (brauzer)?", ['true', 'false', 'undefined', 'Xato'], "Bir xil."),
    ("`Function Declaration` brauzerda global skriptda?", ['window xususiyatiga aylanadı', 'Aylanmaydi', 'Xato', 'undefined'], "var kabı."),
    ("`globalThis.innerHeight` (brauzer)?", ['Oyna balandligı (number)', 'Xato', 'undefined doim', 'function'], "Muhitga xos."),
    ("Yaxshiroq dizayn:", ['Parametr olıb natija qaytarısh', 'Global o\'zgaruvchı', 'window.x', 'var'], "Toza."),
    ("Lokal o'zgaruvchı globalnı yopsa, globalnı qanday olamiz?", ['window.x (aniq)', 'x', 'let x', 'Imkonsiz'], "Aniq murojaat."),
]
