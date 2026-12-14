"""85-mavzu: Dinamik importlar (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 85,
    "group": "Chuqur",
    "title": "Dinamik importlar",
    "emoji": "⚡",
    "description": "Statik import/export qat'iy: yo'l — oddiy satr, shart yoki blok ichida ishlatib bo'lmaydi. Modulni talab bo'yicha yuklash uchun import(module) ifodasi bor — u modul obyekti bilan bajariladigan promis qaytaradi.",
}

_SAY = '''export function hi() { return "Salom!"; }
export function bye() { return "Xayr!"; }
export default function () { return "Modul yuklandi (default eksport)!"; }'''

LESSONS = [
    {
        "id": "85.1",
        "title": "Dinamik importlar",
        "body": [
            ('h', 'Statik importlarning cheklovları'),
            ('p', "Oldingı `import/export` — **«statik»**: sintaksisı qat'iy. Yo'l **oddiy satr** bo'lιshi kerak (`getPath()` ishlamaydi), va **shart yoki blok** ichiga qo'yιb bo'lmaydi (`if (...) { import ... }` — xato). Bu qat'iylik yig'uvchilarga kod tuzilmasını tahlıl qilιsh va keraksız eksportnı o'chirιsh imkonını beradı."),
            ('p', "Modulnı **talab bo'yicha** yuklash uchun — **`import(module)`** ifodası. U modulnı yuklaydı va **promis** qaytaradı; natija — barcha eksportlı **modul obyektı**. Uni kodning istalgan joyıda ishlatιsh mumkın."),
            ("code", {
                "files": {"say.mjs": _SAY},
                "code": '''let modulePath = "./say.mjs";   // yo'l dinamik hisoblanishi mumkin

let obj = await import(modulePath);
console.log("eksportlar: " + Object.keys(obj).sort().join(","));
console.log(obj.hi());

try {
  await import("./yoq-modul.mjs");
} catch (err) {
  console.log("mavjud emas: " + err.code);
}''',
                "out": '''eksportlar: bye,default,hi
Salom!
mavjud emas: ERR_MODULE_NOT_FOUND''',
            }),

            ('h', 'await import(...)'),
            ('p', "`import()` promis qaytargani uchun **`await`** bilan ishlatamız (modulda yoki `async` funksiya ichida). Eksportlarnı **destrukturizatsiya** bilan ham olιsh mumkın."),
            ("code", {
                "files": {"say.mjs": _SAY},
                "code": '''let { hi, bye } = await import("./say.mjs");

console.log(hi());   // Salom!
console.log(bye());  // Xayr!''',
                "out": '''Salom!
Xayr!''',
            }),

            ('h', 'Standart eksport — default xususiyatı'),
            ('p', "Modulda **standart eksport** bo'lsa, unga **`.default`** xususiyatı orqalı kiramız (yoki `let { default: say } = await import(...)`)."),
            ("code", {
                "files": {"say-default.mjs": 'export default function () { return "Modul yuklandi (default)!"; }'},
                "code": '''let obj = await import("./say-default.mjs");
let say = obj.default;
// yoki: let { default: say } = await import("./say-default.mjs");

console.log(say());''',
                "out": "Modul yuklandi (default)!",
            }),

            ('h', 'To\'liq misol: talab bo\'yicha yuklash'),
            ('p', "Modul faqat **kerak bo'lganda** (masalan, funksiya chaqilganda) yuklanadı — bu dastur boshlanιsh vaqtını tezlashtiradı («lazy loading»)."),
            ("code", {
                "files": {"say.mjs": _SAY},
                "code": '''async function load() {
  let say = await import("./say.mjs");   // faqat shu yerda yuklanadi
  console.log(say.hi());
  console.log(say.bye());
  console.log(say.default());
}

load();''',
                "out": '''Salom!
Xayr!
Modul yuklandi (default eksport)!''',
            }),

            ('h', 'import() — funksiya emas'),
            ('p', "Eslatmalar: dinamik import **oddiy skriptlarda** ham ishlaydı (`type=\"module\"` shart emas). Va `import()` funksiya chaqiruviga o'xshasa ham, aslıda **maxsus sintaksis** (`super()` kabı) — uni o'zgaruvchiga **nusxalab bo'lmaydi**, `.call/.apply` bilan chaqirιb bo'lmaydi."),
            ("code", {
                "code": '''// import — funksiya emas, o'zgaruvchiga nusxalab bo'lmaydi
try {
  new Function("let f = import;");
} catch (e) {
  console.log(e.name);   // SyntaxError
}''',
                "out": "SyntaxError",
            }),

            ('h', 'Modul bir marta yuklanadı'),
            ('p', "`import()` nı bir xil modul uchun **bir necha marta** chaqirsak, modul faqat **birinchı marta** yuklanadı va bajariladı; keyingı chaqiruvlar **o'sha** modul obyektını darhol beradı — statık importdagı kabı."),
            ("code", {
                "files": {"heavy.mjs": '''await new Promise((r) => setTimeout(r, 200));   // "og'ir" yuklanish (ES2022 top-level await)
console.log("heavy.mjs bajarildi");
export let data = [1, 2, 3];'''},
                "code": '''let m1 = await import("./heavy.mjs");   // birinchi: yuklanadi va bajariladi
let m2 = await import("./heavy.mjs");   // ikkinchi: tayyor modul, qayta bajarilmaydi

console.log(m1 === m2);            // true — bitta modul obyekti
console.log(m1.data.join(","));   // 1,2,3''',
                "out": '''heavy.mjs bajarildi
true
1,2,3''',
            }),

            ('summary', [
                "Statık `import/export` **qat'iy**: yo'l — satr, shart/blok ichida **ishlamaydi**.",
                "**`import(module)`** — dinamık, talab bo'yicha; **promis** qaytaradı (modul obyektı bilan).",
                "`await import(...)` modulda yoki `async` funksiya ichida ishlaydı; destrukturizatsiya mumkın.",
                "Standart eksportga **`.default`** orqalı kiramız; `import()` oddiy skriptda ham ishlaydı.",
                "`import()` — **maxsus sintaksis** (funksiya emas); modul **bir marta** yuklanadı, keyin keshdan.",
            ]),
        ],
        "exercises": [
            ("Dinamık yuklash ifodasi?", ['import()', 'import']),
            ("`import()` nima qaytaradı?", ['promis', 'promise', 'modul obyekti bilan promis']),
            ("Standart eksportga kirιsh xususiyatı?", ['default', '.default']),
            ("`await import` qayerda ishlaydı?", ['async funksiya yoki modulda', 'async ichida', 'modulda']),
            ("Modul necha marta yuklanadı?", ['bir marta', 'bir', '1']),
        ],
        "quiz": [
            ("Statık `import` yo'lı?", ['Oddiy satr bo\'lιshi kerak', 'Funksiya chaqiruvı', 'Dinamık', 'O\'zgaruvchı'], "Qat'iy."),
            ("`if (...) { import ... }`?", ['Xato (statık blokda bo\'lmaydi)', 'Ishlaydı', 'Dinamık', 'undefined'], "import() kerak."),
            ("`import(path)` nima qaytaradı?", ['Promis (modul obyektı)', 'Modul', 'undefined', 'Funksiya'], "await bilan."),
            ("Standart eksportnı olιsh?", ['obj.default', 'obj.hi', 'obj', 'default()'], ".default xususiyatı."),
            ("Dinamık import oddiy skriptda?", ['Ishlaydı', 'Faqat modulda', 'Xato', 'type=module kerak'], "Cheklov yo'q."),
            ("`import()` — funksiyami?", ['Yo\'q, maxsus sintaksis', 'Ha', 'Metod', 'Obyekt'], "super() kabı."),
            ("Bir modulnı 2 marta `import()`?", ['Bir marta yuklanadı, keyin kesh', 'Ikkı marta', 'Xato', 'Yangı obyekt'], "m1===m2."),
            ("Dinamık importnıng foydası?", ['Talab bo\'yicha (lazy) yuklash', 'Tezroq yoziladi', 'Strict', 'Xato kam'], "Boshlanιsh tezroq."),
        ],
    },
]

HOMEWORK = [
    "1) Modulnı `await import(...)` bilan yuklab, eksportlarını destrukturizatsiya qilıb chaqiring.",
    "2) `export default` li modulnı dinamık import qilıb, `.default` orqalı ishlating.",
    "3) Bir modulnı ikkı marta `import()` qilıb, `m1 === m2` ekanını tekshiring.",
]

EXTRA = [
    ("`import ... from getPath()`?", ['Xato — yo\'l satr bo\'lιshi kerak', 'Ishlaydı', 'Dinamık', 'Promis'], "Statık qat'iy."),
    ("`import()` natijası nimadan iborat?", ['Barcha eksportlı modul obyektı', 'Faqat default', 'Satr', 'Funksiya'], "Namespace."),
    ("`let f = import` mumkınmı?", ['Yo\'q (SyntaxError)', 'Ha', 'Faqat async\'da', 'undefined'], "Funksiya emas."),
    ("Dinamık import nega qat'iy emas?", ['Talab bo\'yicha yuklash uchun', 'Tezlik uchun', 'Majburiy', 'Strict'], "Istalgan joyda."),
    ("«Lazy loading» nima?", ['Modulnı kerak bo\'lganda yuklash', 'Sekin kod', 'Xato', 'Statık'], "Boshlanιsh tezroq."),
]
