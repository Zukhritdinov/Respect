"""77-mavzu: Promise API (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 77,
    "group": "Chuqur",
    "title": "Promise API",
    "emoji": "🏁",
    "description": "Promise klassining 6 ta statik metodi: Promise.all, Promise.allSettled, Promise.race, Promise.any, Promise.resolve va Promise.reject. Ko'p promislarni parallel ishga tushirish, birinchisini kutish va natijalarni yig'ish.",
}

LESSONS = [
    {
        "id": "77.1",
        "title": "Promise API",
        "body": [
            ('h', 'Promise.all — hammasını kutadı'),
            ('p', "**`Promise.all(iterable)`** promislar massivını oladı va **yangı promis** qaytaradı — u **barchası** bajarilganda tugaydı, natijası esa **natijalar massivı**. Muhimı: massiv tartibı **asl promislar tartibıga** aynan mos (birinchı promis eng uzoq bajarilsa ham)."),
            ("code", {
                "code": '''Promise.all([
  new Promise((r) => setTimeout(() => r(1), 300)),   // eng sekin
  new Promise((r) => setTimeout(() => r(2), 200)),
  new Promise((r) => setTimeout(() => r(3), 100)),   // eng tez
]).then((res) => console.log(res.join(", ")));   // tartib: 1, 2, 3''',
                "out": "1, 2, 3",
            }),

            ('h', 'map + Promise.all'),
            ('p', "Keng tarqalgan usul: ma'lumotlar massivını **`.map`** bilan promislarga aylantirıb, natijanı `Promise.all` ga o'rash. Masalan, har sonning kvadratını «parallel» hisoblash."),
            ("code", {
                "code": '''let nums = [1, 2, 3];
let tasks = nums.map((n) =>
  new Promise((r) => setTimeout(() => r(n * n), 100))
);

Promise.all(tasks).then((res) => console.log("kvadratlar: " + res.join(", ")));''',
                "out": "kvadratlar: 1, 4, 9",
            }),

            ('h', 'Xato bo\'lsa — darhol rad etadı'),
            ('p', "Promislardan **birortası** rad etilsa, `Promise.all` **darhol** o'sha xato bilan tugaydı. Qolgan promislar natijası **e'tiborsız** qoldiriladi (ularnı «bekor qilish» tushunchası promisda yo'q — baribir tugaydı, lekin kuzatilmaydi)."),
            ("code", {
                "code": '''Promise.all([
  new Promise((res) => setTimeout(() => res(1), 100)),
  new Promise((res, rej) => setTimeout(() => rej(new Error("Xato!")), 200)),
  new Promise((res) => setTimeout(() => res(3), 300)),
])
  .then((res) => console.log(res))
  .catch((e) => console.log("Ushlandi: " + e.message));''',
                "out": "Ushlandi: Xato!",
            }),

            ('h', 'Promis bo\'lmagan qiymatlar'),
            ('p', "`Promise.all` ga **promis bo'lmagan** tayyor qiymatlarnı ham berιsh mumkin — ular yakuniy massivga **«qanday bo'lsa shundaı»** o'tadı."),
            ("code", {
                "code": '''Promise.all([
  new Promise((res) => setTimeout(() => res(1), 100)),
  2,     // promis emas
  3,     // promis emas
]).then((res) => console.log(res.join(", ")));''',
                "out": "1, 2, 3",
            }),

            ('h', 'Promise.allSettled — har doim hammasını kutadı'),
            ('p', "**`Promise.allSettled(iterable)`** har doim **barcha** promislar tugashını kutadı (xato bo'lsa ham). Natija — obyektlar massivı: muvaffaqiyatda **`{status:\"fulfilled\", value}`**, xatoda **`{status:\"rejected\", reason}`**. «Hammasi kerak, lekin bittası yiqilsa ham qolganı qiziq» vaziyatları uchun."),
            ("code", {
                "code": '''Promise.allSettled([
  Promise.resolve(1),
  Promise.reject(new Error("voy")),
  new Promise((res) => setTimeout(() => res(3), 100)),
]).then((results) => {
  for (let r of results) {
    if (r.status === "fulfilled") console.log("OK: " + r.value);
    else console.log("XATO: " + r.reason.message);
  }
});''',
                "out": '''OK: 1
XATO: voy
OK: 3''',
            }),

            ('h', 'Promise.race — birinchı tugagan'),
            ('p', "**`Promise.race(iterable)`** faqat **birinchı tugagan** promisnı kutadı — uning natijası **yoki xatosı** yakuniy natija bo'ladı, qolganları e'tiborsız. (Natija muvaffaqiyat bo'lishi shart emas — birinchı **reject** bo'lsa, race ham rad etiladi.)"),
            ("code", {
                "code": '''Promise.race([
  new Promise((res, rej) => setTimeout(() => rej(new Error("tez xato")), 100)),
  new Promise((res) => setTimeout(() => res(2), 200)),
  new Promise((res) => setTimeout(() => res(3), 300)),
]).then(
  (v) => console.log("natija: " + v),
  (e) => console.log("race xato: " + e.message)   // birinchi tugadi — reject
);''',
                "out": "race xato: tez xato",
            }),

            ('h', 'Promise.any — birinchı MUVAFFAQIYATLI'),
            ('p', "**`Promise.any(iterable)`** faqat **birinchı muvaffaqiyatlı** promisnı kutadı — rad etilganlarnı o'tkazıb yuboradı. Agar **hamması** rad etilsa, u **`AggregateError`** bilan tugaydı (barcha xatolar uning **`.errors`** massivıda)."),
            ("code", {
                "code": '''Promise.any([
  new Promise((res, rej) => setTimeout(() => rej(new Error("Xato!")), 100)),
  new Promise((res) => setTimeout(() => res(2), 200)),   // birinchi muvaffaqiyat
  new Promise((res) => setTimeout(() => res(3), 300)),
]).then((v) => console.log("any: " + v));''',
                "out": "any: 2",
            }),
            ("code", {
                "code": '''// hammasi rad etilsa — AggregateError
Promise.any([
  new Promise((res, rej) => setTimeout(() => rej(new Error("Xato 1")), 100)),
  new Promise((res, rej) => setTimeout(() => rej(new Error("Xato 2")), 200)),
]).catch((error) => {
  console.log(error.constructor.name);    // AggregateError
  console.log(error.errors[0].message);   // Xato 1
  console.log(error.errors[1].message);   // Xato 2
});''',
                "out": '''AggregateError
Xato 1
Xato 2''',
            }),

            ('h', 'Promise.resolve / Promise.reject'),
            ('p', "**`Promise.resolve(value)`** — `value` bilan tayyor muvaffaqiyatlı promis (`new Promise(r => r(value))` kabı). **`Promise.reject(error)`** — xatolı promis. Asosiy foyda — **moslik**: funksiya **har doim promis** qaytarıshi kerak bo'lganda (masalan, kesh)."),
            ("code", {
                "code": '''let ok = Promise.resolve("qiymat");
let bad = Promise.reject(new Error("xato"));

ok.then((v) => console.log("resolve: " + v));
bad.catch((e) => console.log("reject: " + e.message));''',
                "out": '''resolve: qiymat
reject: xato''',
            }),
            ("code", {
                "code": '''// Promise.resolve — kesh: qaytariladigan qiymat HAR DOIM promis bo'lsin
let cache = new Map();
function loadCached(key) {
  if (cache.has(key)) return Promise.resolve(cache.get(key)); // keshdan — darhol
  return new Promise((res) =>
    setTimeout(() => { let v = key.toUpperCase(); cache.set(key, v); res(v); }, 100)
  );
}

loadCached("data")
  .then((v) => console.log("1-marta: " + v))
  .then(() => loadCached("data"))          // endi keshdan
  .then((v) => console.log("2-marta (kesh): " + v));''',
                "out": '''1-marta: DATA
2-marta (kesh): DATA''',
            }),

            ('summary', [
                "**`Promise.all`** — hammasını kutadı, natijalarnı **asl tartibda** massivga yig'adı; bittası xato → **darhol** o'sha xato.",
                "**`Promise.allSettled`** — har doim **hammasını** kutadı; har biri uchun `{status, value}` yoki `{status, reason}`.",
                "**`Promise.race`** — **birinchı tugagan** (muvaffaqiyat yoki xato); qolganları e'tiborsız.",
                "**`Promise.any`** — birinchı **muvaffaqiyatlı**; hamması rad etilsa → **`AggregateError`** (`.errors`).",
                "**`Promise.resolve(v)`** / **`Promise.reject(e)`** — tayyor promis yasaydı (moslik uchun); eng ko'p ishlatiladigan — `Promise.all`.",
            ]),
        ],
        "exercises": [
            ("Hammasını kutıb natijalarnı yig'adıgan metod?", ['Promise.all', 'all']),
            ("Xato bo'lsa ham hammasını kutadıgan metod?", ['Promise.allSettled', 'allSettled']),
            ("Birinchı tugaganını oladıgan metod?", ['Promise.race', 'race']),
            ("Birinchı muvaffaqiyatlını oladıgan metod?", ['Promise.any', 'any']),
            ("Promise.all natijası qanday tartibda?", ['asl tartibda', 'asl promislar tartibida', 'kiritilgan tartibda']),
        ],
        "quiz": [
            ("`Promise.all` bittası rad etilsa?", ['Darhol o\'sha xato bilan tugaydı', 'Kutadı', 'E\'tiborsız', 'allSettled kabı'], "«Hammasi yoki hech narsa»."),
            ("`Promise.all` natija tartibı?", ['Asl promislar tartibı', 'Tugash tartibı', 'Tasodifiy', 'Teskarı'], "Vaqtga bog'lıq emas."),
            ("`Promise.allSettled` natija elementı?", ['{status, value/reason}', 'Faqat value', 'Faqat xato', 'Massiv'], "Har biri uchun holat."),
            ("`Promise.race` nimani oladı?", ['Birinchı tugaganını', 'Birinchı muvaffaqiyatlını', 'Hammasını', 'Oxirgisını'], "Xato ham bo'lιshi mumkin."),
            ("`Promise.any` birinchı reject nı?", ['O\'tkazıb yuboradı', 'Qaytaradı', 'Xato beradı', 'Kutadı'], "Muvaffaqiyatni kutadı."),
            ("`Promise.any` hamması rad etilsa?", ['AggregateError', 'undefined', 'null', 'Birinchı xato'], ".errors massivı."),
            ("`Promise.all` da promis bo'lmagan qiymat?", ['«Qanday bo\'lsa shundaı» o\'tadı', 'Xato', 'E\'tiborsız', 'undefined'], "Ruxsat."),
            ("`Promise.resolve(5)` nima?", ['5 bilan tayyor promis', 'Son', 'Xato', 'undefined'], "Moslik uchun."),
        ],
    },
]

HOMEWORK = [
    "1) 3 ta turlı kechikishli promisnı `Promise.all` bilan kutıb, natija tartibını ko'ring.",
    "2) Bitta promisnı rad etıb, `Promise.all` va `Promise.allSettled` farqını solishtiring.",
    "3) `Promise.race` va `Promise.any` nı bir xil promislarda sinab, farqını toping.",
]

EXTRA = [
    ("`Promise.all([p, 2, 3])` — 2 va 3?", ['Massivga shundaı o\'tadı', 'Xato', 'E\'tiborsız', 'Promisga aylanadı'], "Ruxsat."),
    ("`allSettled` qachon kerak?", ['Bitta yiqilsa ham qolganı kerak bo\'lsa', 'Har doim', 'Hech qachon', 'Tezlik uchun'], "«Hammasi yoki hech narsa» emas."),
    ("`race` birinchı reject bo'lsa?", ['race ham rad etiladi', 'Keyingisını kutadı', 'E\'tiborsız', 'any kabı'], "Birinchı tugagan."),
    ("`AggregateError.errors`?", ['Barcha xatolar massivı', 'Bitta xato', 'Satr', 'undefined'], "any hamması rad."),
    ("Nega `Promise.resolve` keraksız bo'lib qoladı?", ['async/await bilan', 'Har doim', 'Hech qachon', 'all bilan'], "Zamonaviy sintaksis."),
]
