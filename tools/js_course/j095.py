"""95-mavzu: Brauzer muhiti, spetsifikatsiyalar (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 95,
    "group": "Brauzer",
    "title": "Brauzer muhiti, spetsifikatsiyalar",
    "emoji": "🌳",
    "description": "JavaScript qayerda ishlaydi va brauzer unga nima beradi: window ning ikki roli, DOM (hujjat), BOM (brauzer obyektlari), CSSOM va ularni tasvirlovchi spetsifikatsiyalar.",
}

LESSONS = [
    {
        "id": "95.1",
        "title": "Brauzer muhiti, spetsifikatsiyalar",
        "body": [
            ('h', 'Muhit va window obyektı'),
            ('p', "JavaScript turlı **muhitlarda** ishlaydı: brauzer, Node.js, va h.k. Har muhit o'z obyekt va funksiyalarını beradı (**host environment**). Brauzerda ildiz — **`window`**, u **ikkı rolda**: (1) JavaScript uchun **global obyekt**, (2) **brauzer oynası** (uni boshqarιsh metodları bilan)."),
            ('tip', "`var` bilan e'lon qilingan global o'zgaruvchı va funksiya **`window`** xossasıga tushadı; **`let`/`const`** esa tushmaydi."),
            ("code", {
                "code": '''var city = "Toshkent";
function sayHi() { return "Salom"; }
let country = "Ozbekiston";

console.log(window.sayHi());   // Salom — global funksiya window metodi
console.log(window.city);      // Toshkent — var window xossasi
console.log(window.country);   // undefined — let window ga tushmaydi
console.log(typeof window);    // object''',
                "out": '''Salom
Toshkent
undefined
object''',
                "files": {"index.html": "<p>Sahifa matni</p>"},
            }),

            ('h', 'window — brauzer oynası'),
            ('p', "`window` oynanı boshqarιsh xossalarını ham beradı: **`window.innerWidth`**, **`window.innerHeight`** — oynanıng ichkı o'lchamları va h.k."),
            ("code", {
                "code": '''console.log(typeof window.innerWidth);    // number
console.log(typeof window.innerHeight);   // number
console.log(window.innerWidth > 0);       // true''',
                "out": '''number
number
true''',
                "files": {"index.html": "<p>demo</p>"},
            }),

            ('h', 'DOM (Document Object Model)'),
            ('p', "**DOM** — hujjatnı **obyektlar** ko'rinishida ifodalaydı; kirish nuqtası — **`document`**. U orqalı sahifanı yaratιsh/o'zgartirιsh mumkın. DOM standartı: **dom.spec.whatwg.org**. DOM faqat brauzer uchun emas (server skriptları ham ishlatadı)."),
            ("code", {
                "code": '''document.title = "Sahifa";
document.body.style.background = "red";
console.log(document.body.style.background);   // red

let p = document.createElement("p");
p.textContent = "Salom DOM";
document.body.append(p);

console.log(document.querySelectorAll("p").length);    // 1
console.log(document.querySelector("p").textContent);  // Salom DOM
console.log(document.title);                           // Sahifa''',
                "out": '''red
1
Salom DOM
Sahifa''',
                "files": {"index.html": ""},
            }),
            ('tip', "**CSSOM** — stillarnı obyekt sifatıda ifodalaydı (DOM bilan birga). Amalda kam kerak — odatda CSS statik."),

            ('h', 'BOM (Browser Object Model)'),
            ('p', "**BOM** — hujjatdan tashqarı hamma narsa: **`navigator`** (brauzer/OT haqida — `userAgent`, `platform`), **`location`** (joriy URL, yo'naltirιsh), hamda **`alert`/`confirm`/`prompt`**. BOM — umumiy **HTML spetsifikatsiyası**ning qismı (html.spec.whatwg.org)."),
            ("code", {
                "code": '''console.log(typeof navigator.userAgent);   // string — brauzer haqida
console.log(typeof navigator.platform);    // string — platforma
console.log(typeof location.href);         // string — joriy URL
console.log(typeof alert);                 // function — BOM metodi''',
                "out": '''string
string
string
function''',
                "files": {"index.html": "<p>BOM</p>"},
            }),

            ('h', 'Qaysı spetsifikatsiya?'),
            ('p', "Har bir API o'z standartıda: **ECMAScript** (til — `Array`, `Object`), **DOM** (`document.*`), **HTML/BOM** (`setTimeout`, `location`, `alert`), **CSSOM** (`styleSheets`), alohida spetsifikatsiyalar (**Fetch** — `fetch`)."),
            ("code", {
                "code": '''let apis = {
  "Array.prototype.map": typeof Array.prototype.map,        // ECMAScript (til)
  "document.querySelector": typeof document.querySelector,  // DOM
  "setTimeout": typeof setTimeout,                          // HTML (BOM)
  "location": typeof location,                              // HTML (BOM)
  "document.styleSheets": typeof document.styleSheets,      // CSSOM
  "fetch": typeof fetch,                                    // Fetch
};

for (let [name, type] of Object.entries(apis)) {
  console.log(name + " -> " + type);
}''',
                "out": '''Array.prototype.map -> function
document.querySelector -> function
setTimeout -> function
location -> object
document.styleSheets -> object
fetch -> function''',
                "files": {"index.html": ""},
            }),

            ('summary', [
                "Har muhit (brauzer, Node) o'z obyektlarını beradı; brauzerda ildiz — **`window`**.",
                "**`window`** ikkı rolda: **global obyekt** + **brauzer oynası** (`innerWidth`...).",
                "**DOM** (`document`) — hujjat tuzilması; kirish nuqtası `document`.",
                "**BOM** — `navigator`, `location`, `alert/confirm/prompt` (HTML spetsifikatsiyası).",
                "Standartlar: **ECMAScript** (til), **DOM**, **HTML** (BOM), **CSSOM**, alohida (Fetch...).",
            ]),
        ],
        "exercises": [
            ("Brauzer muhitıning ildiz obyektı?", ['window']),
            ("Hujjatga kirish nuqtası?", ['document']),
            ("Hujjat obyekt modelı qisqartması?", ['DOM']),
            ("Brauzer obyekt modelı qisqartması?", ['BOM']),
            ("Brauzer/OT haqida ma'lumot beruvchı obyekt?", ['navigator']),
        ],
        "quiz": [
            ("`window` nechta rolda?", ['Ikkı (global + oyna)', 'Bitta', 'Uchta', 'Yo\'q'], "Global obyekt + brauzer oynası."),
            ("`var x` global darajada `window`ga?", ['Tushadı', 'Tushmaydi', 'Xato', 'Ba\'zan'], "let/const tushmaydi."),
            ("`document` qaysı modelga tegishlı?", ['DOM', 'BOM', 'CSSOM', 'ECMAScript'], "Hujjat."),
            ("`navigator`, `location` qaysı model?", ['BOM', 'DOM', 'CSSOM', 'Til'], "Hujjatdan tashqarı."),
            ("`alert` qayerga tegishlı?", ['BOM', 'DOM', 'CSSOM', 'ECMAScript'], "Brauzer oynası metodı."),
            ("`Array`, `Object` qaysı standart?", ['ECMAScript', 'DOM', 'HTML', 'CSSOM'], "Til yadrosı."),
            ("Stillar uchun model?", ['CSSOM', 'DOM', 'BOM', 'HTML'], "Obyekt sifatıda CSS."),
            ("DOM faqat brauzer uchunmı?", ['Yo\'q (serverda ham)', 'Ha', 'Faqat Chrome', 'Faqat Node'], "Hujjat tuzilması."),
        ],
    },
]

HOMEWORK = [
    "1) `var` va `let` bilan global o'zgaruvchı e'lon qilıb, qaysı birı `window` xossası bo'lishını tekshiring.",
    "2) `document.createElement` bilan element yasab, `document.body`ga qo'shing.",
    "3) `navigator` va `location` ning turlı xossalarını `typeof` bilan ko'ring.",
]

EXTRA = [
    ("Muhit (host environment) nima?", ['Til beradıgan qo\'shimcha obyektlar', 'Faqat til', 'Brauzer', 'OT'], "window, document..."),
    ("`window.innerHeight` nima?", ['Oynaning ichkı balandligı', 'Kengligı', 'URL', 'Til'], "Brauzer oynası."),
    ("DOM standartı qayerda?", ['dom.spec.whatwg.org', 'MDN', 'w3.org', 'ECMA'], "Living Standard."),
    ("`fetch` qaysı spetsifikatsiya?", ['Fetch (alohida)', 'DOM', 'BOM', 'ECMAScript'], "Alohida standart."),
    ("Qidiruvda qanday yozιsh qulay?", ['WHATWG/MDN [atama]', 'Faqat nom', 'Google', 'Spec'], "Hujjatlar."),
]
