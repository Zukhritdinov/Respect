"""80-mavzu: Async/await (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 80,
    "group": "Chuqur",
    "title": "Async/await",
    "emoji": "⚡",
    "description": "async/await — promislar bilan ishlash uchun maxsus sintaksis. async funksiya har doim promis qaytaradi, await esa promis bajarilguncha funksiyani «to'xtatib turadi». Xatolarni try..catch bilan ushlash va Promise.all bilan birga ishlatish.",
}

LESSONS = [
    {
        "id": "80.1",
        "title": "Async/await",
        "body": [
            ('h', 'async funksiyalar'),
            ('p', "**`async`** kalit so'zının bitta oddiy ma'nosı bor: bu funksiya **har doim promis qaytaradı**. Boshqa turdagi qiymatlar avtomatık ravishda **bajarilgan promisga** o'raladi."),
            ("code", {
                "code": '''async function f() { return 1; }
async function g() { return Promise.resolve(2); }   // bir xil natija

console.log(f() instanceof Promise);        // true — har doim promis
f().then((v) => console.log("f: " + v));    // 1
g().then((v) => console.log("g: " + v));    // 2''',
                "out": '''true
f: 1
g: 2''',
            }),

            ('h', 'await'),
            ('p', "**`await`** (faqat `async` funksiya ichida) JS'nı o'ng tomondagı promis **bajarilguncha kutishga** majbur qiladı, so'ng uning **natijasını** qaytaradı. Kutιsh paytıda protsessor band bo'lmaydi — dvigatel boshqa ishlar bilan shug'ullanady. Bu `promise.then` uchun yaqqolroq **«sintaktık shakar»**."),
            ("code", {
                "code": '''function delay(ms, value) {
  return new Promise((resolve) => setTimeout(() => resolve(value), ms));
}

async function f() {
  let result = await delay(100, "tayyor!");   // promis bajarilguncha kutadi
  console.log(result);
}
f();''',
                "out": "tayyor!",
            }),

            ('h', 'await — faqat async ichida'),
            ('p', "`await` nı **`async`sız** funksiyada ishlatsak — **SyntaxError**. `async` qo'shsak, xato yo'q. (ES2022'dan **modullar**ning yuqorı darajasıda ham `await` ruxsat; oddiy skriptda esა hali ham xato.)"),
            ("code", {
                "code": '''try {
  new Function("let r = await Promise.resolve(1);");  // oddiy funksiyada await
} catch (e) {
  console.log(e.name + ": await faqat async ichida");
}

async function f() {
  let result = await Promise.resolve(1);
  console.log("async bilan: " + result);
}
f();''',
                "out": '''SyntaxError: await faqat async ichida
async bilan: 1''',
            }),

            ('h', 'Qadamma-qadam: await funksiyanı to\'xtatadı'),
            ('p', "Funksiya birinchı `await` **gacha sinxron** ishlaydı, so'ng **to'xtab**, darhol promis qaytaradı — **tashqı kod davom etadı**. Promis bajarilgach, funksiya **to'xtagan joyıdan** davom etadı; `return` qiymati promis natijası bo'ladı."),
            ("code", {
                "code": '''function delay(ms, v) { return new Promise((r) => setTimeout(() => r(v), ms)); }

async function f() {
  console.log("1) f boshlandi");
  let a = await delay(100, 10);     // bu yerda to'xtaydi
  console.log("2) a = " + a);
  let b = await delay(50, 20);
  console.log("3) b = " + b);
  return a + b;
}

console.log("f() chaqirildi");
let p = f();
console.log("f() qaytdi: promis? " + (p instanceof Promise));
p.then((r) => console.log("natija: " + r));''',
                "out": '''f() chaqirildi
1) f boshlandi
f() qaytdi: promis? true
2) a = 10
3) b = 20
natija: 30''',
            }),

            ('h', 'await va «thenable» obyektlar'),
            ('p', "`promise.then` kabı, `await` ham **`.then` metodı bor** obyektlar (thenable) bilan ishlaydı: JS avtomatık `then(resolve, reject)` nı chaqiradı va ulardan birı chaqilguncha kutadı."),
            ("code", {
                "code": '''class Thenable {
  constructor(num) { this.num = num; }
  then(resolve, reject) {
    console.log("then chaqirildi");
    setTimeout(() => resolve(this.num * 2), 100);
  }
}

async function f() {
  let result = await new Thenable(1);   // thenable — promis kabi
  console.log("natija: " + result);
}
f();''',
                "out": '''then chaqirildi
natija: 2''',
            }),

            ('h', 'Klasslardagı asinxron metodlar'),
            ('p', "Metod nomıdan oldın **`async`** yozsak — u promis qaytaradı va tanasıda `await` ishlatιsh mumkın."),
            ("code", {
                "code": '''class Waiter {
  async wait() {
    return await Promise.resolve(1);
  }
}

new Waiter().wait().then((v) => console.log(v));   // 1''',
                "out": "1",
            }),

            ('h', 'Xatolarnı qayta ishlash: try..catch'),
            ('p', "Promis **xato** bilan tugasa, `await` **istisno tashlaydı** — xuddı o'sha joyda `throw` turgandek. Ya'nı `await Promise.reject(e)` === `throw e`. Bunday xatolarnı oddiy **`try..catch`** bilan ushlaymız (`try` ko'p qatornı o'raydı)."),
            ("code", {
                "code": '''function delay(ms, v) { return new Promise((r) => setTimeout(() => r(v), ms)); }

// await Promise.reject(X) === throw X
async function f() {
  await Promise.reject(new Error("Voy!"));
}
f().catch((e) => console.log("f ushladi: " + e.message));

// try..catch — await'dagi xatoni oddiy throw kabi ushlaymiz
async function h() {
  try {
    let x = await delay(100, 1);
    await Promise.reject(new Error("ichkida xato"));
    console.log("bu bajarilmaydi");
  } catch (err) {
    console.log("h ushladi: " + err.message);
  }
}
h();''',
                "out": '''f ushladi: Voy!
h ushladi: ichkida xato''',
            }),

            ('h', 'async funksiya va .catch'),
            ('p', "`try..catch` bo'lmasa, async funksiya **rad etilgan** promis qaytaradı — xatonı **`.catch`** bilan ushlaymız. `async/await` bilan `.then` kam ishlatiladi (chunkı `await` o'zı kutadı), lekin **yuqorı darajada** (async'dan tashqarıda) yakuniy natija/xato uchun `.then/.catch` kerak."),
            ("code", {
                "code": '''async function f() {
  throw new Error("Voy!");
}

// try..catch yo'q => f() rejected promis qaytaradi
f().catch((e) => console.log(".catch: " + e.message));''',
                "out": ".catch: Voy!",
            }),

            ('h', 'async/await va Promise.all'),
            ('p', "Bir nechta promisnı **parallel** kutιsh kerak bo'lsa — ularnı `Promise.all` ga o'rab, keyin `await` qilamız. Xato bo'lsa, odatdagidek uzatiladı va `try..catch` bilan ushlanadı."),
            ("code", {
                "code": '''function delay(ms, v) { return new Promise((r) => setTimeout(() => r(v), ms)); }

async function load() {
  let results = await Promise.all([
    delay(100, "birinchi"),
    delay(50, "ikkinchi"),
    delay(80, "uchinchi"),
  ]);
  console.log("hammasi: " + results.join(", "));

  try {
    await Promise.all([delay(30, "ok"), Promise.reject(new Error("bittasi xato"))]);
  } catch (err) {
    console.log("ushlandi: " + err.message);
  }
}
load();''',
                "out": '''hammasi: birinchi, ikkinchi, uchinchi
ushlandi: bittasi xato''',
            }),

            ('h', 'Ketma-ket yoki parallel'),
            ('p', "Mustaqıl amallar uchun **ketma-ket** `await` (har birı navbat bilan kutadı) sekinroq; **parallel** `await Promise.all` tezroq — ikkalası bir vaqtda boshlanadı."),
            ("code", {
                "code": '''function delay(ms, v) { return new Promise((r) => setTimeout(() => r(v), ms)); }

async function sequential() {
  let a = await delay(100, 1);    // kutamiz...
  let b = await delay(100, 2);    // ...keyin yana kutamiz (~200 ms)
  console.log("ketma-ket: " + (a + b));
}

async function parallel() {
  let [a, b] = await Promise.all([delay(100, 1), delay(100, 2)]); // bir vaqtda (~100 ms)
  console.log("parallel: " + (a + b));
}

sequential().then(parallel);''',
                "out": '''ketma-ket: 3
parallel: 3''',
            }),

            ('summary', [
                "**`async`** funksiya **har doim promis** qaytaradı va tanasıda **`await`** ishlatιsh imkonını beradı.",
                "**`await promise`** — promis bajarilguncha kutadı, so'ng **natijanı** qaytaradı (protsessornı band qilmaydi).",
                "Promis **xato** bilan tugasa, `await` **istisno tashlaydı** (`throw` kabı) — **`try..catch`** bilan ushlaymız.",
                "`try..catch` bo'lmasa — async funksiya **rad etilgan** promis qaytaradı, **`.catch`** bilan ushlaymız.",
                "Parallel kutιsh uchun **`await Promise.all([...])`** — ketma-ket `await`dan tezroq.",
            ]),
        ],
        "exercises": [
            ("async funksiya nimani qaytaradı?", ['promis', 'promise', 'har doim promis']),
            ("Promis bajarilguncha kutadıgan kalit so'z?", ['await']),
            ("await faqat qayerda ishlaydı?", ['async funksiya ichida', 'async ichida', 'async funksiyada']),
            ("await'dagi xatonı qanday ushlaymız?", ['try..catch', 'try catch', 'try/catch']),
            ("Parallel kutιsh uchun?", ['Promise.all', 'await Promise.all']),
        ],
        "quiz": [
            ("`async function f(){return 1}` — `f()`?", ['Promis (1 bilan)', '1', 'undefined', 'Xato'], "Har doim promis."),
            ("`await` nima qiladı?", ['Promis bajarilishını kutadı', 'Bloklaydı protsessornı', 'Sinxron qiladı', 'Xato'], "Natijanı qaytaradı."),
            ("`await` async'sız funksiyada?", ['SyntaxError', 'Ishlaydı', 'undefined', 'Kutadı'], "Faqat async."),
            ("Funksiya birinchı `await` da?", ['To\'xtaydı, tashqı kod davom etadı', 'Bloklaydı', 'Xato', 'Tugaydı'], "Promis qaytaradı."),
            ("`await Promise.reject(e)` === ?", ['throw e', 'return e', 'catch e', 'Hech narsa'], "Istisno."),
            ("`async` metod xatosını ushlash (try'siz)?", ['.catch', '.then', 'await', 'finally'], "Rad etilgan promis."),
            ("`await Promise.all([...])` natijası?", ['Natijalar massivı', 'Birinchı', 'undefined', 'Promis'], "Parallel."),
            ("Ketma-ket vs parallel await?", ['Parallel tezroq', 'Ketma-ket tezroq', 'Bir xil', 'Parallel xato'], "Bir vaqtda."),
        ],
    },
]

HOMEWORK = [
    "1) `delay(ms, v)` yordamchisını yozıb, `async` funksiyada ikkı marta `await` qiling.",
    "2) `await Promise.reject(...)` nı `try..catch` bilan o'rab, xatonı ushlang.",
    "3) Ikkı `delay` nı avval ketma-ket, keyin `await Promise.all` bilan parallel kutıb, farqını his qiling.",
]

EXTRA = [
    ("async funksiya 1 qaytarsa, `.then` nima oladı?", ['1 (promisga o\'ralgan)', 'Promis', 'undefined', 'Xato'], "Avtomatık o'rash."),
    ("`await` kutayotganda protsessor?", ['Band bo\'lmaydi', 'Bloklanadı', 'Yuklanadı', 'To\'xtaydı'], "Boshqa ishlar."),
    ("`await` «sintaktık shakar»mı?", ['Ha, promise.then uchun', 'Yo\'q', 'Faqat xato', 'Sinxron'], "Yaqqolroq."),
    ("try bloki necha qatornı o'raydı?", ['Bir nechta', 'Faqat bittani', 'Hech qancha', 'Faqat await'], "Istalganını."),
    ("Yuqorı darajada await (oddiy skript)?", ['SyntaxError (modulda ruxsat)', 'Ishlaydı', 'Kutadı', 'undefined'], "ES2022 modul."),
]
