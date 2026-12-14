"""73-mavzu: Kirish: kolbeklar (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 73,
    "group": "Chuqur",
    "title": "Kirish: kolbeklar",
    "emoji": "⏳",
    "description": "JavaScript dagi ko'p amallar asinxron — hozir emas, keyinroq tugaydi. Kolbek (callback) — ish tugaganda chaqiriladigan funksiya. «Xato birinchi» qoidasi va «kolbeklar do'zaxi» (pyramid of doom) bilan tanishamiz.",
}

LESSONS = [
    {
        "id": "73.1",
        "title": "Kirish: kolbeklar",
        "body": [
            ('h', 'Asinxron amallar'),
            ('p', "Ko'p amallar (fayl/skript yuklash, tarmoq so'rovı, taymer) **asinxron**: funksiya ishni **boshlaydı** va darhol qaytadı, ish esa **keyinroq** tugaydı. Shuning uchun undan keyingı kod natijani **kutmaydi**. Misollarda `setTimeout` bilan «uzoq» amalnı taqlid qilamız."),
            ("code", {
                "code": '''function loadScript(src, callback) {
  // "yuklash" uzoq davom etadi (bu yerda - 100ms taqlid)
  setTimeout(() => callback(src), 100);
}

loadScript("1.js", (src) => console.log("yuklandi: " + src));
console.log("asosiy kod — yuklanishni kutmaydi");''',
                "out": '''asosiy kod — yuklanishni kutmaydi
yuklandi: 1.js''',
            }),
            ('warn', "Diqqat: «asosiy kod» **birinchı** chiqdı, kolbek esa keyin — garchı kodda yuqorıda yozilgan bo'lsa ham. Asinxron amal fonda ketadı, qolgan kod to'xtamaydi."),

            ('h', 'Kolbek — ish tugaganda chaqiladı'),
            ('p', "**Kolbek (callback)** — funksiyaga argument sifatida beriladıgan boshqa funksiya; u amal **tugaganda** chaqiladı. Natijadan foydalanadıgan kod shu kolbek **ichida** bo'lishi kerak — faqat o'sha paytda natija tayyor."),
            ("code", {
                "code": '''function loadScript(src, callback) {
  setTimeout(() => callback(src), 100);
}

loadScript("modul.js", function (src) {
  // bu faqat "yuklangandan" keyin ishlaydi
  console.log(src + " tayyor, ishlatsa bo'ladi");
});''',
                "out": "modul.js tayyor, ishlatsa bo'ladi",
            }),

            ('h', 'Kolbek ichida kolbek — ketma-ket'),
            ('p', "Ikkı amalnı **birin-ketin** bajarιsh kerak bo'lsa (avval biri, keyin ikkinchisı), ikkinchı chaqiruvnı birinchisıning kolbekı **ichiga** qo'yamız."),
            ("code", {
                "code": '''function loadScript(src, callback) {
  setTimeout(() => callback(src), 100);
}

loadScript("1.js", function () {
  console.log("1.js yuklandi");
  loadScript("2.js", function () {
    console.log("2.js yuklandi");
  });
});''',
                "out": '''1.js yuklandi
2.js yuklandi''',
            }),

            ('h', 'Xatolarni ushlash: «xato birinchi» kolbek'),
            ('p', "Keng tarqalgan qoida — **«error-first callback»**: kolbekning **1-argumentı** — xato uchun. Xato bo'lsa `callback(err)`, muvaffaqiyatda `callback(null, natija)`. Bitta funksiya har ikkı holnı ham qayta ishlaydı."),
            ("code", {
                "code": '''function loadScript(src, callback) {
  setTimeout(() => {
    if (src.includes("yoq")) callback(new Error(src + " topilmadi"));
    else callback(null, src);
  }, 100);
}

function handle(err, src) {
  if (err) console.log("Xato: " + err.message);
  else console.log("OK: " + src);
}

loadScript("1.js", handle);
loadScript("yoq.js", handle);''',
                "out": '''OK: 1.js
Xato: yoq.js topilmadi''',
            }),

            ('h', 'Kolbeklar piramidası (do\'zaxı)'),
            ('p', "Ketma-ket ko'p amal kerak bo'lsa, kolbeklar bir-birining ichiga joylashadı va kod **o'ngga** o'sab boradı — o'qιsh va qo'llab-quvvatlash qiyinlashadı. Buni **«kolbeklar do'zaxı»** yoki **«pyramid of doom»** deyishadı."),
            ("code", {
                "code": '''function loadScript(src, callback) {
  setTimeout(() => callback(null, src), 100);
}

loadScript("1.js", function (err, s) {
  console.log("1.js");
  loadScript("2.js", function (err, s) {
    console.log("2.js");
    loadScript("3.js", function (err, s) {
      console.log("3.js — hammasi tayyor");   // (*) chuqurlashib ketdi
    });
  });
});''',
                "out": '''1.js
2.js
3.js — hammasi tayyor''',
            }),
            ('idea', "Piramidadan qutulιsh uchun har amalnı alohida funksiyaga ajratιsh mumkin, lekin kod bo'lak-bo'lak bo'lib o'qιsh qiyinlashadı. **Eng yaxshı yechım — keyingı mavzudagi promislar.**"),

            ('summary', [
                "**Asinxron** funksiya amalnı boshlab darhol qaytadı; undan keyingı kod natijanı **kutmaydi**.",
                "**Kolbek** — amal tugaganda chaqiladıgan funksiya; natijadan foydalanadıgan kod uning **ichida** bo'ladı.",
                "Ketma-ket amallar uchun kolbeklar bir-biriga **ichma-ich** joylashadı.",
                "**«Xato birinchi»**: `callback(err)` — xato, `callback(null, natija)` — muvaffaqiyat.",
                "Ko'p ichma-ich kolbek → **«kolbeklar piramidası»**; buni promislar yaxshiroq hal qiladı.",
            ]),
        ],
        "exercises": [
            ("Amalni boshlab kutmasdan qaytadıgan funksiyalar qanaqa?", ['asinxron', 'async']),
            ("Ish tugaganda chaqiladıgan funksiya?", ['kolbek', 'callback']),
            ("«Xato birinchi»da err qaysı argument?", ['birinchi', '1', 'birinchisi']),
            ("Ichma-ich kolbeklar muammosı nomı?", ['piramida', 'dozax', 'pyramid of doom', 'kolbeklar dozaxi']),
            ("Piramidanı yaxshiroq hal qiladıgan narsa?", ['promis', 'promise', 'promislar']),
        ],
        "quiz": [
            ("Asinxron amaldan keyingı kod?", ['Natijanı kutmaydı', 'Kutadı', 'Xato beradı', 'Ishlamaydı'], "Fonda ketadı."),
            ("Kolbek qachon chaqiladı?", ['Amal tugaganda', 'Darhol', 'Hech qachon', 'Avval'], "Tugagach."),
            ("Natijadan qayerda foydalanamız?", ['Kolbek ichida', 'Undan keyin', 'Avval', 'Global'], "Faqat tayyor paytda."),
            ("«Xato birinchi»da muvaffaqiyat?", ['callback(null, natija)', 'callback(natija)', 'callback(err)', 'throw'], "1-argument null."),
            ("Ketma-ket amallar kolbekları?", ['Ichma-ich joylashadı', 'Parallel', 'Yo\'qoladı', 'Bitta'], "Piramida."),
            ("«Pyramid of doom» nima?", ['Ko\'p ichma-ich kolbek', 'Tez kod', 'Xatosız kod', 'Promis'], "O'ngga o'sadi."),
            ("Eng yaxshı yechım?", ['Promislar', 'Ko\'proq kolbek', 'setTimeout', 'Global o\'zgaruvchı'], "Keyingı mavzu."),
            ("`callback(new Error(...))` nima?", ['Xatonı bildiradı', 'Muvaffaqiyat', 'Natija', 'Hech narsa'], "Error-first."),
        ],
    },
]

HOMEWORK = [
    "1) `setTimeout` bilan soxta `loadScript(src, cb)` yozıb, 2 skriptnı ketma-ket yuklang.",
    "2) «Xato birinchi» qoidasını qo'llab, xatonı va natijanı bitta funksiyada ushlang.",
    "3) 3 ta ichma-ich kolbek yozιb, «piramida» qanday ko'rinishını his qiling.",
]

EXTRA = [
    ("`setTimeout(fn, 100)` nima qiladı?", ['fn ni 100ms keyin chaqiradı', 'Darhol', 'Hech qachon', 'Xato'], "Taymer."),
    ("Asinxron amal fonda ketganda asosiy kod?", ['Davom etadı', 'To\'xtaydı', 'Xato', 'Kutadı'], "Bloklamaydi."),
    ("Kolbek anonim funksiya bo'lsa?", ['Bo\'ladı', 'Bo\'lmaydı', 'Xato', 'Faqat nomli'], "Odatda shunday."),
    ("Error-first kolbekda 2-argument?", ['Natija', 'Xato', 'null doim', 'Yo\'q'], "callback(null, res)."),
    ("Kolbeklar piramidası nega yomon?", ['O\'qιsh/qo\'llab-quvvatlash qiyin', 'Sekin', 'Xato ko\'p', 'Ishlamaydı'], "Chuqurlashadı."),
]
