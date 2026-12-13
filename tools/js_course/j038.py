"""38-mavzu: Function Expression (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 38,
    "group": "Fundamental",
    "title": "Function Expression",
    "emoji": "🧩",
    "description": "Funksiya — bu qiymat: Function Expression sintaksisi, funksiyani nusxalash, callback'lar, Function Declaration bilan farqlari (hoisting va blokli ko'rinish sohasi) va qaysi birini qachon tanlash.",
}

LESSONS = [
    {
        "id": "38.1",
        "title": "Function Expression",
        "body": [
            ('h', 'Funksiya — bu qiymat'),
            ('p', "JavaScript'da funksiya — sehrli tuzilma emas, balki alohida turdagi **qiymat**. Hozirgacha ishlatgan sintaksis — **Function Declaration** (alohida `function…` instruksiyasi). Yana bir yo'l — **Function Expression**: funksiya ifoda ichida (masalan `=` ning o'ng tomonida) yaratiladi; unda nom bo'lmasligi mumkin."),
            ("code", {
                "code": '''// Function Declaration
function sayHi() {
  return "Salom";
}

// Function Expression - funksiya ifoda ichida yaratiladi
let sayHi2 = function() {
  return "Salom (expression)";
};

console.log(sayHi(), sayHi2());
console.log(typeof sayHi);   // "function" - funksiya ham qiymat''',
                "out": '''Salom Salom (expression)
function''',
            }),

            ('h', 'Funksiyani nusxalash'),
            ('p', "Funksiya qiymat bo'lgani uchun uni boshqa o'zgaruvchiga **nusxalash** mumkin — **qavssiz**! `func = sayHi` — funksiyaning o'zini nusxalaydي; `func = sayHi()` esa **chaqiruv natijasini** yozardী."),
            ("code", {
                "code": '''function sayHi() {
  return "Salom";
}

let func = sayHi;      // nusxalaymiz - qavslarsiz!
console.log(func());   // Salom - nusxa chaqirildi
console.log(sayHi());  // Salom - asli ham ishlaydi

let result = sayHi();  // qavs bilan - CHAQIRUV natijasi
console.log(result);   // Salom''',
                "out": '''Salom
Salom
Salom''',
            }),
            ('tip', "Function Expression oxiriga **`;`** qo'yiladि, chunki u `let sayHi = ...;` **tayinlash ifodasi** ichida; Function Declaration'ga esa `;` shart emas."),

            ('h', "Callback'lar va anonim funksiyalar"),
            ('p', "Funksiyani boshqa funksiyaga **argument** sifatida uzatish mumkin — bunday funksiyalar **callback** deyiladi (kerak bo'lganda «qayta chaqiriladi»). Ko'pincha ularni to'g'ridan-to'g'ri chaqiruv ichida, nomsiz — **anonim** funksiya sifatida yozishadi."),
            ("code", {
                "code": '''function ask(answer, yes, no) {
  if (answer) yes();
  else no();
}

ask(true,
  () => console.log("Siz rozi bo'ldingiz."),   // callback (anonim)
  () => console.log("Bekor qilindi.")
);''',
                "out": "Siz rozi bo'ldingiz.",
            }),

            ('h', 'Farqi: qachon yaratiladi (hoisting)'),
            ('p', "**Function Declaration** kod bloki bajarilishidan **oldin** yaratiladi (dvigatel tayyorgarlik bosqichida hammasini topadi) — shuning uchun uni **e'londan oldin** chaqirish mumkin."),
            ("code", {
                "code": '''sayHi("Vasya");   // e'londan OLDIN chaqirildi - ishlaydi!

function sayHi(name) {
  console.log("Salom, " + name);
}''',
                "out": "Salom, Vasya",
            }),
            ('p', "**Function Expression** esa bajarish unga **yetib kelganda** yaratiladi — undan oldin ishlatib bo'lmaydi:"),
            ("code", {
                "run": False,
                "code": '''sayHi("Vasya");   // xato!

let sayHi = function(name) {
  console.log("Salom, " + name);
};''',
                "out": "❌ ReferenceError: Cannot access 'sayHi' before initialization",
            }),
            ('warn', "**Blokli ko'rinish sohasi:** qat'iy rejimda `{}` blok ichida e'lon qilingan Function Declaration **faqat shu blok ichida** ko'rinadi. Shartga qarab funksiyani e'lon qilib, keyin tashqarida ishlatish kerak bo'lsa — Function Expression ni blokdan tashqarida e'lon qilingan o'zgaruvchiga tayinlang."),

            ('summary', [
                "Funksiya — **qiymat**: tayinlash, nusxalash, argument sifatida berish mumkin.",
                "Alohida instruksiya — **Function Declaration**; ifoda ichida — **Function Expression**.",
                "Nusxalashda **qavs qo'ymang** (`func = sayHi`, `func = sayHi()` emas).",
                "Declaration — blokdan **oldin** yaratiladi (e'londan oldin chaqirsa bo'ladi); Expression — **yetganda**.",
                "Odatda Declaration afzal; shartli e'lon kerak bo'lsa — Expression.",
            ]),
        ],
        "exercises": [
            ("Ifoda ichida yaratilgan funksiya — ... ? (ikki so'z)", ['Function Expression', 'function expression']),
            ("Funksiyani boshqa funksiyaga argument sifatida uzatsak, u — ... ?", ['callback']),
            ("Nomsiz funksiya — ... ?", ['anonim', 'anonim funksiya']),
            ("`func = sayHi` da qavs qo'yiladimi? (ha/yo'q)", ["yo'q", 'yoq']),
            ("Qaysi funksiyani e'londan oldin chaqirsa bo'ladi? (Declaration/Expression)", ['Declaration', 'Function Declaration']),
        ],
        "quiz": [
            ("JavaScript'da funksiya nima?", ['Alohida turdagi qiymat', 'Sehrli tuzilma', 'Faqat nom', 'Obyekt emas'], "Qiymat."),
            ("Function Expression qayerda yaratiladi?", ['Ifoda ichida (= o\'ng tomonida)', 'Alohida instruksiya sifatida', 'Faqat global', 'Blokda doim'], "Ifodada."),
            ("`func = sayHi` nima qiladि?", ['Funksiyaning o\'zini nusxalaydي', 'Chaqiruv natijasini yozadी', 'Xato', 'undefined'], "Qavssiz."),
            ("`func = sayHi()` nima qiladি?", ['Chaqiruv natijasini yozadी', 'Funksiyaning o\'zini', 'Xato', 'Nusxalaydي'], "Qavs bilan."),
            ("Callback nima?", ['Argument sifatida berilgan funksiya', 'Global o\'zgaruvchi', 'Nom', 'Obyekt'], "Qayta chaqiriladي."),
            ("Function Declaration qachon yaratiladi?", ['Blok bajarilishidan oldin', 'Yetib kelganda', 'Hech qachon', 'Chaqirilganda'], "Hoisting."),
            ("Function Expression ni e'londan oldin chaqirsa?", ['ReferenceError', 'Ishlaydी', 'undefined', 'null'], "Yetganda yaratiladi."),
            ("Odatda qaysini afzal ko'ramiz?", ['Function Declaration', 'Function Expression', 'Farqi yo\'q', 'Hech birini'], "Erkinlik beradi."),
        ],
    },
]

HOMEWORK = [
    "1) Bir funksiyani Declaration, boshqasini Expression bilan yozib, ikkalasini chaqiring.",
    "2) Funksiyani boshqa o'zgaruvchiga nusxalab, ikki nomdan ham chaqiring.",
    "3) Callback qabul qiladिgan `repeat(fn, n)` yozib, unga anonim funksiya bering.",
]

EXTRA = [
    ("`typeof (function(){})` natijasi?", ['function', 'object', 'undefined', 'string'], "Funksiya."),
    ("Function Expression oxiriga `;`?", ['Qo\'yiladi (tayinlash ifodasi)', 'Hech qachon', 'Faqat strictda', 'Xato'], "Tayinlash."),
    ("Anonim funksiya nima?", ['Nomsiz funksiya', 'Global', 'Callback faqat', 'Declaration'], "Nomsiz."),
    ("Declaration e'londan oldin chaqirsa?", ['Ishlaydي (hoisting)', 'ReferenceError', 'undefined', 'Xato'], "Oldin yaratiladi."),
    ("Blokdagi Declaration (strict) qayerda ko'rinadi?", ['Faqat shu blok ichida', 'Hamma joyda', 'Global', 'Keyingi blokda'], "Blokli."),
]
