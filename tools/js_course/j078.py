"""78-mavzu: Promisifikatsiya (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 78,
    "group": "Chuqur",
    "title": "Promisifikatsiya",
    "emoji": "🔁",
    "description": "Promisifikatsiya — kolbek qabul qiladigan funksiyani promis qaytaradigan funksiyaga aylantirish. Qo'lda o'rash, umumiy promisify(f) yordamchisi, ko'p natijali kolbeklar va promisifikatsiyaning chegaralari.",
}

LESSONS = [
    {
        "id": "78.1",
        "title": "Promisifikatsiya",
        "body": [
            ('h', 'Qo\'lda promisifikatsiya'),
            ('p', "**Promisifikatsiya** — **kolbek** qabul qiladıgan funksiyanı olıb, o'rniga **promis qaytaradıgan** funksiyaga aylantirιsh. Ko'p kutubxonalar kolbeklarga asoslangan, promislar bilan ishlash esa qulayroq. O'rovchı funksiya butun ishnı asl funksiyaga topshiradı, unga o'z **kolbegını** beradı — o'sha kolbek chaqilganda promis `resolve`/`reject` bo'ladı."),
            ("code", {
                "code": '''// kolbekli (error-first) asl funksiya
function readFile(name, callback) {
  setTimeout(() => {
    if (name.includes("yoq")) callback(new Error("topilmadi: " + name));
    else callback(null, name + " mazmuni");
  }, 100);
}

// promisli versiya
function readFilePromise(name) {
  return new Promise((resolve, reject) => {
    readFile(name, (err, data) => {
      if (err) reject(err);
      else resolve(data);
    });
  });
}

readFilePromise("a.txt").then((d) => console.log("OK: " + d));
readFilePromise("yoq.txt").catch((e) => console.log("Xato: " + e.message));''',
                "out": '''OK: a.txt mazmuni
Xato: topilmadi: yoq.txt''',
            }),

            ('h', 'promisify(f) yordamchisı'),
            ('p', "Ko'p funksiyanı promisifikatsiya qilιsh kerak bo'lsa — umumiy **`promisify(f)`** yordamchisı yasaymız. U `f` nı olıb, **o'rovchı funksiya** qaytaradı: o'rovchı promis qaytaradı, chaqiruvnı `f` ga uzatadı va natijanı **o'z kolbegıda** kuzatadı. `f.call(this, ...args)` — o'rovchı metod sifatida chaqilsa, `this` saqlanadı."),
            ("code", {
                "code": '''function promisify(f) {
  return function (...args) {              // o'rovchi funksiya
    return new Promise((resolve, reject) => {
      function callback(err, result) {     // f uchun maxsus kolbek
        if (err) reject(err);
        else resolve(result);
      }
      args.push(callback);                 // kolbekni oxiriga qo'shamiz
      f.call(this, ...args);               // asl funksiyani chaqiramiz
    });
  };
}

function readFile(name, callback) {
  setTimeout(() => callback(null, name + " mazmuni"), 100);
}

let readFileP = promisify(readFile);
readFileP("a.txt").then((d) => console.log("promisify: " + d));''',
                "out": "promisify: a.txt mazmuni",
            }),

            ('h', 'Ko\'p natijalı kolbeklar: promisify(f, true)'),
            ('p', "Asl `f` kolbegı **bir nechta** natija bersa (`callback(err, res1, res2, ...)`), yaxshilangan `promisify(f, true)` promisnı **natijalar massivı** bilan resolve qiladı. `manyArgs` berilmasa — faqat **birinchı** natija."),
            ("code", {
                "code": '''function promisify(f, manyArgs = false) {
  return function (...args) {
    return new Promise((resolve, reject) => {
      function callback(err, ...results) {
        if (err) reject(err);
        else resolve(manyArgs ? results : results[0]);
      }
      args.push(callback);
      f.call(this, ...args);
    });
  };
}

// kolbekka ikki natija beradi: callback(err, width, height)
function getImageSize(name, callback) {
  setTimeout(() => callback(null, 800, 600), 100);
}

promisify(getImageSize)("rasm.png")
  .then((result) => console.log("manyArgs siz: " + result));          // 800
promisify(getImageSize, true)("rasm.png")
  .then(([w, h]) => console.log("manyArgs bilan: " + w + "x" + h));   // 800x600''',
                "out": '''manyArgs siz: 800
manyArgs bilan: 800x600''',
            }),

            ('h', 'Ekzotik formatlar — «qo\'lda»'),
            ('p', "Kolbek **ekzotık** formatda bo'lsa (masalan **err'siz**: `callback(result)`), uni yordamchisız, **qo'lda** o'raymız. (Node.js'da tayyor **`util.promisify`** ham bor — standart «error-first» funksiyalar uchun.)"),
            ("code", {
                "code": '''// err'siz kolbek: callback(result)
function askLater(question, callback) {
  setTimeout(() => callback("«" + question + "» javobi: 42"), 100);
}

// qo'lda promisifikatsiya
function askPromise(question) {
  return new Promise((resolve) => askLater(question, resolve));
}

askPromise("Hayot ma'nosi?").then((a) => console.log(a));''',
                "out": "«Hayot ma'nosi?» javobi: 42",
            }),

            ('h', 'Chegara: promis faqat bitta natija'),
            ('p', "Promisifikatsiya har qanday kolbekning **o'rnını bosmaydi**: **promis faqat bitta natijaga** ega bo'ladı, kolbek esა texnık jihatdan **ko'p marta** chaqilishı mumkin. Shuning uchun u faqat kolbeknı **bir marta** chaqiradıgan funksiyalar uchun. Keyingı chaqiruvlar **e'tiborsız**."),
            ("code", {
                "code": '''// kolbekni 3 marta chaqiradigan funksiya
function everySecond(callback) {
  let n = 0;
  let timer = setInterval(() => {
    n++;
    callback(null, n);
    if (n === 3) clearInterval(timer);
  }, 100);
}

everySecond((err, n) => console.log("kolbek: " + n));   // 1, 2, 3

function promisify(f) {
  return (...args) =>
    new Promise((resolve, reject) => {
      f(...args, (err, result) => (err ? reject(err) : resolve(result)));
    });
}

promisify(everySecond)().then((n) => console.log("promis: " + n)); // faqat 1''',
                "out": '''kolbek: 1
promis: 1
kolbek: 2
kolbek: 3''',
            }),

            ('summary', [
                "**Promisifikatsiya** — kolbeklı funksiyanı **promis qaytaradıgan** funksiyaga aylantirιsh.",
                "O'rovchı funksiya `new Promise` ichida asl `f` nı chaqiradı, unga **kolbek** beradı: xatoda `reject`, natijada `resolve`.",
                "Umumiy **`promisify(f)`** — har qanday error-first funksiyanı o'raydı; `f.call(this, ...args)` bilan `this` saqlanadı.",
                "**`promisify(f, true)`** ko'p natijanı **massiv** sifatida beradı; Node'da tayyor **`util.promisify`**.",
                "Chegara: promis **bitta** natijalı — faqat kolbeknı **bir marta** chaqiradıgan funksiyalar uchun.",
            ]),
        ],
        "exercises": [
            ("Kolbeklı funksiyanı promisliga aylantirιsh?", ['promisifikatsiya', 'promisification']),
            ("Umumiy yordamchı funksiya nomı?", ['promisify', 'promisify(f)']),
            ("Ko'p natija uchun 2-argument?", ['true', 'manyArgs', 'manyArgs=true']),
            ("Node'dagi tayyor metod?", ['util.promisify', 'promisify']),
            ("Promis necha natijaga ega?", ['bitta', 'bir', '1']),
        ],
        "quiz": [
            ("Promisifikatsiya nima qiladı?", ['Kolbeklını promisli qiladı', 'Promisnı kolbekli', 'Sinxron qiladı', 'Tezlashtiradı'], "O'rash."),
            ("O'rovchı ichida xatoda?", ['reject(err)', 'resolve(err)', 'throw', 'return'], "Error-first."),
            ("`f.call(this, ...args)` nega?", ['this nı saqlash uchun', 'Tezlik', 'Majburiy', 'Xato uchun'], "Metod sifatida."),
            ("`promisify(f, true)` natijası?", ['Natijalar massivı', 'Birinchı natija', 'undefined', 'Xato'], "manyArgs."),
            ("`promisify(f)` (manyArgs'sız) natijası?", ['Birinchı natija (results[0])', 'Massiv', 'Hammasi', 'undefined'], "Default."),
            ("Err'siz kolbek (callback(result))?", ['Qo\'lda promisifikatsiya', 'promisify(f)', 'Imkonsız', 'util.promisify'], "Ekzotık format."),
            ("Kolbek 3 marta chaqilsa, promis?", ['Faqat 1-chaqiruvnı oladı', 'Hammasını', '3 marta resolve', 'Xato'], "Bitta natija."),
            ("Promisifikatsiya chegarası?", ['Bir martalık kolbeklar uchun', 'Hamma uchun', 'Faqat sinxron', 'Faqat xato'], "Promis bitta natijalı."),
        ],
    },
]

HOMEWORK = [
    "1) `setTimeout` bilan error-first kolbeklı funksiya yozıb, uni qo'lda promisifikatsiya qiling.",
    "2) Umumiy `promisify(f)` yordamchisını yozıb, shu funksiyaga qo'llang.",
    "3) `callback(err, a, b)` beradıgan funksiyanı `promisify(f, true)` bilan o'rang.",
]

EXTRA = [
    ("O'rovchı funksiya nima qaytaradı?", ['Promis', 'Kolbek', 'Massiv', 'undefined'], "Promisli versiya."),
    ("Kolbek `f` argumentlarıning qayerıga qo'shiladı?", ['Oxirıga (push)', 'Boshıga', 'O\'rtasıga', 'Alohida'], "args.push."),
    ("`manyArgs` false bo'lsa `resolve`?", ['results[0]', 'results', 'err', 'undefined'], "Birinchı."),
    ("`util.promisify` qayerda?", ['Node.js', 'Brauzer', 'Hamma joyda', 'Hech qayerda'], "O'rnatilgan."),
    ("Nega ko'p martalık kolbeknı promisify qilib bo'lmaydi?", ['Promis bitta natijalı', 'Sekin', 'Xato', 'Massiv kerak'], "Keyingiları e'tiborsız."),
]
