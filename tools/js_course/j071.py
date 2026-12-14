"""71-mavzu: Xatolarni qayta ishlash, «try..catch» (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 71,
    "group": "Chuqur",
    "title": "Xatolarni qayta ishlash, «try..catch»",
    "emoji": "🛤️",
    "description": "try..catch xatolarni «ushlash» va skript yiqilishi o'rniga mazmunli ish qilish imkonini beradi. Xato obyekti (name, message, stack), throw, xatoni qayta tashlash, finally va global ushlagich window.onerror.",
}

LESSONS = [
    {
        "id": "71.1",
        "title": "Xatolarni qayta ishlash, «try..catch»",
        "body": [
            ('h', '«try…catch» sintaksisı'),
            ('p', "**`try { ... } catch (err) { ... }`**: avval `try` bajariladi; xato bo'lmasa `catch` **o'tkaziladi**; xato bo'lsa `try` to'xtaydi va boshqaruv **`catch`** ga o'tadı (`err` — xato obyektı). Skript **yiqilmaydi**. (ES2019 dan: `err` kerak bo'lmasa — faqat `catch { ... }`.)"),
            ("code", {
                "code": '''let log = [];
try {
  log.push("try boshlandi");
  lalala;                      // xato - aniqlanmagan o'zgaruvchi
  log.push("bu bajarilmaydi");
} catch (err) {
  log.push("catch: " + err.name);
}
console.log(log.join(" | "));''',
                "out": "try boshlandi | catch: ReferenceError",
            }),
            ('warn', "`try..catch` faqat **bajarilgan** (to'g'rı) koddagi **runtime** xatolarnı ushlaydı — **sintaksis (parse)** xatosı (`{{{`) nı emas. Shuningdek u **sinxron** ishlaydı: `setTimeout` ichidagi xatoni ushlamaydi (try..catch o'sha funksiyaning **ichida** bo'lishi kerak)."),

            ('h', 'Xato obyektı: name, message, stack'),
            ('p', "O'rnatilgan xatoda: **`name`** (masalan `\"ReferenceError\"`), **`message`** (matn), **`stack`** (chaqiruvlar steki, debug uchun). `String(err)` → `\"name: message\"`."),
            ("code", {
                "code": '''try { lalala; }
catch (err) {
  console.log(err.name);        // ReferenceError
  console.log(err.message);     // lalala is not defined
  console.log(String(err));     // ReferenceError: lalala is not defined
  console.log(typeof err.stack);// string
}''',
                "out": '''ReferenceError
lalala is not defined
ReferenceError: lalala is not defined
string''',
            }),

            ('h', 'throw — o\'z xatonı hosil qilιsh'),
            ('p', "**`throw <obyekt>`** xato hosil qiladı. O'rnatilgan konstruktorlar: **`Error`**, `SyntaxError`, `TypeError`... (`name` — konstruktor nomı, `message` — argument). Masalan JSON to'g'rı, lekin **kerakli maydon yo'q** bo'lsa, o'zimiz `throw new SyntaxError(...)` qilamız — xatolarnı **bir joyda** (`catch`) qayta ishlash uchun."),
            ("code", {
                "code": '''function readUser(json) {
  let user = JSON.parse(json);
  if (!user.name) throw new SyntaxError("Ism yo'q");
  return user.name;
}
try { console.log(readUser('{ "age": 30 }')); }
catch (e) { console.log(e.name + ": " + e.message); }''',
                "out": "SyntaxError: Ism yo'q",
            }),

            ('h', 'Qayta tashlash va tashqı catch'),
            ('p', "`catch` faqat **o'zi biladıgan** xatonı qayta ishlashı, boshqasını **qayta tashlashı** (`throw err`) kerak — shunda uni **tashqı** `try..catch` yoki global ushlagıch ko'radı. Turni **`err.name`** yoki **`err instanceof Class`** bilan ajratamız."),
            ("code", {
                "code": '''function readData(json) {
  let user = JSON.parse(json);
  blabla();   // kutilmagan xato (ReferenceError)
}
try {
  try { readData('{ "name": "Ali" }'); }
  catch (e) {
    if (e instanceof SyntaxError) console.log("JSON xato");
    else throw e;   // qayta tashlash
  }
} catch (e) {
  console.log("tashqi catch: " + e.name);   // ReferenceError
}''',
                "out": "tashqi catch: ReferenceError",
            }),

            ('h', 'finally'),
            ('p', "**`finally`** bloki xato bo'lsin-bo'lmasin **doim** bajariladi (hatto `try` da `return` bo'lsa ham, `return` dan oldın) — resurslarni yopιsh, o'lchovlarnı yakunlash uchun."),
            ("code", {
                "code": '''let log = [];
function parseAge(str) {
  let n = Number(str);
  if (!Number.isInteger(n) || n < 0) throw new RangeError("yomon yosh: " + str);
  return n;
}
for (let x of ["25", "abc"]) {
  try { log.push("Yosh: " + parseAge(x)); }
  catch (e) { if (e instanceof RangeError) log.push(e.name); else throw e; }
  finally { log.push(`[${x}] tekshirildi`); }
}
console.log(log.join("\\n"));''',
                "out": '''Yosh: 25
[25] tekshirildi
RangeError
[abc] tekshirildi''',
            }),

            ('summary', [
                "**`try..catch`** runtime xatonı ushlaydı — skript yiqilmaydi; `catch (err)` xato obyektını oladı.",
                "Faqat **bajarilgan** kod va **sinxron** xatolar uchun (parse xato va `setTimeout` ichını emas).",
                "Xato obyektıda **`name`**, **`message`**, **`stack`**; `String(err)` → `\"name: message\"`.",
                "**`throw new Error(msg)`** o'z xatonı hosil qiladı; turnı `err.name`/`instanceof` bilan ajratamız.",
                "Noma'lum xatonı **qayta tashlang** (`throw err`); **`finally`** doim bajariladi.",
            ]),
        ],
        "exercises": [
            ("Xatoni ushlaydıgan konstruksiya?", ['try..catch', 'try catch', 'trycatch']),
            ("Xato nomı qaysı xususiyatda?", ['name', 'err.name']),
            ("Xatoni hosil qiladıgan operator?", ['throw']),
            ("Doim bajariladıgan blok?", ['finally']),
            ("Noma'lum xatonı nima qilamız?", ['qayta tashlash', 'throw err', 'throw']),
        ],
        "quiz": [
            ("`try` da xato bo'lsa?", ['catch ga o\'tadı', 'Skript yiqiladı', 'finally o\'tkaziladi', 'Xato'], "Ushlanadı."),
            ("`try..catch` parse (sintaksis) xatonı?", ['Ushlamaydi', 'Ushlaydı', 'Ba\'zan', 'Doim'], "Bajarilgan kod."),
            ("`setTimeout` ichidagi xato?", ['Tashqı try..catch ushlamaydi', 'Ushlaydı', 'Xato', 'finally'], "Sinxron."),
            ("`err.name` (lalala)?", ['ReferenceError', 'SyntaxError', 'TypeError', 'Error'], "Aniqlanmagan."),
            ("`throw` nimani uzatadı?", ['Xato obyektını (yaxshisi)', 'Faqat satr', 'Faqat son', 'Hech narsa'], "Error."),
            ("Noma'lum xato catch da?", ['throw err (qayta tashlash)', 'E\'tiborsız', 'alert', 'return'], "Tashqiga."),
            ("`finally` qachon?", ['Doim (return dan oldın)', 'Faqat xatoda', 'Faqat xatosız', 'Hech qachon'], "Har doim."),
            ("`String(err)`?", ['name: message', 'Faqat name', 'stack', 'Xato'], "toString."),
        ],
    },
]

HOMEWORK = [
    "1) `JSON.parse` ni `try..catch` ga o'rab, noto'g'rı JSON nı qayta ishlang.",
    "2) Kerakli maydon yo'q bo'lsa `throw new SyntaxError(...)` qiling.",
    "3) `finally` bilan har bir urinιsh yakunini jurnalga yozing.",
]

EXTRA = [
    ("`catch (err)` siz sintaksis qachon?", ['Tafsilot kerak bo\'lmasa', 'Doim', 'Hech qachon', 'Xato'], "ES2019."),
    ("`err.stack` nima uchun?", ['Debug (chaqiruvlar steki)', 'Nom', 'Xabar', 'Tur'], "Nostandart."),
    ("`new TypeError(msg).name`?", ['TypeError', 'Error', 'msg', 'undefined'], "Konstruktor nomı."),
    ("Turni qanday ajratιsh kelajak uchun yaxshi?", ['instanceof', 'err.name', 'typeof', 'String'], "Meros."),
    ("`window.onerror`?", ['Global ushlagıch', 'try..catch', 'finally', 'throw'], "Oxirgı chora."),
]
