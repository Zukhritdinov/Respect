"""87-mavzu: Eval: kod satrini bajarish (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 87,
    "group": "Chuqur",
    "title": "Eval: kod satrini bajarish",
    "emoji": "📝",
    "description": "O'rnatilgan eval funksiyasi kod satrini bajarish imkonini beradi. Natija, joriy leksik muhitga kirish, qat'iy rejimdagi farq, nega «eval is evil», va uning o'rniga window.eval hamda new Function.",
}

LESSONS = [
    {
        "id": "87.1",
        "title": "Eval: kod satrini bajarish",
        "body": [
            ('h', 'eval sintaksisı'),
            ('p', "O'rnatilgan **`eval(code)`** funksiyası **kod satrini** bajaradı. Satr katta bo'lιshi, qator o'tkazishlar, funksiya e'lonları va o'zgaruvchilarnı o'z ichiga olιshi mumkın."),
            ("code", {
                "code": '''let code = 'console.log("Salom")';
eval(code);   // Salom

eval(`
  function sum(a, b) { return a + b; }
  console.log(sum(2, 3));   // 5
`);''',
                "out": '''Salom
5''',
            }),

            ('h', 'Natija — oxirgı ko\'rsatma'),
            ('p', "`eval` nıng **natijası** — **oxirgı** ko'rsatmanı bajarιsh natijası."),
            ("code", {
                "code": '''console.log(eval("1 + 1"));            // 2
console.log(eval("let i = 0; ++i"));   // 1 — oxirgi ko'rsatma natijasi''',
                "out": '''2
1''',
            }),

            ('h', 'Joriy leksik muhit'),
            ('p', "**Oddiy (to'g'ridan-to'g'rı) `eval`** kod **joriy leksik muhitda** bajariladı — tashqı o'zgaruvchilarnı **ko'radı** va **o'zgartira oladı**."),
            ("code", {
                "code": '''let a = 1;

function f() {
  let a = 2;
  eval("console.log(a)");   // 2 — joriy muhitdagi a
}
f();

let x = 5;
eval("x = 10");             // tashqi o'zgaruvchini o'zgartiradi
console.log(x);             // 10''',
                "out": '''2
10''',
            }),

            ('h', 'Qat\'iy rejimda — o\'z muhitı'),
            ('p', "**Qat'iy rejimda** (modullar har doim strict) `eval` nıng **o'z leksik muhitı** bor: unda e'lon qilingan `var`/funksiyalar **tashqarıga oqib chiqmaydi**. Qat'iy rejimsız (masalan `new Function` tanasıda) esა `var`/funksiya e'lonları **tashqarıga ko'rinadı**."),
            ("code", {
                "code": '''// modul (strict): eval'ning o'z muhiti
eval("var y = 5; function g() {}");
console.log("strict: typeof y = " + typeof y + ", typeof g = " + typeof g);

// new Function tanasi — qat'iy rejimsiz: eval e'lonlari tashqariga oqadi
new Function(`
  eval("var yy = 5; function gg() {}");
  console.log("non-strict: typeof yy = " + typeof yy + ", typeof gg = " + typeof gg);
`)();''',
                "out": '''strict: typeof y = undefined, typeof g = undefined
non-strict: typeof yy = number, typeof gg = function''',
            }),

            ('h', 'Global sohada bajarιsh'),
            ('p', "`eval` kod tashqı o'zgaruvchilardan **foydalanmasa**, uni **global sohada** bajarιsh xavfsizroq: brauzerda **`window.eval(code)`**, Node'da **`globalThis.eval`** yoki **«bilvosita» `(0, eval)(code)`**. Bunda lokal o'zgaruvchilar **ko'rinmaydi**."),
            ("code", {
                "code": '''let value = 5;

function outer() {
  let value = 10;
  console.log(eval("value"));             // 10 — oddiy eval lokalni ko'radi
  console.log((0, eval)("typeof value")); // undefined — bilvosita eval global sohada, lokalni ko'rmaydi
}
outer();''',
                "out": '''10
undefined''',
            }),

            ('h', 'eval o\'rniga new Function'),
            ('p', "`eval`'dagi kodga tashqı ma'lumot kerak bo'lsa, uni **`new Function`** ga almashtiring va kerakli narsanı **argument** sifatıda uzating. `new Function` satrdan **global sohada** funksiya yasaydı — lokal o'zgaruvchilar unga ko'rinmaydi, lekin argument orqalı beriladı."),
            ("code", {
                "code": '''let f = new Function("a", "console.log(a)");
f(5);   // 5

function run() {
  let secret = 42;
  let g = new Function("s", "return s * 2");
  console.log(g(secret));   // 84 — lokalni argument sifatida uzatamiz
}
run();''',
                "out": '''5
84''',
            }),
            ('warn', "**«eval is evil»**: zamonaviy JS'da `eval` deyarlı kerak emas. **Xavfsizlık**: foydalanuvchı kiritgan yoki tashqarıdan kelgan satrnı **hech qachon** `eval` ga bermانg (begona kod ishga tushadı — XSS). Ma'lumot uchun **`JSON.parse`** kabı xavfsız vositalarnı ishlating."),

            ('summary', [
                "**`eval(code)`** kod satrini bajaradı va **oxirgı ko'rsatma** natijasını qaytaradı.",
                "Oddiy (to'g'ridan-to'g'rı) `eval` **joriy muhitda** — tashqı o'zgaruvchilarnı ko'radı/o'zgartiradı.",
                "**Qat'iy rejimda** `eval` nıng **o'z muhitı** bor — e'lonları oqib chiqmaydi.",
                "Global sohada uchun **`window.eval`** / bilvosita `(0, eval)`; lokal o'zgaruvchilar ko'rinmaydi.",
                "Ma'lumot kerak bo'lsa **`new Function`** + argument; `eval` xavfsız emas, kam ishlating.",
            ]),
        ],
        "exercises": [
            ("Kod satrini bajaradıgan funksiya?", ['eval']),
            ("`eval` natijası — qaysı ko'rsatma?", ['oxirgı', 'oxirgi', 'oxirgi ko\'rsatma']),
            ("Oddiy `eval` qaysı muhitda?", ['joriy leksik muhit', 'joriy', 'joriy muhit']),
            ("Global sohada eval uchun?", ['window.eval', 'globalThis.eval', '(0, eval)']),
            ("`eval` o'rniga tavsiya?", ['new Function', 'JSON.parse']),
        ],
        "quiz": [
            ("`eval('2+2')` natijası?", ['4', '\"2+2\"', 'undefined', 'Xato'], "Oxirgı ifoda."),
            ("`eval('a; b; c')` nimani qaytaradı?", ['c (oxirgı)', 'a', 'Hammasını', 'undefined'], "Oxirgı ko'rsatma."),
            ("Oddiy `eval` tashqı o'zgaruvchını?", ['Ko\'radı va o\'zgartiradı', 'Ko\'rmaydi', 'Faqat o\'qiydı', 'Xato'], "Joriy muhit."),
            ("Qat'iy rejimda eval e'lonları?", ['Tashqarıga oqmaydi', 'Oqadı', 'Xato', 'Global'], "O'z muhitı."),
            ("`window.eval` qaysı sohada?", ['Global', 'Lokal', 'Joriy', 'Yo\'q'], "Lokallarnı ko'rmaydi."),
            ("`new Function` qaysı sohada yaratiladi?", ['Global', 'Lokal', 'Joriy', 'eval'], "Argument uzatiladı."),
            ("Foydalanuvchı satrını eval qilιsh?", ['Xavfli (XSS)', 'Xavfsız', 'Tezroq', 'Tavsiya'], "JSON.parse."),
            ("Nega «eval is evil»?", ['Kam kerak, xavfli, sekin', 'Tezroq', 'Zarur', 'Strict'], "Zamonaviy almashtirιsh bor."),
        ],
    },
]

HOMEWORK = [
    "1) `eval` bilan kichik ifodanı (`\"2 * 3 + 1\"`) hisoblab, natijanı chiqaring.",
    "2) `eval` ichida tashqı o'zgaruvchını o'qıb va o'zgartirıb ko'ring.",
    "3) `eval` o'rniga `new Function` ishlatıb, lokal qiymatnı argument sifatıda uzating.",
]

EXTRA = [
    ("`eval` kod satrida nimalar bo'lιshi mumkın?", ['Funksiya, o\'zgaruvchı, ko\'p qator', 'Faqat ifoda', 'Faqat son', 'Faqat satr'], "To'liq kod."),
    ("To'g'rı va bilvosita `eval` farqı?", ['Muhit (joriy / global)', 'Tezlik', 'Natija', 'Yo\'q'], "(0, eval) global."),
    ("`new Function` lokallarnı ko'radımı?", ['Yo\'q (global soha)', 'Ha', 'Faqat var', 'Doim'], "Argument orqalı."),
    ("Minifikator eval bilan?", ['Lokal nomlarnı qisqartirmaydi', 'Tezroq', 'Xato', 'Yaxshiroq'], "Siqιsh yomonlashadı."),
    ("Ma'lumot satrını tahlil qilιsh?", ['JSON.parse', 'eval', 'new Function', 'window.eval'], "Xavfsız."),
]
