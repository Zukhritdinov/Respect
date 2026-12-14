"""83-mavzu: Modullar, kirish (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 83,
    "group": "Chuqur",
    "title": "Modullar, kirish",
    "emoji": "📦",
    "description": "Ilova o'sgani sari kodni ko'p fayllarga — modullarga bo'lamiz. export/import direktivalari, modullarning asosiy xususiyatlari (har doim strict, o'z ko'rinish sohasi, bir marta bajarilishi, import.meta, this) va brauzerdagi o'ziga xosliklar.",
}

LESSONS = [
    {
        "id": "83.1",
        "title": "Modullar, kirish",
        "body": [
            ('h', 'Modul nima?'),
            ('p', "Ilova o'sgani sarı kodnı ko'p **fayllarga — modullarga** ajratamız. **Modul — bu shunchaki fayl**; bitta skript — bitta modul. Modullar **`export`** (tashqarıga ochιladigan narsalar) va **`import`** (boshqa moduldan olιsh) orqalı funksionallık almashadı. Node'da modullar **`.mjs`** faylları (yoki `package.json`'da `type: module`), brauzerda **`<script type=\"module\">`** bilan ishlaydı."),
            ("code", {
                "files": {"say.mjs": '''export function sayHi(user) {
  return "Hello, " + user + "!";
}'''},
                "code": '''import { sayHi } from "./say.mjs";

console.log(typeof sayHi);     // function
console.log(sayHi("John"));    // Hello, John!''',
                "out": '''function
Hello, John!''',
            }),
            ('warn', "Brauzerda modullar **lokal** (`file://`) ishlamaydi — faqat **HTTP(s)** orqalı (CORS sabablı). Sinash uchun lokal server kerak."),

            ('h', 'Modullar har doim «use strict»'),
            ('p', "Modulda **har doim `use strict`** rejimı. Masalan, **e'lon qilinmagan** o'zgaruvchiga qiymat tayinlash — xato (ReferenceError)."),
            ("code", {
                "code": '''// modul (.mjs) har doim strict
try {
  undeclaredVar = 5;   // e'lon qilinmagan — strict rejimda xato
} catch (e) {
  console.log(e.name); // ReferenceError
}''',
                "out": "ReferenceError",
            }),

            ('h', 'Har bir modulning o\'z ko\'rinιsh sohası'),
            ('p', "Har bir modulning **o'z sohası** bor: unda e'lon qilingan o'zgaruvchı/funksiyalar boshqa modullarda **ko'rinmaydi**. Tashqarıga kerak narsanı **`export`** qilιsh, boshqa modulda esა **`import`** qilιsh kerak — global o'zgaruvchilarga tayanmasdan."),
            ("code", {
                "files": {"user.mjs": 'export let user = "John";   // eksport qilingani uchun ko\'rinadi'},
                "code": '''import { user } from "./user.mjs";

console.log(user);   // John
// eksport qilinmagan o'zgaruvchilar boshqa modulda ko'rinmasdi''',
                "out": "John",
            }),

            ('h', 'Modul kodı — faqat bir marta bajariladı'),
            ('p', "Agar bitta modul **bir nechta joyda** import qilinsa, uning kodı **faqat bir marta** bajariladı (birinchı importda), so'ng eksportlar **barcha import qiluvchilarga** uzatiladı. Quyida `admin.mjs` uch joyda import qilingan, lekin **bitta** `admin` obyektı — `a.mjs` dagi o'zgarιsh **hamma joyda** ko'rinadı. Bog'liqliklar **avval** bajariladı (admin → a → b → asosiy)."),
            ("code", {
                "files": {
                    "admin.mjs": '''export let admin = { name: "John" };
console.log("admin.mjs bajarildi");''',
                    "a.mjs": '''import { admin } from "./admin.mjs";
admin.name = "Pete";
console.log("a.mjs: nomni o'zgartirdim");''',
                    "b.mjs": '''import { admin } from "./admin.mjs";
console.log("b.mjs: " + admin.name);''',
                },
                "code": '''import { admin } from "./admin.mjs";
import "./a.mjs";
import "./b.mjs";

console.log("asosiy: admin.name = " + admin.name);''',
                "out": '''admin.mjs bajarildi
a.mjs: nomni o'zgartirdim
b.mjs: Pete
asosiy: admin.name = Pete''',
            }),
            ('idea', "Bu xususiyat modulnı **birinchı importda sozlash** imkonını beradı: hisob ma'lumotlarını (masalan `admin.name`) bir marta o'rnatsak, keyingı importlar uni **allaqachon sozlangan** holda oladı."),

            ('h', 'import.meta va this'),
            ('p', "**`import.meta`** joriy modul haqidagı ma'lumot (brauzerda skript manzilı, Node'da fayl URL'ı). Modulda **yuqorı darajada `this` — `undefined`** (modul bo'lmagan skriptda esா global obyekt)."),
            ("code", {
                "code": '''console.log(typeof this);            // undefined — modulda yuqori darajada
console.log(typeof import.meta.url); // string — joriy modul manzili''',
                "out": '''undefined
string''',
            }),

            ('h', 'Brauzerda: modullar kechiktirilgan (deferred)'),
            ('p', "Brauzerda `type=\"module\"` skriptlar **har doim `defer` kabı** ishlaydı: tashqı modulnı yuklash HTML'nı **bloklamaydi**, modul **butun hujjat yuklangach** bajariladı (shuning uchun pastdagi DOM elementlarını ko'ra oladı), skriptlar **tartibı** saqlanadı."),
            ('p', "Oddiy skript esা hujjatni kutmaydi — darhol ishlaydı va pastdagi elementlarnı hali ko'rmaydi. `async` atributı modul skriptlarıda ham ishlaydı: modul boshqa skript/hujjatnı kutmaydι, tayyor bo'lganda darhol ishlaydı (mustaqıl analitika va h.k. uchun)."),

            ('h', 'Boshqa brauzer xususiyatları'),
            ('list', [
                "**«Yalang' och» modullar** (`import x from 'sayHi'` — yo'lsız) brauzerda **ishlamaydi**: yo'l `./sayHi.js` yoki absolyut bo'lιshi kerak (Node/yig'uvchilar ruxsat beradı).",
                "**`nomodule`** atributı — eskı brauzerlar uchun zaxira: zamonaviy brauzér `type=module` nı ishlatadı, `nomodule` nı o'tkazιb yuboradı.",
                "**Yig'uvchilar** (Webpack, Rollup, Vite...) ko'p modulnı bitta faylga yig'adı, yo'llarnı hal qiladı, keraksız kodnı olıb tashlaydı (tree-shaking) va kichraytiradı (minify).",
            ]),

            ('summary', [
                "**Modul — bu fayl**; `export` tashqarıga ochadı, `import` boshqa moduldan oladı.",
                "Modullar **har doim strict**, har birining **o'z sohası** bor.",
                "Modul kodı **bir marta** bajariladı; eksportlar barcha import qiluvchilarga **ulashıb** beriladı (bitta umumiy obyekt).",
                "Modulda `this` — **`undefined`**; `import.meta` joriy modul haqidagı ma'lumotnı beradı.",
                "Brauzerda modullar **deferred** (hujjatni kutadı); «yalang'och» yo'llar ishlamaydi, yig'uvchilar yordamda.",
            ]),
        ],
        "exercises": [
            ("Tashqarıga ochadıgan direktiva?", ['export']),
            ("Boshqa moduldan oladıgan direktiva?", ['import']),
            ("Modullar qaysı rejimda?", ['strict', 'use strict']),
            ("Modul kodı necha marta bajariladı?", ['bir marta', 'bir', '1']),
            ("Modulda yuqorı darajada `this`?", ['undefined']),
        ],
        "quiz": [
            ("Modul nima?", ['Bitta fayl', 'Funksiya', 'Obyekt', 'Klass'], "Bir skript — bir modul."),
            ("`export` nima qiladı?", ['Tashqarıga ochadı', 'Import qiladı', 'Bajaradı', 'Yashiradı'], "Boshqalar import qiladı."),
            ("Modullar qaysı rejimda ishlaydı?", ['Har doim strict', 'Oddiy', 'Tanlanadı', 'Sloppy'], "Avtomatık."),
            ("Modul necha marta bajariladı?", ['Bir marta (keyin kesh)', 'Har importda', 'Hech qachon', 'Ikkı marta'], "Eksport ulashiladı."),
            ("Ikkı modul bitta obyektnı import qilsa?", ['Bir xil obyektnı oladı', 'Nusxa', 'Alohida', 'Xato'], "O'zgarιsh ko'rinadı."),
            ("Modulda `this`?", ['undefined', 'window', 'global', 'Modul obyektı'], "Oddiyda — global."),
            ("Brauzerda modullar qanday ishlaydı?", ['Deferred (hujjatni kutadı)', 'Darhol', 'Bloklab', 'Hech qachon'], "defer kabı."),
            ("«Yalang'och» `import x from 'lib'` brauzerda?", ['Ishlamaydi (yo\'l kerak)', 'Ishlaydı', 'Avtomatık', 'strict'], "Yig'uvchi kerak."),
        ],
    },
]

HOMEWORK = [
    "1) `say.mjs` da funksiya `export` qilıb, boshqa moduldan `import` qilıb chaqiring.",
    "2) Obyekt eksport qiladıgan modulnı ikkı joyda import qilıb, bitta joyda o'zgartiring — ikkinchisıda ko'rining.",
    "3) Modul yuqorı darajasıda `console.log(this)` chiqarıb, natijanı (`undefined`) tekshiring.",
]

EXTRA = [
    ("Modul fayllarıning Node kengaytması?", ['.mjs (yoki type:module)', '.js doim', '.txt', '.json'], "ESM."),
    ("Brauzerda modul tegı?", ['<script type=\"module\">', '<script>', '<module>', '<import>'], "Maxsus atribut."),
    ("Modullar lokal (file://) ishlaydımı?", ['Yo\'q, HTTP kerak', 'Ha', 'Faqat Node', 'Doim'], "CORS."),
    ("`import.meta` nima beradı?", ['Modul haqida ma\'lumot', 'Global obyekt', 'this', 'Eksportlar'], "URL va h.k."),
    ("Yig'uvchilar (Webpack/Vite) nima qiladı?", ['Modullarnı yig\'adı/optimallashtiradı', 'Faqat xato', 'Server', 'Hech narsa'], "Tree-shaking, minify."),
]
