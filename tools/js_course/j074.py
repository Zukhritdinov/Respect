"""74-mavzu: Promis (Promise) (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 74,
    "group": "Chuqur",
    "title": "Promis (Promise)",
    "emoji": "🎤",
    "description": "Promis — «yaratuvchi» kod (uzoq ish) va «iste'molchi» kodni (natijani kutayotgan funksiyalarni) bog'laydigan obyekt. Ijrochi (executor), resolve/reject, state/result holati va iste'molchilar .then, .catch, .finally.",
}

LESSONS = [
    {
        "id": "74.1",
        "title": "Promis (Promise)",
        "body": [
            ('h', 'Ijrochi (executor), resolve / reject'),
            ('p', "**`new Promise(executor)`** — argumentı **ijrochi** funksiya, u promis yaratilgan zahotı **avtomatik** ishga tushadı. Ijrochı uzoq ishnı bajaradı va yakunda **`resolve(value)`** (muvaffaqiyat) yoki **`reject(error)`** (xato) nı chaqiradı. `resolve`/`reject` — JS o'zı beradıgan kolbeklar."),
            ("code", {
                "code": '''let promise = new Promise(function (resolve, reject) {
  console.log("ijrochi darhol ishga tushdi");
  // uzoq ish taqlidi: 100ms keyin muvaffaqiyat
  setTimeout(() => resolve("done"), 100);
});

console.log("new Promise dan keyingi kod");

// natijaga obuna bo'lamiz (then haqida pastda)
promise.then((result) => console.log("natija: " + result));''',
                "out": '''ijrochi darhol ishga tushdi
new Promise dan keyingi kod
natija: done''',
            }),
            ('p', "Ichki holat: **`state`** — avval `\"pending\"`, keyin `\"fulfilled\"` (resolve) yoki `\"rejected\"` (reject); **`result`** — avval `undefined`, keyin `value` yoki `error`. Bu xususiyatlarga to'g'ridan-to'g'rı kirib bo'lmaydi — natijanı **`.then/.catch/.finally`** orqalı olamız."),

            ('h', 'Faqat bitta natija'),
            ('p', "Ijrochı **faqat bittanı** chaqiradı: `resolve` **yoki** `reject`. Promis holatı faqat **bir marta** o'zgaradı — keyingı barcha `resolve`/`reject` chaqiruvları **e'tiborsız** qoldiriladi. `reject` ni odatda **`Error`** obyektı bilan chaqiramız."),
            ("code", {
                "code": '''let promise = new Promise(function (resolve, reject) {
  resolve("done");
  reject(new Error("..."));     // e'tiborsiz qoldiriladi
  resolve("boshqa");            // bu ham e'tiborsiz
});

promise.then(
  (result) => console.log("natija: " + result),   // done
  (error) => console.log("xato: " + error)         // hech qachon
);''',
                "out": "natija: done",
            }),

            ('h', 'Iste\'molchilar: then va catch'),
            ('p', "**`.then(onOk, onErr)`**: 1-funksiya natijanı (fulfilled), 2-funksiya xatonı (rejected) oladı. Faqat xato kerak bo'lsa — **`.catch(onErr)`**, bu `.then(null, onErr)` ning qisqa shaklı."),
            ("code", {
                "code": '''let ok = new Promise((resolve) => setTimeout(() => resolve("tayyor"), 100));
ok.then(
  (result) => console.log("OK: " + result),
  (error) => console.log("Xato: " + error.message)
);

let bad = new Promise((resolve, reject) =>
  setTimeout(() => reject(new Error("Voy!")), 200)
);
bad.catch((error) => console.log("Xato: " + error.message));''',
                "out": '''OK: tayyor
Xato: Voy!''',
            }),

            ('h', 'Tozalash: finally'),
            ('p', "**`.finally(f)`** promis **qanday tugashidan qat'ı nazar** (muvaffaqiyat yoki xato) bajariladi — tozalash/yakunlash uchun (indikatornı o'chirιsh va h.k.). Farqı: `f` **argumentsız** chaqiladı va natija/xatonı **keyingı** ishlovchiga **o'tkazib** yuboradı."),
            ("code", {
                "code": '''new Promise((resolve) => setTimeout(() => resolve("value"), 100))
  .finally(() => console.log("tozalash (finally) — birinchi ishladi"))
  .then((result) => console.log("natija: " + result));   // value o'tib keldi

new Promise((resolve, reject) => {
  throw new Error("xato");       // ijrochidagi throw = reject
})
  .finally(() => console.log("finally baribir ishladi"))
  .catch((e) => console.log("catch: " + e.message));''',
                "out": '''finally baribir ishladi
catch: xato
tozalash (finally) — birinchi ishladi
natija: value''',
            }),
            ('warn', "Natija tartibıga e'tibor bering: **throw bo'lgan** promis darhol (0ms) tugab `finally`+`catch` ni ishga tushirdı, `resolve(\"value\")` esa 100ms keyin — shuning uchun «xato» juftlıgı **oldin** chiqdı. `finally` natijanı o'zgartirmaydi, faqat o'tkazadı."),

            ('h', 'Tugagan promisda ishlovchı darhol ishlaydı'),
            ('p', "Agar promis allaqachon **tugagan** bo'lsa, unga keyin qo'shilgan `.then` ham baribir **ishlaydı** — natija saqlanıb qoladı. Ya'nı obunaga kech qolιsh muammo emas."),
            ("code", {
                "code": '''let promise = new Promise((resolve) => resolve("tayyor!"));

promise.then((r) => console.log("1-obunachi: " + r));

// 100ms keyin — promis allaqachon tugagan, lekin baribir olamiz
setTimeout(() => {
  promise.then((r) => console.log("kech obunachi ham oldi: " + r));
}, 100);''',
                "out": '''1-obunachi: tayyor!
kech obunachi ham oldi: tayyor!''',
            }),

            ('h', 'Misol: promisli loadScript'),
            ('p', "Kolbeklı `loadScript` nı **promis** qaytaradıgan qilıb yozamız: muvaffaqiyatda `resolve`, xatoda `reject`. Endı iste'molchı `.then/.catch` bilan ishlaydı — kolbeklar piramidası o'rniga **zanjir** quramız."),
            ("code", {
                "code": '''function loadScript(src) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (src.includes("yoq")) reject(new Error(src + " yuklanmadi"));
      else resolve(src);
    }, 100);
  });
}

loadScript("1.js")
  .then((src) => console.log(src + " yuklandi"))
  .catch((err) => console.log("Xato: " + err.message));

loadScript("yoq.js")
  .then((src) => console.log(src + " yuklandi"))
  .catch((err) => console.log("Xato: " + err.message));''',
                "out": '''1.js yuklandi
Xato: yoq.js yuklanmadi''',
            }),

            ('summary', [
                "**`new Promise(executor)`** — ijrochı darhol ishga tushadı, yakunda **`resolve(value)`** yoki **`reject(error)`** nı chaqiradı.",
                "Holat: `state` (`pending`→`fulfilled`/`rejected`), `result`; faqat **bir marta** o'zgaradı, qolgan chaqiruvlar e'tiborsız.",
                "Natijanı **`.then(onOk, onErr)`** yoki xatonı **`.catch(onErr)`** bilan olamız (`.catch` = `.then(null, f)`).",
                "**`.finally(f)`** natijadan qat'ı nazar ishlaydı, argumentsız va natijanı **o'tkazadı** — tozalash uchun.",
                "Tugagan promisga kech obuna bo'lsa ham natija keladı; promisli funksiyalار **zanjir** qurishga imkon beradı.",
            ]),
        ],
        "exercises": [
            ("`new Promise` ga beriladıgan funksiya nomı?", ['ijrochi', 'executor']),
            ("Muvaffaqiyat kolbekı?", ['resolve']),
            ("Xato kolbekı?", ['reject']),
            ("Faqat xatonı qayta ishlaydıgan metod?", ['catch', '.catch']),
            ("Doim ishlaydıgan (tozalash) metod?", ['finally', '.finally']),
        ],
        "quiz": [
            ("Ijrochı qachon ishga tushadı?", ['new Promise zahotı', 'then da', 'Hech qachon', 'resolve da'], "Avtomatik."),
            ("Promis holatı necha marta o'zgaradı?", ['Bir marta', 'Cheksız', 'Ikkı', 'Nol'], "Keyingiları e'tiborsız."),
            ("`reject` nima bilan chaqiladı (tavsiya)?", ['Error obyektı', 'Satr', 'Son', 'null'], "Error afzal."),
            ("`.catch(f)` nimaga teng?", ['.then(null, f)', '.then(f)', '.finally(f)', '.then(f, f)'], "Qisqa shakl."),
            ("`.finally(f)` argument oladımı?", ['Yo\'q (argumentsız)', 'Natijanı', 'Xatonı', 'Ikkala'], "Umumiy tozalash."),
            ("`.finally` natijanı?", ['Keyingiga o\'tkazadı', 'Yutadı', 'O\'zgartiradı', 'Xato qiladı'], "O'tkazib yuboradı."),
            ("Tugagan promisga kech obuna?", ['Natijanı baribir oladı', 'Hech narsa', 'Xato', 'undefined'], "Saqlanadı."),
            ("Ijrochıdagi `throw` nima?", ['reject kabi', 'resolve kabi', 'E\'tiborsız', 'Xato'], "Rad etadı."),
        ],
    },
]

HOMEWORK = [
    "1) `setTimeout` bilan 100ms keyin `resolve(\"OK\")` qiladıgan promis yozıb, `.then` bilan chiqaring.",
    "2) `reject(new Error(...))` qiladıgan promis yozıb, `.catch` bilan ushlang.",
    "3) `.finally` qo'shιb, u natija/xatodan oldın ishlashını ko'ring.",
]

EXTRA = [
    ("`state` boshlang'ıch qiymatı?", ['pending', 'fulfilled', 'rejected', 'done'], "Kutilmoqda."),
    ("`resolve` dan keyin `reject`?", ['E\'tiborsız qoldiriladı', 'Holatnı o\'zgartiradı', 'Xato', 'Ikkala ishlaydı'], "Bir marta."),
    ("`result` ga to'g'rıdan kirsa bo'ladımı?", ['Yo\'q, .then orqalı', 'Ha', 'Faqat resolve da', 'Faqat reject da'], "Ichki xususiyat."),
    ("`.then` ga bitta funksiya?", ['Faqat muvaffaqiyatnı oladı', 'Faqat xatonı', 'Ikkalasını', 'Xato'], "onOk."),
    ("Promisli funksiya nimaga imkon beradı?", ['Zanjir (.then.then)', 'Faqat bitta amal', 'Kolbek piramidası', 'Sinxronlık'], "Chaining."),
]
