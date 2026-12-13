"""37-mavzu: Funksiyalar (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 37,
    "group": "Fundamental",
    "title": "Funksiyalar",
    "emoji": "⚙️",
    "description": "Kodni takrorlamaslik uchun funksiyalar: e'lon qilish, lokal va tashqi o'zgaruvchilar, parametrlar va argumentlar, standart qiymatlar, return va funksiyalarga nom berish.",
}

LESSONS = [
    {
        "id": "37.1",
        "title": "Funksiyalar",
        "body": [
            ('h', "Funksiya e'lon qilish"),
            ('p', "**Funksiya** — dasturning asosiy «qurilish bloki»; bir xil kodni ko'p joyda takrorlamaslik uchun. E'lon: `function` kalit so'zi, nom, qavs ichida **parametrlar**, so'ng `{}` ichida **tana**. Nomi bilan **chaqiriladi**: `showMessage()` — tana bajariladi."),
            ("code", {
                "code": '''function showMessage() {
  console.log('Hammaga salom!');
}

showMessage();
showMessage();   // kod bitta joyda, xabar ikki marta''',
                "out": '''Hammaga salom!
Hammaga salom!''',
            }),

            ('h', "Lokal va tashqi o'zgaruvchilar"),
            ('p', "Funksiya ichida e'lon qilingan o'zgaruvchilar — **lokal**: faqat shu funksiya ichida ko'rinadi, tana tugagach yo'qoladi. Funksiya **tashqi** (global) o'zgaruvchilarga murojaat qila oladي va ularni o'zgartiradी ham. Funksiya ichida **bir xil nomli** o'zgaruvchi e'lon qilinsa, u tashqisini **yopadi** (shadowing)."),
            ("code", {
                "run": False,
                "code": '''function showMessage() {
  let message = "Salom";   // lokal o'zgaruvchi
  console.log(message);
}
showMessage();             // Salom
console.log(message);      // funksiyadan tashqarida - ko'rinmaydi''',
                "out": '''Salom
❌ ReferenceError: message is not defined''',
            }),
            ("code", {
                "code": '''let userName = 'Vasya';

function showMessage() {
  userName = "Petya";    // tashqi o'zgaruvchini o'zgartiradi
}
showMessage();
console.log(userName);   // Petya''',
                "out": "Petya",
            }),

            ('h', 'Parametrlar va argumentlar'),
            ('p', "**Parametrlar** — funksiya e'lonida qavs ichidagi o'zgaruvchilar. **Argumentlar** — chaqiruvda beriladigan qiymatlar. Berilgan qiymatlar parametrlarga **nusxalanadi** (lokal o'zgaruvchiga aylanadi) — funksiya ichida parametrni o'zgartirsa, tashqidagi asl qiymat **o'zgarmaydi**."),
            ("code", {
                "code": '''function showMessage(from, text) {
  from = '*' + from + '*';   // lokal nusxani o'zgartiradi
  console.log(from + ': ' + text);
}

let from = "Anya";
showMessage(from, "Salom");   // *Anya*: Salom
console.log(from);            // Anya - o'zgarmadi''',
                "out": '''*Anya*: Salom
Anya''',
            }),

            ('h', 'Standart qiymatlar'),
            ('p', "Argument berilmasa, parametr qiymati `undefined` bo'ladि. **Standart qiymat** `=` bilan beriladi: argument yo'q bo'lganda u hisoblanadi. Eski usullar: `||` (bo'sh satrni ham «yo'q» deb biladी) yoki zamonaviy `??` (`0` va `\"\"` ni **normal** qiymat deb saqlaydী)."),
            ("code", {
                "code": '''function showMessage(from, text = "matn qo'shilmagan") {
  console.log(from + ": " + text);
}
showMessage("Anya");            // Anya: matn qo'shilmagan
showMessage("Anya", "Salom");   // Anya: Salom

function showCount(count) {
  console.log(count ?? "noma'lum");   // 0 saqlanadi
}
showCount(0);      // 0
showCount();       // noma'lum''',
                "out": '''Anya: matn qo'shilmagan
Anya: Salom
0
noma'lum''',
            }),

            ('h', 'Qiymat qaytarish — return'),
            ('p', "**`return`** funksiyani to'xtatib, qiymatni chaqirgan kodga qaytaradي. Tananing istalgan joyida bo'lishi mumkin; bir nechta `return` ham. **Qiymatsiz `return`** (yoki `return` umuman yo'q) — funksiya `undefined` qaytaradি."),
            ("code", {
                "code": '''function sum(a, b) {
  return a + b;
}
console.log(sum(1, 2));   // 3

function checkAge(age) {
  if (age >= 18) return true;
  return false;
}
console.log(checkAge(20));   // true
console.log(checkAge(12));   // false''',
                "out": '''3
true
false''',
            }),
            ('warn', "`return` bilan qiymat orasida **qator ko'chirmang**: JavaScript `return` dan keyin avtomatik `;` qo'yadi (ASI), natija bo'sh `return` — `undefined`. Uzun ifodani `return` bilan bir qatorda boshlang yoki ochuvchi qavs qo'ying."),
            ("code", {
                "run": False,
                "code": '''function bad() {
  return
    (1 + 2 + 3);   // return dan keyin ; qo'yiladi!
}
console.log(bad());   // undefined

function good() {
  return (
    1 + 2 + 3
  );
}
console.log(good());  // 6''',
                "out": '''undefined
6''',
            }),

            ('h', 'Funksiyaga nom tanlash'),
            ('p', "Funksiya — **amal**, shuning uchun nomi odatda **fe'l**. Keng tarqalgan prefikslar: `show…` (ko'rsatadi), `get…` (qiymat qaytaradी), `calc…` (hisoblaydី), `create…` (yaratadি), `check…` (tekshirib boolean qaytaradি). **«Bitta funksiya — bitta amal»**: funksiya faqat nomidagi ishni bajarsin."),
            ("code", {
                "code": '''function getAge(birthYear) { return 2026 - birthYear; }
function calcSum(a, b) { return a + b; }
function checkPermission(age) { return age >= 18; }

console.log(getAge(2000));            // 26
console.log(calcSum(2, 3));           // 5
console.log(checkPermission(16));     // false''',
                "out": '''26
5
false''',
            }),

            ('summary', [
                "`function nom(parametrlar) { tana }` — e'lon; `nom()` — chaqiruv.",
                "Lokal o'zgaruvchilar faqat funksiya ichida; tashqilarga kirish mumkin, lekin tashqidan lokalga — yo'q.",
                "Argumentlar parametrlarga **nusxalanadi** (qiymat bo'yicha).",
                "Standart qiymat `=` bilan; `??` — `0`/`\"\"` ni saqlaydी.",
                "`return` qiymat qaytaradi (yo'q bo'lsa — `undefined`); nom — fe'l, bitta amal.",
            ]),
        ],
        "exercises": [
            ("Funksiya e'loni qaysي kalit so'z bilan boshlanadი?", ['function']),
            ("Funksiya e'lonidagi qavs ichidagi o'zgaruvchilar — ... ?", ['parametr', 'parametrlar']),
            ("Chaqiruvda beriladigan qiymatlar — ... ?", ['argument', 'argumentlar']),
            ("Qiymat qaytaradigan kalit so'z?", ['return']),
            ("Qiymat qaytarmagan funksiya natijasi?", ['undefined']),
        ],
        "quiz": [
            ("Funksiya e'loni qanday boshlanadi?", ['function kalit so\'zi bilan', 'func', 'def', 'let'], "function."),
            ("Lokal o'zgaruvchi qayerda ko'rinadi?", ['Faqat funksiya ichida', 'Hamma joyda', 'Faqat tashqarida', 'Global'], "Lokal."),
            ("Argument parametrga qanday uzatiladi?", ['Nusxalanadi (qiymat bo\'yicha)', 'Havola bo\'yicha', 'O\'zgartirilmaydi', 'Uzatilmaydi'], "Nusxa."),
            ("Funksiya ichida parametr o'zgartirilsa, tashqidagi qiymat?", ["O'zgarmaydi", 'O\'zgaradी', 'Xato', 'undefined'], "Nusxa."),
            ("Standart qiymat qanday beriladि?", ['Parametr = qiymat', 'Parametr : qiymat', 'default qiymat', 'Mumkin emas'], "= bilan."),
            ("`return` dan keyin qator ko'chirsa?", ['ASI ; qo\'yadi - undefined', 'Ishlaydी', 'Xato', 'Keyingi qatorni oladい'], "ASI."),
            ("Funksiya nomi odatda qanday so'z?", ["Fe'l", 'Ot', 'Sifat', 'Son'], "Amal."),
            ("`check…` prefiksli funksiya odatda?", ['Tekshirib boolean qaytaradి', 'Yaratadი', 'Ko\'rsatadი', 'Hisoblaydي'], "check."),
        ],
    },
]

HOMEWORK = [
    "1) Ikki sonni qo'shib qaytaradिgan `calcSum(a, b)` funksiyasini yozing.",
    "2) `text = \"yo'q\"` standart qiymatli funksiya yozib, argumentli va argumentsiz chaqiring.",
    "3) `checkAge(age)` — 18 dan katta bo'lsa `true` qaytaradिgan funksiya yozing.",
]

EXTRA = [
    ("Funksiyani qanday chaqiramiz?", ['nom()', 'call nom', 'run nom', 'nom.go()'], "Qavs bilan."),
    ("Tashqi koddan lokal o'zgaruvchiga kirish?", ['Mumkin emas', 'Mumkin', 'Faqat strictda', 'Faqat global'], "Yo'q."),
    ("`sum(1,2)` da 1 va 2 — ... ?", ['argumentlar', 'parametrlar', 'lokallar', 'global'], "Argument."),
    ("`return;` (qiymatsiz) nima qaytaradi?", ['undefined', 'null', '0', '""'], "undefined."),
    ("`get…` prefiksi odatda?", ['Qiymat qaytaradी', 'Ko\'rsatadი', 'O\'chiradი', 'Tekshiradي'], "get."),
]
