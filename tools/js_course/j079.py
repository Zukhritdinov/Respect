"""79-mavzu: Mikrovazifalar (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 79,
    "group": "Chuqur",
    "title": "Mikrovazifalar",
    "emoji": "⏳",
    "description": "Promis ishlovchilari .then/.catch/.finally har doim asinxron: promis allaqachon bajarilgan bo'lsa ham, ular joriy kod tugagandan keyin ishlaydi. Sababi — mikrovazifalar navbati (microtask queue). Ushlanmagan xato aynan qachon aniqlanadi.",
}

LESSONS = [
    {
        "id": "79.1",
        "title": "Mikrovazifalar",
        "body": [
            ('h', 'Ishlovchilar har doim asinxron'),
            ('p', "Promis ishlovchiları **`.then/.catch/.finally`** **har doim asinxron**. Promis **allaqachon bajarilgan** bo'lsa ham, ishlovchidan **pastdagı** kod undan **oldin** ishlaydı. Shuning uchun quyida avval «kod bajarildi», keyin «promis bajarildi» chiqadı."),
            ("code", {
                "code": '''let promise = Promise.resolve();

promise.then(() => console.log("promis bajarildi"));

console.log("kod bajarildi");   // bu birinchi chiqadi''',
                "out": '''kod bajarildi
promis bajarildi''',
            }),

            ('h', 'Mikrovazifalar navbatı (microtask queue)'),
            ('p', "Sababı — ichkı **mikrovazifalar navbatı** (spetsifikatsiyada **PromiseJobs**, V8'da microtask queue). Qoida: **FIFO** (birinchı kelgan — birinchı ketadı), va vazifa faqat **boshqa hech narsa bajarilmayotganda** ishlaydı. Promis bajarilganda ishlovchiları navbatga **tushadı**, hali ishlamaydi; dvigatel **joriy kod tugaganda** navbatdan olıb bajaradı."),
            ('p', "Tartib muhim bo'lsa, kodnı `.then` **zanjirıga** qo'shamız — endı «promis» birinchı, «kod» keyin:"),
            ("code", {
                "code": '''Promise.resolve()
  .then(() => console.log("promis bajarildi!"))
  .then(() => console.log("kod bajarildi"));''',
                "out": '''promis bajarildi!
kod bajarildi''',
            }),

            ('h', 'Ushlanmagan xato — qachon aniqlanadı'),
            ('p', "**«Ushlanmagan xato»** — promis xatosı **mikrovazifalar navbatı oxirıda** qayta ishlanmagan bo'lsa yuz beradı. Agar zanjirga **`.catch`** qo'shsak (xato o'sha tikda ushlanadı), hodisa **ishlamaydi**. (Node'da ushlanmagan rad etishnı `process.on(\"unhandledRejection\")` ushlaydı.)"),
            ("code", {
                "code": '''process.on("unhandledRejection", (reason) =>
  console.log("Ushlanmagan: " + reason.message)
);

let promise = Promise.reject(new Error("Promisda xato!"));
promise.catch((err) => console.log("ushlandi!"));  // o'sha tikda ushlandi

// => unhandledRejection ishlamaydi''',
                "out": "ushlandi!",
            }),

            ('h', '.catch nı unutsak'),
            ('p', "**`.catch` qo'shishnı unutsak**, mikrovazifalar navbatı bo'shaganda dvigatel hodisa hosil qiladı — xato «ushlanmagan» deb e'lon qilinadı."),
            ("code", {
                "code": '''process.on("unhandledRejection", (reason) =>
  console.log("Ushlanmagan: " + reason.message)
);

Promise.reject(new Error("Promisda xato!"));   // .catch yo'q!''',
                "out": "Ushlanmagan: Promisda xato!",
            }),

            ('h', 'Xatonı kechikıb ushlasak'),
            ('p', "Xatonı **keyinroq** (masalan `setTimeout` ichida) ushlasak — kech bo'ladı. `unhandledRejection` **mikrovazifalar navbatı tugaganda** yuz beradı; `setTimeout` dagi `.catch` esა **undan keyin** ishlaydı va hech narsanı o'zgartirmaydi. Shuning uchun avval «Ushlanmagan», keyin «ushlandi»."),
            ("code", {
                "code": '''process.on("unhandledRejection", (reason) =>
  console.log("Ushlanmagan: " + reason.message)
);

let promise = Promise.reject(new Error("Promisda xato!"));

// .catch kech — navbat tugagandan keyin
setTimeout(() => promise.catch((err) => console.log("ushlandi")), 100);''',
                "out": '''Ushlanmagan: Promisda xato!
ushlandi''',
            }),

            ('h', 'Uchala navbat bir joyda'),
            ('p', "Oldindan qisqa ko'rinιsh: **sinxron kod** → **mikrovazifalar** (`.then`, `queueMicrotask`) → **makrovazifa** (`setTimeout`). Sinxron kod birinchı; keyin barcha mikrovazifalar navbat bo'yicha; makrovazifa esა **eng oxirda** (navbatga kech qo'yilsa ham)."),
            ("code", {
                "code": '''setTimeout(() => console.log("3) setTimeout — makrovazifa"), 0);

Promise.resolve()
  .then(() => console.log("2a) then — mikrovazifa"))
  .then(() => console.log("2b) keyingi then — yana mikrovazifa"));

queueMicrotask(() => console.log("2c) queueMicrotask — mikrovazifa"));

console.log("1) sinxron kod");''',
                "out": '''1) sinxron kod
2a) then — mikrovazifa
2c) queueMicrotask — mikrovazifa
2b) keyingi then — yana mikrovazifa
3) setTimeout — makrovazifa''',
            }),

            ('summary', [
                "`.then/.catch/.finally` **har doim asinxron** — promis tayyor bo'lsa ham, joriy kod tugaganda ishlaydı.",
                "Sababı — **mikrovazifalar navbatı** (PromiseJobs / microtask queue): **FIFO**, boshqa kod bo'shaganda ishlaydı.",
                "Tartibnı kafolatlash uchun kodnı **`.then` zanjirıga** qo'shamız.",
                "**«Ushlanmagan xato»** — navbat oxirıda hali `.catch` bo'lmasa yuz beradı (Node'da `unhandledRejection`).",
                "Tartib: **sinxron** → **mikrovazifalar** → **makrovazifa** (`setTimeout`); makrovazifa har doim keyin.",
            ]),
        ],
        "exercises": [
            (".then/.catch/.finally sinxronmı yoki asinxron?", ['asinxron']),
            ("Promis ishlovchiları o'tadıgan navbat nomı?", ['mikrovazifalar navbati', 'microtask queue', 'PromiseJobs', 'mikrovazifalar']),
            ("Navbat qanday tamoyιl bilan ishlaydı?", ['FIFO', 'birinchi kelgan birinchi ketadi']),
            ("Tartibnı kafolatlash uchun kodnı qayerga qo'yamız?", ['.then zanjiriga', 'then zanjiriga', '.then']),
            ("setTimeout — qanday vazifa?", ['makrovazifa', 'makrovazifa (setTimeout)']),
        ],
        "quiz": [
            ("`Promise.resolve().then(f); log(x)` — qaysı birinchı?", ['log(x) — sinxron kod', 'f', 'Bir vaqtda', 'Tasodifiy'], "Ishlovchı asinxron."),
            ("Nega `.then` keyin ishlaydı?", ['Mikrovazifalar navbatıga tushadı', 'Sekin', 'Xato', 'setTimeout kabı'], "Joriy kod tugaganda."),
            ("Navbat tartibı?", ['FIFO', 'LIFO', 'Tasodifiy', 'Teskarı'], "Birinchı kelgan."),
            ("«Ushlanmagan xato» qachon?", ['Navbat oxirıda .catch bo\'lmasa', 'Darhol', 'Hech qachon', 'Har doim'], "Mikrovazifalar tugaganda."),
            (".catch o'sha tikda ulansa?", ['unhandledRejection ishlamaydı', 'Baribir ishlaydı', 'Xato', 'Sekin'], "Xato ushlandı."),
            ("`setTimeout` dagi kech `.catch`?", ['Keyin ishlaydı, kech bo\'ladı', 'Oldin', 'unhandledRejection\'nı to\'xtatadı', 'Xato'], "Navbat allaqachon tugagan."),
            ("Sinxron / mikro / makro tartibı?", ['Sinxron → mikro → makro', 'Makro → mikro → sinxron', 'Tasodifiy', 'Bir vaqtda'], "setTimeout oxirda."),
            ("`queueMicrotask` qaysı navbatga?", ['Mikrovazifalar', 'Makrovazifalar', 'Sinxron', 'Hech qaysı'], "then kabı."),
        ],
    },
]

HOMEWORK = [
    "1) `Promise.resolve().then(...)` dan keyin oddiy `console.log` yozıb, tartibnı ko'ring.",
    "2) Ikkı `.then` zanjirı va bitta `setTimeout(…, 0)` qo'yıb, chiqış tartibını bashorat qiling, so'ng tekshiring.",
    "3) `.catch`sız `Promise.reject` ga `process.on(\"unhandledRejection\")` qo'shιb, hodisanı kuzating.",
]

EXTRA = [
    ("Promis ishlovchisı qachon navbatga tushadı?", ['Promis bajarilganda', 'Darhol ishlaydı', 'Hech qachon', 'setTimeout bilan'], "Hali ishlamaydi."),
    ("Vazifa qachon navbatdan olinadı?", ['Joriy kod bo\'shaganda', 'Darhol', 'Tasodifiy', 'Hech qachon'], "Boshqa hech narsa yo'q."),
    ("`.then().then()` — har bir bosqich?", ['Alohida mikrovazifa', 'Sinxron', 'Bir vaqtda', 'Makrovazifa'], "Navbat orqalı."),
    ("`unhandledRejection` qayerda tekshiriladı?", ['Navbat oxirıda', 'Darhol', 'setTimeout\'da', 'Hech qayerda'], "Barcha promislar."),
    ("Mikro va makro navbat — qaysı avval?", ['Mikro (barchası), keyin makro', 'Makro avval', 'Bir vaqtda', 'Teskarı'], "Event loop."),
]
