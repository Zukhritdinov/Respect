"""43-mavzu: Izohlar (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 43,
    "group": "Fundamental",
    "title": "Izohlar",
    "emoji": "💬",
    "description": "Yaxshi va yomon izohlar: kod NIMA qilishini tushuntiruvchi izohlar o'rniga funksiyalar va o'z-o'zini hujjatlovchi kod; arxitektura, JSDoc bilan hujjatlash va «nega aynan shunday?» izohlari.",
}

LESSONS = [
    {
        "id": "43.1",
        "title": "Izohlar",
        "body": [
            ('h', 'Yomon izohlar'),
            ('p', "Izohlar `//` (bir qatorli) va `/* ... */` (ko'p qatorli) bo'ladी. Yangi boshlovchilar ularni **kod NIMA qiladी** ni tushuntirishga ishlatishga moyil. Lekin yaxshi kodda bunday «tushuntiruvchi» izohlar **minimal** bo'lsin — kod izohsiz ham tushunarli bo'lsin. Yaxshi qoida: «Agar kod izoh talab qiladigan darajada chalkash bo'lsa, uni **qayta yozish** kerakdir?»"),
            ("code", {
                "code": '''// Yomon: nomlar hech narsa demaydi, izoh kerak
let a = 7, b = 3;
let c = Math.floor(a / b);   // a ni b ga bo'lamiz
console.log(c);

// Yaxshi: nomlar o'zi tushuntiradi, izoh shart emas
let apples = 7, kids = 3;
let applesPerKid = Math.floor(apples / kids);
console.log(applesPerKid);''',
                "out": '''2
2''',
            }),

            ('h', "Retsept: o'z-o'zini hujjatlovchi kod"),
            ('p', "Kodning bir qismini **funksiya** bilan almashtirsak, funksiyaning o'zi izohga aylanadi — bunday kod **o'z-o'zini hujjatlovchi** deyiladi. `if (!isPrime(i)) continue;` qatoriga «i tub sonmi?» izohi kerak emas — nomning o'zi aytib turibdी."),
            ("code", {
                "code": '''function showPrimes(n) {
  for (let i = 2; i < n; i++) {
    if (!isPrime(i)) continue;   // izohsiz ham tushunarli
    console.log(i);
  }
}
function isPrime(n) {
  for (let i = 2; i < n; i++) {
    if (n % i == 0) return false;
  }
  return true;
}
showPrimes(10);''',
                "out": '''2
3
5
7''',
            }),

            ('h', 'Yaxshi izohlar: arxitektura va JSDoc'),
            ('p', "Qanday izoh **yaxshi**? (1) **Arxitektura** — komponentlar qanday o'zaro ishlashi, «qush parvozi balandligidan» ko'rinish (UML diagrammalar ham). (2) **Funksiya hujjati** — maxsus **JSDoc** sintaksisi: ishlatilishi, parametrlar (`@param`), qaytaradigan qiymat (`@return`). Bunday izoh funksiyani koddan qaramasdan to'g'ri ishlatish imkonini beradī."),
            ("code", {
                "code": '''/**
 * x ni n-darajaga ko'tarilgan qiymatini qaytaradi.
 * @param {number} x Darajaga ko'tariladigan son.
 * @param {number} n Daraja, natural son.
 * @return {number} x ning n-darajasi.
 */
function pow(x, n) {
  let result = 1;
  for (let i = 0; i < n; i++) result *= x;
  return result;
}
console.log(pow(2, 8));   // 256''',
                "out": "256",
            }),

            ('h', 'Nega aynan shunday yechilgan?'),
            ('p', "Yozilgan narsa muhim, lekin **yozilmagan** narsa — **nega** vazifa shu usulda yechilgan — ba'zan muhimroq. Agar bir nechta yechim bo'lsa, nega shunisini tanladingiz? Nozik, noaniq joylarni ham izohlang — bu kelajakda (yoki hamkasbingizga) behuda qayta yozishning oldini oladī."),
            ("code", {
                "code": '''function getDiscountPrice(price) {
  // Yaxlitlashdan OLDIN hisoblaymiz: aks holda kasr xatolari tufayli
  // ba'zi narxlar bir so'mga farq qilardi (buxgalteriya bilan kelishilgan).
  let discounted = price * 0.85;
  return Math.round(discounted);
}
console.log(getDiscountPrice(9999));''',
                "out": "8499",
            }),

            ('summary', [
                "**Qoching**: kod NIMA qiladी ni tushuntiruvchi izohlar — o'rniga **o'z-o'zini hujjatlovchi** kod.",
                "Chalkash kod izoh emas, **qayta yozish** (funksiyalar) talab qiladī.",
                "**Izohlang**: arxitektura, funksiya hujjati (**JSDoc**: `@param`, `@return`).",
                "**Izohlang**: «nega aynan shunday?», noaniq va nozik joylar.",
                "JSDoc izohlaridan HTML hujjat ham generatsiya qilish mumkin.",
            ]),
        ],
        "exercises": [
            ("Kod NIMA qiladī ni tushuntiruvchi izoh — yaxshimi yoki yomon?", ['yomon']),
            ("Funksiya o'zi izohga aylangan kod — ... ? (ibora)", ["o'z-o'zini hujjatlovchi", 'oz-ozini hujjatlovchi', 'self-documenting']),
            ("Funksiyani hujjatlash sintaksisi nomi?", ['JSDoc', 'jsdoc']),
            ("JSDoc'da parametrni belgilaydिgan teg?", ['@param']),
            ("JSDoc'da qaytaradिgan qiymat tegi?", ['@return', '@returns']),
        ],
        "quiz": [
            ("Qanday izoh yomon?", ['Kod NIMA qiladī ni tushuntiruvchی', 'Arxitekturani tushuntiruvchi', 'JSDoc', '«nega?» izohi'], "Takrorlaydी."),
            ("Chalkash kod nimani talab qiladī?", ['Qayta yozishni (funksiyalar)', 'Ko\'proq izoh', 'O\'chirishni', 'Hech narsa'], "Refaktoring."),
            ("«O'z-o'zini hujjatlovchi» kod nima?", ['Funksiyalar o\'zi nima qilishini aytadী', 'Izohsiz kod', 'JSDoc\'li kod', 'Qisqa kod'], "Yaxshi nomlar."),
            ("JSDoc nima uchun?", ['Funksiyani hujjatlash', 'Kod bajarish', 'Xato topish', 'Sahifa yaratish'], "Hujjat."),
            ("`@param` nimani bildiradī?", ['Funksiya parametrini', 'Qaytaradigan qiymatni', 'Nomni', 'Xatoni'], "Parametr."),
            ("Qaysi izoh yaxshi?", ['«nega aynan shunday yechilgan?»', '«i ni 1 ga oshiramiz»', '«sikl»', '«o\'zgaruvchi»'], "Sababni."),
            ("Arxitektura izohi nima beradī?", ['«Qush parvozi» ko\'rinishni', 'Qator-qator tushuntirish', 'Xato', 'Hech narsa'], "Yuqori daraja."),
            ("JSDoc izohlaridan nima generatsiya qilinadi?", ['HTML hujjat', 'Kod', 'Test', 'Sahifa'], "Hujjat."),
        ],
    },
]

HOMEWORK = [
    "1) `a`, `b`, `c` nomli kodni ma'noli nomlar bilan qayta yozib, izohlarni olib tashlang.",
    "2) Bir funksiyaga JSDoc izohi (`@param`, `@return`) yozing.",
    "3) Kodingizda «nega aynan shunday?» tipidagi bitta foydali izoh qo'shing.",
]

EXTRA = [
    ("`// i ni 1 ga oshiramiz` izohi?", ['Yomon — kod o\'zi aytib turibdी', 'Yaxshi', 'JSDoc', 'Arxitektura'], "Takror."),
    ("Yaxshi nom izoh o'rnini bosadimi?", ['Ha — o\'z-o\'zini hujjatlovchi', "Yo'q", 'Faqat JSDocda', 'Faqat funksiyada'], "Nomlar."),
    ("JSDoc `@return` nimani bildiradी?", ['Qaytaradigan qiymatني', 'Parametrni', 'Nomni', 'Xatoni'], "Natija."),
    ("«Nega shunday?» izohi qaysi turda?", ['Yaxshi izoh', 'Yomon izoh', 'Ortiqcha', 'JSDoc'], "Sababni."),
    ("Chalkash kodni nima qilsak yaxshi?", ['Funksiyalarga bo\'lib qayta yozamiz', 'Izoh qo\'shamiz', 'Qoldiramiz', 'O\'chiramiz'], "Refaktoring."),
]
