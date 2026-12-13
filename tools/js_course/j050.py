"""50-mavzu: Eskirgan "var" kalit so'zi (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 50,
    "group": "Chuqur",
    "title": "Eskirgan «var» kalit so'zi",
    "emoji": "🦖",
    "description": "Eski skriptlarni tushunish uchun: var ning let/const dan farqlari — blokli ko'rinish sohasi yo'qligi, qayta e'lon qilish, hoisting (e'lonning funksiya boshiga «ko'tarilishi») va blokli sohani taqlid qilish uchun o'ylab topilgan IIFE.",
}

LESSONS = [
    {
        "id": "50.1",
        "title": "Eskirgan «var» kalit so'zi",
        "body": [
            ('warn', "Bu mavzu **eski skriptlarni tushunish** uchun. Zamonaviy kodni biz bunday yozmaymiz — `let`/`const` ishlatamิz."),

            ('h', "«var» uchun blokli ko'rinish sohasi yo'q"),
            ('p', "`var` o'zgaruvchilari ko'rinish sohasi yo **funksiya** bilan, yo (global bo'lsa) **skript** bilan cheklanadi — ular `if`, `for` kabi **bloklardan tashqarida ham** mavjud. `let` esa faqat blok ichida. Buning sababı — JavaScript boshlang'ich davrida kod bloklarining lug'aviy muhitı bo'lmagan."),
            ("code", {
                "code": '''if (true) {
  var test = true;
}
console.log(test);   // true - var blokdan chiqadi

function sayHi() {
  if (true) { var phrase = "Salom"; }
  console.log(phrase);   // Salom - funksiya ichida lokal
}
sayHi();''',
                "out": '''true
Salom''',
            }),

            ('h', "«var» qayta e'lon qilishga ruxsat beradi"),
            ('p', "`let` ni ikki marta e'lon qilsa → `SyntaxError`. `var` bilan esa o'zgaruvchıni **istalgancha qayta e'lon** qilish mumkin — takroriy `var` e'tiborsiz qoldiriladi (qiymat berilsa — yangilanadi)."),
            ("code", {
                "code": '''var user = "Pyotr";
var user;              // e'tiborsiz - xato yo'q
console.log(user);     // Pyotr
var user = "Ivan";     // qiymat bilan - yangilanadi
console.log(user);     // Ivan''',
                "out": '''Pyotr
Ivan''',
            }),

            ('h', 'Hoisting: e\'lonlar ko\'tariladi, tayinlashlar — yo\'q'),
            ('p', "`var` o'zgaruvchı e'lonları funksiya (yoki skript) bajarilishi **boshida** qayta ishlanadi — qaysı qatorda yozilganidan qat'i nazar «eng yuqoriga **ko'tariladi**» (**hoisting**). Lekin **qiymat tayinlash** — o'z qatorida. Shu sabab e'lon qatorigacha o'zgaruvchı `undefined` bo'ladi (xato emas)."),
            ("code", {
                "code": '''function sayHi() {
  console.log(phrase);   // undefined - e'lon ko'tarilgan, qiymat hali yo'q
  var phrase = "Salom";
  console.log(phrase);   // Salom
}
sayHi();''',
                "out": '''undefined
Salom''',
            }),

            ('h', 'IIFE (darhol chaqiriladigan funksiya)'),
            ('p', "`var` ning blokli sohası bo'lmagani uchun o'tmishda **IIFE** (Immediately-Invoked Function Expression) o'ylab topilgan — Function Expression yaratib, **darhol chaqirib**, o'z lokal o'zgaruvchilarini oladi. Qavslar JS'ga bu **ifoda** (Function Expression) ekanini bildiradi. **Bugun kerak emas** — blok + `let` yetadি."),
            ("code", {
                "code": '''(function() {
  var message = "Salom";
  console.log(message);   // Salom
})();
console.log(typeof message);   // undefined - tashqarida yo'q''',
                "out": '''Salom
undefined''',
            }),

            ('h', "«var» va yopilishlar: klassik muammo"),
            ('p', "Sikl ichida `var` bitta **umumiy** o'zgaruvchı bo'lgani uchun, siklda yaratilgan funksiyalar hammasi **oxirgi** qiymatni ko'radi (3 3 3). `let` esa **har iteratsiyada yangisini** yaratadı (0 1 2) — shuning uchun `let` afzal:"),
            ("code", {
                "code": '''var fs = [];
for (var i = 0; i < 3; i++) fs.push(() => i);
console.log("var:", fs[0](), fs[1](), fs[2]());   // 3 3 3

let gs = [];
for (let j = 0; j < 3; j++) gs.push(() => j);
console.log("let:", gs[0](), gs[1](), gs[2]());   // 0 1 2''',
                "out": '''var: 3 3 3
let: 0 1 2''',
            }),

            ('summary', [
                "`var` da **blokli** ko'rinish yo'q — kamida **funksiya** bilan cheklanadi.",
                "`var` ni **qayta e'lon** qilish mumkin (takror e'tiborsiz).",
                "**Hoisting**: `var` e'lonı boshga ko'tariladi, tayinlash — o'z qatorida (oldidan `undefined`).",
                "**IIFE** — `var` davrining blok-soha taqlidı; bugun `let` + blok yetadı.",
                "Sikl + `var` → yopilishlar **oxirgi** qiymatní ko'radı; **`let` afzal**.",
            ]),
        ],
        "exercises": [
            ("`var` da blokli ko'rinish sohası bormı? (ha/yo'q)", ["yo'q", 'yoq']),
            ("`var` kamida qaysı doira bilan cheklanadi?", ['funksiya', 'funksiya tanasi']),
            ("E'lonning boshga ko'tarilishi — ... ?", ['hoisting', 'ko`tarilish']),
            ("Darhol chaqiriladıgan funksional ifoda qisqartmasi?", ['IIFE', 'iife']),
            ("Zamonaviy kodda `var` o'rniga nima ishlatamız?", ['let/const', 'let', 'let va const']),
        ],
        "quiz": [
            ("`if (true) { var x = 1; }` dan keyin `x`?", ['1 - blokdan chiqadı', 'ReferenceError', 'undefined', 'null'], "Blokni e'tiborsiz."),
            ("`var` ni ikki marta e'lon qilsa?", ['Ishlaydı (takror e\'tiborsiz)', 'SyntaxError', 'undefined', 'null'], "Ruxsat."),
            ("`let` ni ikki marta e'lon qilsa?", ['SyntaxError', 'Ishlaydı', 'undefined', 'null'], "Taqiqlangan."),
            ("Hoisting nimani ko'taradı?", ['E\'lonni (tayinlashni emas)', 'Qiymatni', 'Butun qatorni', 'Hech narsa'], "Faqat e'lon."),
            ("`var` e'londan oldın murojaat?", ['undefined', 'ReferenceError', 'Xato', 'null'], "Ko'tarilgan."),
            ("IIFE nima uchun o'ylab topilgan?", ['Blokli sohaنı taqlid qilish', 'Tezlik', 'Qisqalik', 'Xato'], "var davrı."),
            ("Sikl + `var` da yopilishlar nimani ko'radı?", ['Oxirgi qiymatni (3 3 3)', 'Har xil (0 1 2)', 'undefined', 'Xato'], "Umumiy."),
            ("Sikl + `let` da?", ['Har iteratsiyada o\'z qiymatı (0 1 2)', 'Oxirgi (3 3 3)', 'undefined', 'Xato'], "Yangi j."),
        ],
    },
]

HOMEWORK = [
    "1) Bitta kodni `var` va `let` bilan yozıb, blokdan tashqarida ko'rinishini solishtiring.",
    "2) `var` hoisting'ini ko'rsatuvchı misol yozing (e'londan oldın `undefined`).",
    "3) IIFE yozıb, uning ichidagi o'zgaruvchı tashqarida yo'qligini ko'rsating.",
]

EXTRA = [
    ("`var` ning ko'rinish sohası?", ['Funksiya yoki skript', 'Blok', 'Qator', 'Global doim'], "Blok emas."),
    ("`var` takroriy e'lonı?", ['E\'tiborsiz qoldiriladi', 'SyntaxError', 'undefined', 'Xato'], "Ruxsat."),
    ("Hoisting'da tayinlash qayerda bajariladi?", ['O\'z qatorida', 'Boshida', 'Oxirida', 'Hech qachon'], "Ko'tarilmaydi."),
    ("IIFE ni bugun ishlatamizmi?", ["Yo'q - let + blok yetadı", 'Ha, doim', 'Majburiy', 'Faqat var bilan'], "Eskirgan."),
    ("Nega `let` siklda afzal?", ['Har iteratsiyada yangi o\'zgaruvchı', 'Tezroq', 'Qisqa', 'Eski'], "Yopilish to'g'rı."),
]
