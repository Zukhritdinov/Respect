"""76-mavzu: Promislar: xatolarni qayta ishlash (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 76,
    "group": "Chuqur",
    "title": "Promislar: xatolarni qayta ishlash",
    "emoji": "🧯",
    "description": "Promis rad etilsa, boshqaruv eng yaqin xato ishlovchisiga o'tadi. Promis atrofidagi «ko'rinmas try..catch», ishlovchilardagi xatolar, xatoni qayta tashlash (catch→catch) va ushlanmagan xatolar (unhandledRejection).",
}

LESSONS = [
    {
        "id": "76.1",
        "title": "Promislar: xatolarni qayta ishlash",
        "body": [
            ('h', 'Eng yaqın xato ishlovchisı'),
            ('p', "Promis **rad etilsa** (rejected), boshqaruv **eng yaqın xato ishlovchisıga** — zanjirdagi keyingı `.catch` ga o'tadı. `.catch` xatodan **darhol keyin** bo'lishi shart emas: orada bir yoki bir nechta `.then` bo'lsa ham, ular **chetlab o'tiladı**."),
            ("code", {
                "code": '''function fetchData() {               // soxta "fetch" — rad etiladi
  return new Promise((resolve, reject) =>
    setTimeout(() => reject(new Error("tarmoq xatosi")), 100)
  );
}

fetchData()
  .then((data) => data.value)        // chetlab o'tiladi
  .then((v) => console.log("qiymat: " + v))  // chetlab o'tiladi
  .catch((err) => console.log("Ushlandi: " + err.message));''',
                "out": "Ushlandi: tarmoq xatosi",
            }),
            ('p', "Shuning uchun barcha xatolarnı ushlashning eng oson yo'lı — zanjir **oxirıga bitta `.catch`** qo'yιsh. Hammasi joyida bo'lsa, u **umuman ishlamaydi**."),

            ('h', 'Yashirin try..catch (throw = reject)'),
            ('p', "Ijrochı va ishlovchilar atrofıda **«ko'rinmas try..catch»** bor: istisno yuz bersa, u ushlanıb, promis **shu xato bilan rad etilgan** hisoblanadı. Ya'nı ijrochıdagi **`throw`** aynan `reject` kabı ishlaydı."),
            ("code", {
                "code": '''new Promise((resolve, reject) => {
  throw new Error("Xato!");         // throw
}).catch((e) => console.log("A: " + e.message));

new Promise((resolve, reject) => {
  reject(new Error("Xato!"));       // reject — xuddi shunday
}).catch((e) => console.log("B: " + e.message));''',
                "out": '''A: Xato!
B: Xato!''',
            }),

            ('h', 'Ishlovchilardagi xatolar'),
            ('p', "Bu nafaqat ijrochıda, **`.then` ishlovchisıda** ham ishlaydı: ishlovchıda `throw` qilsak yoki **dasturchı xatosı** (masalan, mavjud bo'lmagan funksiyanı chaqirιsh) yuz bersa — promis rad etiladi va eng yaqın `.catch` uni ushlaydı."),
            ("code", {
                "code": '''Promise.resolve("ok")
  .then((result) => { throw new Error("Xato!"); })   // throw
  .catch((e) => console.log("1: " + e.name + ": " + e.message));

Promise.resolve("ok")
  .then((result) => { blabla(); })                   // dasturchi xatosi
  .catch((e) => console.log("2: " + e.name));        // ReferenceError''',
                "out": '''1: Error: Xato!
2: ReferenceError''',
            }),

            ('h', 'Xatonı qayta ishlash → davom etιsh'),
            ('p', "`.catch` o'zını **`try..catch` kabı** tutadı. Agar `.catch` xatonı **qayta ishlab**, odatiy tarzda tugasa (throw qilmasa), zanjir **yana muvaffaqiyat rejimıda** davom etadı — keyingı `.then` ishlaydı."),
            ("code", {
                "code": '''new Promise((resolve, reject) => {
  throw new Error("Xato!");
})
  .catch((error) => {
    console.log("Xato qayta ishlandi, davom etamiz");
    // throw yo'q => odatiy tugadi
  })
  .then(() => console.log("Boshqaruv keyingi then ga o'tdi"));''',
                "out": '''Xato qayta ishlandi, davom etamiz
Boshqaruv keyingi then ga o'tdi''',
            }),

            ('h', 'Xatonı qayta tashlash (catch → catch)'),
            ('p', "Agar `.catch` xatonı **qayta ishlay olmasa** (faqat ba'zı turnı biladı), uni **`throw`** bilan qayta tashlaydı — boshqaruv **keyingı eng yaqın** xato ishlovchisıga o'tadı."),
            ("code", {
                "code": '''new Promise((resolve, reject) => {
  throw new Error("Xato!");
})
  .catch((error) => {                 // (*)
    if (error instanceof URIError) {
      // bu turni qayta ishlaymiz
    } else {
      console.log("Bu xatoni qayta ishlay olmayman");
      throw error;                    // keyingi catch ga uzatamiz
    }
  })
  .then(() => console.log("bajarilmaydi"))
  .catch((error) => console.log("Noma'lum xato: " + error.message)); // (**)''',
                "out": '''Bu xatoni qayta ishlay olmayman
Noma'lum xato: Xato!''',
            }),

            ('h', 'Ushlanmagan xatolar'),
            ('p', "Xato **qayta ishlanmasa** (oxirda `.catch` yo'q), u «tiqilıb qoladı» — jiddiy nosozlık belgisı. Brauzerda **`unhandledrejection`** hodisası hosil bo'ladı; **Node.js**'da esa **`process.on(\"unhandledRejection\", ...)`** bilan ushlaymız. Bu — ilovanı «jimgina o'lish»dan saqlash uchun oxirgı chora."),
            ("code", {
                "code": '''// Node.js: global ushlanmagan rad etish ishlovchisi
process.on("unhandledRejection", (reason) => {
  console.log("Ushlanmagan rad etish: " + reason.message);
});

new Promise(() => {
  throw new Error("Xato!");    // .catch yo'q!
});''',
                "out": "Ushlanmagan rad etish: Xato!",
            }),
            ('warn', "Ushlanmagan rad etishlarnı **albatta** kuzating (`unhandledrejection` yoki Node'da `process.on`): foydalanuvchini xabardor qiling yoki xatonı serverga yuboring — shunda ilova kutilmaganda ishlamay qolmaydi."),

            ('h', 'Amaliy misol: HttpError bilan'),
            ('p', "Foydalanuvchı xato klassı (**`HttpError`**) bilan: `.catch` faqat o'zı **biladıgan** (404) xatonı qayta ishlaydı, qolganını **qayta tashlaydı**. Quyida tarmoqnı soxta `loadJson` bilan taqlıd qilamız."),
            ("code", {
                "code": '''class HttpError extends Error {
  constructor(status, url) {
    super(status + " for " + url);
    this.name = "HttpError";
    this.status = status;
  }
}

function loadJson(url) {
  return new Promise((resolve) =>
    setTimeout(() => {
      if (url.includes("no-such")) resolve({ status: 404, url });
      else resolve({ status: 200, user: { name: "iliakan" } });
    }, 100)
  ).then((resp) => {
    if (resp.status === 200) return resp.user;
    throw new HttpError(resp.status, resp.url);
  });
}

function show(url) {
  return loadJson(url)
    .then((user) => console.log("Foydalanuvchi: " + user.name))
    .catch((err) => {
      if (err instanceof HttpError && err.status === 404)
        console.log("Topilmadi: " + url);   // bilamiz — qayta ishlaymiz
      else throw err;                        // noma'lum — tashqariga
    });
}

show("/user.json");
show("/no-such-user.json");''',
                "out": '''Foydalanuvchi: iliakan
Topilmadi: /no-such-user.json''',
            }),

            ('summary', [
                "Promis rad etilsa, boshqaruv **eng yaqın `.catch`** ga o'tadı; oradagi `.then` lar **chetlab o'tiladi**.",
                "Ijrochı/ishlovchıdagi **`throw`** (va dasturchı xatosı) `reject` kabı ishlaydı — «ko'rinmas try..catch».",
                "`.catch` xatonı **qayta ishlab** tugasa → zanjir davom etadı; **`throw`** qilsa → keyingı `.catch` ga o'tadı.",
                "Zanjir oxirıga **bitta `.catch`** — barcha xatolarnı ushlaydı; tur bo'yicha `instanceof` bilan ajratamız.",
                "Ushlanmagan rad etishnı **`unhandledrejection`** (Node'da `process.on`) bilan kuzatıb, ilovanı «o'lιsh»dan saqlaymız.",
            ]),
        ],
        "exercises": [
            ("Promis rad etilsa, boshqaruv qayerga o'tadı?", ['catch', '.catch', 'eng yaqin catch', 'xato ishlovchisiga']),
            ("Ijrochıdagi throw nimaga teng?", ['reject']),
            (".catch qayta ishlab tugasa, zanjir?", ['davom etadi', 'davom etadı']),
            ("Qayta ishlab bo'lmagan xatonı nima qilamız?", ['qayta tashlaymiz', 'throw', 'throw err']),
            ("Ushlanmagan rad etish hodisası (brauzer)?", ['unhandledrejection']),
        ],
        "quiz": [
            ("`.catch` xatodan darhol keyin bo'lιshi shartmı?", ['Yo\'q, keyinroq ham bo\'ladı', 'Ha, darhol', 'Faqat birinchı', 'Majburiy'], "Orada then bo'ladı."),
            ("Oradagi `.then` lar (xato bo'lsa)?", ['Chetlab o\'tiladi', 'Ishlaydı', 'Xato beradı', 'Kutadı'], "Eng yaqın catch'gacha."),
            ("Ijrochıdagi `throw new Error`?", ['reject kabı ishlaydı', 'E\'tiborsız', 'Skript o\'ladı', 'resolve'], "Ko'rinmas try..catch."),
            ("`.then` ichidagi `blabla()` (yo'q funksiya)?", ['Promisnı rad etadı', 'E\'tiborsız', 'resolve', 'Xato yo\'q'], "ReferenceError ushlanadı."),
            ("`.catch` qayta ishlab, throw qilmasa?", ['Keyingı then ishlaydı', 'Zanjir to\'xtaydı', 'Xato', 'catch takrorlanadı'], "Davom."),
            ("`.catch` ichidagi `throw error`?", ['Keyingı catch ga o\'tadı', 'E\'tiborsız', 'resolve', 'then ga'], "catch→catch."),
            ("Oxirda `.catch` yo'q + xato?", ['Ushlanmagan rad etish', 'E\'tiborsız', 'resolve', 'Hech narsa'], "«Tiqilıb qoladı»."),
            ("Node'da ushlanmagan rad etish?", ['process.on(\"unhandledRejection\")', 'try..catch', 'window.onerror', 'catch'], "Global."),
        ],
    },
]

HOMEWORK = [
    "1) `reject` qiladıgan promis yozıb, 2 `.then` dan keyin `.catch` bilan ushlang.",
    "2) `.catch` ichidagi xatonı `throw` qilıb, keyingı `.catch` ga uzating.",
    "3) `process.on(\"unhandledRejection\", ...)` qo'shιb, `.catch`sız promisnı kuzating.",
]

EXTRA = [
    ("Zanjir oxirıdagi bitta `.catch` nimani ushlaydı?", ['Barcha xatolarnı', 'Faqat oxirgisını', 'Faqat reject', 'Hech narsanı'], "reject + throw."),
    ("`.then(f, g)` dagi `g`?", ['Xato ishlovchisı', 'Muvaffaqiyat', 'finally', 'Yo\'q'], ".catch kabı."),
    ("Xatodan tiklanιsh yo'lı bo'lmasa?", ['`.catch` dan foydalanmasa ham bo\'ladı', 'Majburiy catch', 'throw doim', 'Skript o\'ladı'], "Global ushlaydı."),
    ("`instanceof HttpError` nega?", ['Faqat bilgan xatonı ishlash uchun', 'Tezlik', 'Majburiy', 'Xato kam'], "Qolganı qayta tashlanadı."),
    ("`unhandledrejection` qayerda?", ['Brauzerda (HTML standartı)', 'Node faqat', 'Hamma joyda', 'Hech qayerda'], "Node'da analogı."),
]
