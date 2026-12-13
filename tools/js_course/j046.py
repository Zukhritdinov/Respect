"""46-mavzu: Polifillar va transpilyatorlar (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 46,
    "group": "Fundamental",
    "title": "Polifillar va transpilyatorlar",
    "emoji": "🧩",
    "description": "JavaScript doim rivojlanadi, lekin har bir dvigatel hamma yangiliklarni qo'llamaydi. Babel transpilyatori yangi sintaksisni eski standartga qayta yozadi, polifillar esa yetishmayotgan funksiyalarni qo'shadi.",
}

LESSONS = [
    {
        "id": "46.1",
        "title": "Polifillar va transpilyatorlar",
        "body": [
            ('h', 'Til rivojlanadi — dvigatellar orqada qoladि'),
            ('p', "JavaScript — **jadal rivojlanayotgan** til: yangi imkoniyatlar takliflari paydo bo'ladi, tahlil qilinadi va ma'qullansa spetsifikatsiyaga ko'chiriladi. Lekin har bir **dvigatel** (brauzer/Node) qaysi yangiliklarni birinchi amalga oshirishni o'zi hal qiladি — ko'pincha standartning faqat bir qismi amalga oshirilgan bo'ladি. Qo'llab-quvvatlashni **compat-table** sahifasida tekshiriش mumkin."),
            ("code", {
                "code": '''function supports(name, test) {
  try {
    console.log((test() ? "\\u2713 " : "\\u2717 ") + name);
  } catch (e) {
    console.log("\\u2717 " + name + " - " + e.name);
  }
}
supports("Math.trunc", () => typeof Math.trunc === "function");
supports("String.includes", () => typeof "".includes === "function");
supports("?? operatori", () => (null ?? 1) === 1);
supports("** operatori", () => (2 ** 3) === 8);''',
                "out": '''✓ Math.trunc
✓ String.includes
✓ ?? operatori
✓ ** operatori''',
            }),

            ('h', 'Babel — transpilyator'),
            ('p', "Zamonaviy imkoniyatlarni eski dvigatel qo'llamasa, **Babel** yordamga keladি. **Transpilyator** — zamonaviy JavaScript kodini **eski standartga qayta yozadi**. Dasturchi Babel'ni **o'z kompyuterida** ishga tushiradi (saytga yuborishdan oldın); **webpack**/**brunch** kabi yig'uvchilar uni har o'zgarishdan keyin avtomatik ishga tushiradି. Masalan, strelkali funksiya va shablonli satr ES5'ga aylanadi:"),
            ("code", {
                "run": False,
                "code": '''// Zamonaviy kod (ES2015+):
const greet = (name) => `Salom, ${name}!`;
let width = null ?? 100;

// Babel uni taxminan shunday ES5'ga qayta yozadi:
var greet5 = function (name) {
  return "Salom, " + name + "!";
};
var width5 = null !== null && null !== void 0 ? null : 100;''',
                "out": "// Eski dvigatel endi SyntaxError bermaydi",
            }),

            ('h', 'Polifillar'),
            ('p', "Transpilyator **sintaksisني** o'zgartiradi, lekin yangi **o'rnatilgan funksiyalarni** (masalan `Math.trunc`) yaratmaydi. Shu yerda **polifil** kerak — skript bo'shliqlarni «to'ldiradி» va yetishmayotgan funksiyani qo'shadi. Odatda avval funksiya **bor-yo'qligini** tekshirib, mavjud bo'lsa teginmaydi. Mashhur to'plam — **core-js**."),
            ("code", {
                "code": '''// Polifil: funksiya yo'q bo'lsa - o'zimiz qo'shamiz
if (!Math.trunc) {
  Math.trunc = function(number) {
    return number < 0 ? Math.ceil(number) : Math.floor(number);
  };
}
console.log(Math.trunc(4.7));    // 4
console.log(Math.trunc(-4.7));   // -4''',
                "out": '''4
-4''',
            }),

            ('h', 'Xulosa: transpilyator va polifil'),
            ("table", [
                ["", "Transpilyator (Babel)", "Polifil (core-js)"],
                ["Nima bilan", "Yangi sintaksis: `=>`, `` `…` ``, `??`, `**`, `let`", "Yangi funksiyalar: `Math.trunc`, `\"\".includes`"],
                ["Qanday", "Kodni eski standartga qayta yozadi", "Yetishmayotgan funksiyani qo'shadi"],
                ["Qachon", "Dasturchi kompyuterida, yuborishdan oldın", "Brauzerda, skript yuklanganda"],
            ]),

            ('idea', "Bu — **Fundamental** darajaning oxirgi mavzusi. Endi **Amaliy daraja** boshlanadi: Obyektlar, massiv va string metodlari, prototiplar, sinflar, Promise/async va boshqa chuqurroq mavzular."),
            ('summary', [
                "Dvigatellar standartning faqat bir qismini qo'llaydi — compat-table tekshiradী.",
                "**Transpilyator (Babel)** zamonaviy **sintaksisni** eski standartga qayta yozadi.",
                "**Polifil (core-js)** yetishmayotgan **o'rnatilgan funksiyalarni** qo'shadi.",
                "Polifil avval funksiya **bor-yo'qligini** tekshiradী, so'ng qo'shadi.",
                "Babel — dasturchi mashinasida; polifil — brauzerda, yuklanganda.",
            ]),
        ],
        "exercises": [
            ("Yangi sintaksisni eski standartga qayta yozadi — ... ?", ['transpilyator', 'Babel', 'transpilyator (Babel)']),
            ("Yetishmayotgan funksiyani qo'shadi — ... ?", ['polifil', 'polyfill', 'core-js']),
            ("Mashhur transpilyator nomi?", ['Babel', 'babel']),
            ("Mashhur polifil to'plami nomi?", ['core-js', 'corejs']),
            ("Polifil funksiyani qo'shishdan oldın nima qiladi?", ['bor-yo`qligini tekshiradi', 'tekshiradi', 'borligini tekshiradi']),
        ],
        "quiz": [
            ("Nega hamma dvigatel barcha yangilikni qo'llamaydi?", ['Har biri o\'zi hal qiladि - qisman amalga oshiradি', 'Yangilik yo\'q', 'Standart yo\'q', 'Hamma bir xil'], "Qisman."),
            ("Babel nima qiladi?", ['Sintaksisni eski standartga qayta yozadi', 'Funksiya qo\'shadi', 'Kod bajaradी', 'Xato topadी'], "Transpilyator."),
            ("Polifil nima qiladi?", ['Yetishmayotgan funksiyani qo\'shadी', 'Sintaksisni o\'zgartiradী', 'Kod bajaradী', 'Sahifa ochadী'], "To'ldiradী."),
            ("Babel qayerda ishlaydi?", ['Dasturchi kompyuterida (yuborishdan oldın)', 'Brauzerda', 'Serverda', 'Hech qayerda'], "Oldindan."),
            ("Polifil qachon ishlaydি?", ['Brauzerda, skript yuklanganda', 'Yuborishdan oldın', 'Hech qachon', 'Kompilyatsiyada'], "Ish paytida."),
            ("Polifil funksiya **bor** bo'lsa nima qiladi?", ['Teginmaydি', 'Qayta yozadী', 'O\'chiradী', 'Xato beradী'], "Faqat yo'q bo'lsa."),
            ("`Math.trunc` — sintaksismi yoki funksiya?", ['Funksiya - polifil kerak', 'Sintaksis - Babel kerak', 'Operator', 'Kalit so\'z'], "O'rnatilgan funksiya."),
            ("`=>` ni eski dvigatelda ishlatish uchun?", ['Transpilyator (Babel)', 'Polifil', 'core-js', 'Hech narsa'], "Sintaksis."),
        ],
    },
]

HOMEWORK = [
    "1) `Math.trunc` uchun polifil yozib, musbat va manfiy sonda sinab ko'ring.",
    "2) Transpilyator va polifil farqini o'z so'zingiz bilan yozing.",
    "3) `supports(...)` yordamida brauzeringiz qaysi imkoniyatlarni qo'llashini tekshiring.",
]

EXTRA = [
    ("Transpilyator nima bilan ishlaydী?", ['Yangi sintaksis', 'O\'rnatilgan funksiyalar', 'Rasmlar', 'Stillar'], "`=>`, `??`..."),
    ("Polifil nima bilan ishlaydী?", ['Yangi o\'rnatilgan funksiyalar', 'Sintaksis', 'HTML', 'CSS'], "`Math.trunc`..."),
    ("compat-table nima ko'rsatadি?", ['Imkoniyatlar qo\'llab-quvvatlashini', 'Xatolarni', 'Narxlarni', 'Kodni'], "Qo'llab-quvvatlash."),
    ("Yig'uvchilar (webpack) nima qiladি?", ['Transpilyatorni avtomatik ishga tushiradী', 'Polifil o\'chiradী', 'Sahifa ochadী', 'Hech narsa'], "Avtomatlashtiradi."),
    ("Fundamental'dan keyin qaysi daraja?", ['Amaliy (Obyektlar...)', 'Ninja', 'Debug', 'Yo\'q'], "Amaliy daraja."),
]
