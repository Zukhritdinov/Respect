"""21-mavzu: Ma'lumotnomalar va spetsifikatsiyalar (eski interaktiv mavzudan ko'chirilgan).

STYLE = 2. Manba: kursning o'z eski mavzusi (js-runtime.js). Misollar Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 21,
    "group": "Fundamental",
    "title": "Ma'lumotnomalar va spetsifikatsiyalar",
    "emoji": "📘",
    "description": "Asoslarni o'rgangandan keyin qayerga murojaat qilish kerak: ECMA-262 spetsifikatsiyasi, TC39 takliflari, MDN ma'lumotnomasi va brauzerlar moslik jadvallari (caniuse, kangax).",
}

LESSONS = [
    {
        "id": "21.1",
        "title": "Ma'lumotnomalar va spetsifikatsiyalar",
        "body": [
            ('h', 'Darslikdan keyin'),
            ('p', "Bu kurs — darslik: u tilni bosqichma-bosqich o'zlashtirishga yordam beradi. Lekin asoslarni yaxshi o'rganganingizdan keyin sizga **qo'shimcha ma'lumot manbalari** kerak bo'ladi."),
            ('p', "Ular uch turga bo'linadi: tilni belgilovchi **spetsifikatsiya**, misollar bilan **ma'lumotnomalar** va qaysi imkoniyat qayerda ishlashini ko'rsatuvchi **moslik jadvallari**."),
            ('table', [
                ['Manba', 'Nima uchun'],
                ['**ECMA-262**', "Tilning o'zi — eng chuqur, aniq, rasmiy"],
                ['**TC39 takliflari**', "Eng yangi imkoniyatlar (stage 3)"],
                ['**MDN**', "Misollar bilan — kundalik ish uchun"],
                ['**caniuse / kangax**', "Qaysi brauzer/dvigatel nimani qo'llaydi"],
            ]),
            ("code", {
                "code": '''// Darslik — asoslarni bosqichma-bosqich o'rgatadi.
// Keyin esa aniq savollar uchun ma'lumotnomalar kerak bo'ladi:
let sources = {
  "Spetsifikatsiya": "ECMA-262 - tilning o'zi, eng aniq manba",
  "Ma'lumotnoma": "MDN - misollar bilan, kundalik ish uchun",
  "Moslik jadvallari": "caniuse.com, kangax compat-table"
};

for (let [name, desc] of Object.entries(sources)) {
  console.log(name + ": " + desc);
}''',
                "out": '''Spetsifikatsiya: ECMA-262 - tilning o'zi, eng aniq manba
Ma'lumotnoma: MDN - misollar bilan, kundalik ish uchun
Moslik jadvallari: caniuse.com, kangax compat-table''',
            }),

            ('h', 'Spetsifikatsiya: ECMA-262'),
            ('p', "**ECMA-262** spetsifikatsiyasi JavaScript haqidagi eng chuqur, batafsil va rasmiylashtirilgan ma'lumotni o'z ichiga oladi — aynan u **tilning o'zini** belgilaydi. Boshida uning rasmiy uslubi og'irroq tuyuladi: eng ishonchli ma'lumot kerak bo'lsa to'g'ri joy shu, lekin kundalik foydalanish uchun emas."),
            ('p', "Yangi versiyasi har yili chiqadi. Rasmiy chiqqunga qadar joriy qoralamasi bilan tanishish mumkin: `tc39.es/ecma262`."),
            ("code", {
                "code": '''// Spetsifikatsiya tilning xatti-harakatini aniq belgilaydi.
// Quyidagilar "g'alati" ko'rinsa ham - aynan ECMA-262 ga mos:
console.log(typeof null);         // "object" - tarixiy qoida
console.log(Object.is(NaN, NaN)); // true - SameValue algoritmi
console.log([10, 1, 2].sort());   // standart saralash satr sifatida
console.log(0.1 + 0.2);           // IEEE-754 son formati''',
                "out": '''object
true
[ 1, 10, 2 ]
0.30000000000000004''',
            }),
            ('tip', "Kurs davomida ko'rgan «g'alati» natijalarning barchasi spetsifikatsiyada aniq yozilgan: `SameValue` (`Object.is`), IEEE-754 sonlar, satr sifatida saralash."),

            ('h', 'Yangi imkoniyatlar: TC39 takliflari'),
            ('p', "Eng so'nggi imkoniyatlar — jumladan «deyarli standartga kirgan» **stage 3** takliflar — `github.com/tc39/proposals` da. **TC39** — tilni rivojlantiruvchi qo'mita. Har bir imkoniyat bosqichlardan o'tadi: **stage 3** — deyarli tayyor va dvigatellar amalga oshira boshlagan; **stage 4** — keyingi yillik standartga kiradi."),
            ("code", {
                "code": '''// Har yili yangi ECMAScript versiyasi yangi imkoniyat qo'shadi.
// Ular shu muhitda bor-yo'qligini tekshiramiz:
let features = {
  "Array.prototype.at (ES2022)":       typeof [].at === "function",
  "Object.hasOwn (ES2022)":            typeof Object.hasOwn === "function",
  "Array.prototype.findLast (ES2023)": typeof [].findLast === "function",
  "Array.prototype.toSorted (ES2023)": typeof [].toSorted === "function",
  "Object.groupBy (ES2024)":           typeof Object.groupBy === "function"
};

for (let [name, ok] of Object.entries(features)) {
  console.log((ok ? "bor: " : "yo'q: ") + name);
}''',
                "out": '''bor: Array.prototype.at (ES2022)
bor: Object.hasOwn (ES2022)
bor: Array.prototype.findLast (ES2023)
bor: Array.prototype.toSorted (ES2023)
bor: Object.groupBy (ES2024)''',
            }),

            ('h', "Ma'lumotnoma: MDN"),
            ('p', "**MDN** (Mozilla) JavaScript Reference — misollar bilan ma'lumotnoma: til funksiyalari, o'rnatilgan obyekt metodlari va hokazo haqida batafsil. Manzili: `developer.mozilla.org/.../JavaScript/Reference`."),
            ('p', "Ko'pincha saytga kirish o'rniga qidiruvdan foydalanish qulayroq: **«MDN [mavzu]»** deb yozing. Masalan `parseInt` haqida — «MDN parseInt»."),
            ("code", {
                "code": '''// MDN'da parseInt haqida o'qigach, kodda nimani kutishni bilamiz:
console.log(parseInt("100px"));     // 100
console.log(parseInt("ff", 16));    // 255 - ikkinchi argument: sanoq sistemasi
console.log(parseInt("0.0000005")); // 0
console.log(parseInt(0.0000005));   // 5 - son avval "5e-7" satriga aylanadi!

let query = "MDN parseInt";
console.log("qidiruv:", query.split(" ").join("+"));''',
                "out": '''100
255
0
5
qidiruv: MDN+parseInt''',
            }),
            ('warn', "`parseInt(0.0000005)` → **5**, chunki juda kichik son avval `\"5e-7\"` satriga aylanadi va `parseInt` faqat boshidan o'qiydi. Aynan shunday nozikliklar uchun ma'lumotnoma kerak."),

            ('h', 'Moslik jadvallari'),
            ('p', "JavaScript rivojlanayotgan til — unga doimo yangi narsa qo'shiladi. Qaysi imkoniyat qayerda ishlashini ko'rsatuvchi manbalar:"),
            ('list', [
                "`caniuse.com` — har bir imkoniyatning brauzerlarda qo'llab-quvvatlanishi;",
                "`kangax.github.io/compat-table` — dvigatellar bo'yicha jadval.",
            ]),
            ('p', "Jadvallardan tashqari, imkoniyatni **kodning o'zida** ham tekshirish mumkin (feature detection):"),
            ("code", {
                "code": '''// Imkoniyat bor-yo'qligini kod ichida tekshirish (feature detection):
function supported(check) {
  return check ? "qo'llab-quvvatlanadi" : "yo'q - polifil kerak";
}

console.log("structuredClone:", supported(typeof structuredClone === "function"));
console.log("Array.prototype.at:", supported("at" in Array.prototype));
console.log("Intl:", supported(typeof Intl === "object"));
console.log("Yangi narsa X:", supported(typeof globalThis.someNewFeature === "function"));''',
                "out": '''structuredClone: qo'llab-quvvatlanadi
Array.prototype.at: qo'llab-quvvatlanadi
Intl: qo'llab-quvvatlanadi
Yangi narsa X: yo'q - polifil kerak''',
            }),

            ('summary', [
                "**ECMA-262** — tilni belgilovchi rasmiy spetsifikatsiya; aniq, lekin og'ir. Qoralama: `tc39.es/ecma262`.",
                "**TC39 takliflari** — eng yangi, «deyarli standartdagi» imkoniyatlar: `github.com/tc39/proposals`.",
                "**MDN** — misollar bilan ma'lumotnoma; qidiruvda «MDN [mavzu]» deb yozing.",
                "**caniuse** va **kangax** — qaysi imkoniyat qaysi brauzer/dvigatelda ishlaydi.",
            ]),
        ],
        "exercises": [
            ("Tilning o'zini belgilovchi rasmiy spetsifikatsiya nomi?", ['ECMA-262', 'ECMA 262']),
            ("Misollar bilan, kundalik ishga qulay ma'lumotnoma (3 harf)?", ['MDN']),
            ("Tilni rivojlantiruvchi qo'mita nomi?", ['TC39']),
            ("Taklif qaysi bosqichda yillik standartga kiradi? (stage __)", ['4', 'stage 4', '4-bosqich']),
            ("Brauzerlar moslik jadvali bo'lgan mashhur sayt nomi?", ['caniuse', 'caniuse.com']),
        ],
        "quiz": [
            ("Asoslarni o'rgangandan keyin nima kerak bo'ladi?", ["Qo'shimcha ma'lumot manbalari", "Boshqa dasturlash tili", 'Faqat yangi darslik', 'Hech narsa'], "Spetsifikatsiya, ma'lumotnoma, jadvallar."),
            ('JavaScript tilini qaysi hujjat belgilaydi?', ['ECMA-262', 'RFC 4627', 'HTML5', 'ISO 9001'], "ECMA-262 — tilning o'zi."),
            ('ECMA-262 qanday manba?', ['Eng chuqur, batafsil va rasmiy', 'Faqat misollar', 'Faqat moslik jadvali', 'Faqat yangiliklar'], "Rasmiy spetsifikatsiya."),
            ('Spetsifikatsiyaning yangi versiyasi qancha vaqtda chiqadi?', ['Har yili', 'Har 10 yilda', 'Har oyda', 'Faqat bir marta'], "Yillik."),
            ('«Stage 3 proposals» nima?', ['Standartga deyarli kirgan takliflar', 'Eskirgan imkoniyatlar', 'Xavfli funksiyalar', 'Brauzer xatolari'], "Deyarli tayyor."),
            ('TC39 nima?', ["Tilni rivojlantiruvchi qo'mita", 'Brauzer nomi', 'Dvigatel nomi', "Ma'lumotnoma sayti"], "Qo'mita."),
            ('MDN nima?', ["Misollar bilan JavaScript ma'lumotnomasi", 'Dvigatel', 'Brauzer', 'Spetsifikatsiya'], "Mozilla ma'lumotnomasi."),
            ("MDN'da ma'lumot topishning qulay usuli?", ['Qidiruvga «MDN [mavzu]» deb yozish', 'Saytni boshidan o\'qish', 'Spetsifikatsiyani ochish', 'Konsolga yozish'], "Qidiruv tez."),
        ],
    },
]

HOMEWORK = [
    "1) `tc39.es/ecma262`, MDN va `caniuse.com` ni oching — har birining nima uchun kerakligini bir gap bilan yozing.",
    "2) MDN'dan `Array.prototype.flat` haqida o'qing va qisqacha nima qilishini yozing.",
    "3) `caniuse.com` da bitta imkoniyatni (masalan `structuredClone`) qidirib, qaysi brauzerlarda ishlashini aniqlang.",
]

EXTRA = [
    ('Spetsifikatsiyaning joriy qoralamasi qayerda?', ['tc39.es/ecma262', 'caniuse.com', 'developer.mozilla.org', 'kangax.github.io'], "TC39 sayti."),
    ('Taklif qaysi bosqichda yillik standartga kiradi?', ['Stage 4', 'Stage 1', 'Stage 0', 'Stage 2'], "4-bosqich."),
    ("MDN'ni kim yuritadi?", ['Mozilla', 'Google', 'Microsoft', 'Apple'], "Mozilla."),
    ('Imkoniyatni kod ichida tekshirish nima deyiladi?', ['Feature detection', 'Transpilyatsiya', 'Kompilyatsiya', 'Minifikatsiya'], "Borligini tekshirish."),
    ('caniuse.com nima ko\'rsatadi?', ['Imkoniyat qaysi brauzerda ishlashini', 'Kod xatolarini', 'Spetsifikatsiya matnini', 'MDN misollarini'], "Moslik jadvali."),
]
