"""32-mavzu: Shartli tarmoqlanish: if, '?' (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 32,
    "group": "Fundamental",
    "title": "Shartli tarmoqlanish: if, '?'",
    "emoji": "🔀",
    "description": "Shartga qarab turli amallar: if instruksiyasi, truthy/falsy, else va else if bloklari, shartli (ternar) operator ? va bir nechta ?.",
}

LESSONS = [
    {
        "id": "32.1",
        "title": "Shartli tarmoqlanish: if, '?'",
        "body": [
            ('h', "«if» instruksiyasi"),
            ('p', "Shartga qarab turli amal bajarish uchun **`if`** instruksiyasi va **shartli operator `?`** ishlatiladi. `if(...)` qavs ichidagi shartni hisoblab, natija **`true`** bo'lsa kod blokini bajaradi. Bir nechta instruksiya bo'lsa, ularni **figurali qavslar `{}`** ga oling. (Hatto bitta buyruq bo'lsa ham `{}` ishlatish — o'qish uchun tavsiya etiladi.)"),
            ("code", {
                "code": '''let year = 2015;

if (year == 2015) console.log("To'g'ri!");

if (year == 2015) {
  console.log("To'g'ri!");
  console.log("Siz juda aqllisiz!");
}''',
                "out": '''To'g'ri!
To'g'ri!
Siz juda aqllisiz!''',
            }),
            ('tip', "Amalda shart ko'pincha `prompt` dan olgan qiymat bilan tekshiriladi, masalan `let year = prompt('Qaysi yili?')`. Bu yerda natija aniq bo'lsin deb qiymatni to'g'ridan-to'g'ri berdik."),

            ('h', 'truthy / falsy'),
            ('p', "`if (...)` ifodani **mantiqiy turga** aylantiradi. **falsy** (yolg'on) qiymatlar: `0`, bo'sh satr `\"\"`, `null`, `undefined`, `NaN` — ular blokni ishga tushirmaydi. Qolgan hamma qiymat — **truthy** (rost). Shuning uchun `if (0)` hech qachon, `if (1)` esa doim bajariladi."),
            ("code", {
                "code": '''if (0) console.log("chiqmaydi");        // 0 - falsy
if (1) console.log("doim chiqadi");      // 1 - truthy
if ("") console.log("bo'sh - chiqmaydi"); // "" - falsy
if ("salom") console.log("bo'sh emas - chiqadi");''',
                "out": '''doim chiqadi
bo'sh emas - chiqadi''',
            }),

            ('h', "«else» va «else if»"),
            ('p', "`if` ning ixtiyoriy **`else`** bloki shart **yolg'on** bo'lganda bajariladi. Bir nechta variantni tekshirish uchun **`else if`** ishlatiladi: shartlar yuqoridan pastga tekshiriladi, birinchi `true` topilganda to'xtaydi."),
            ("code", {
                "code": '''let year = 2017;

if (year < 2015) {
  console.log("Bu juda erta...");
} else if (year > 2015) {
  console.log("Bu biroz kech");
} else {
  console.log("To'g'ri!");
}''',
                "out": "Bu biroz kech",
            }),

            ('h', "Shartli operator «?»"),
            ('p', "O'zgaruvchiga shartga qarab qiymat berish uchun **shartli (ternar) operator** qisqaroq: `let result = shart ? qiymat1 : qiymat2;`. Avval `shart` hisoblanadi: rost bo'lsa `qiymat1`, aks holda `qiymat2` qaytariladi. «Ternar» deyiladi — uchta argumenti bor (yagona bunday operator)."),
            ("code", {
                "code": '''let age = 20;

let accessAllowed = (age > 18) ? true : false;
console.log(accessAllowed);   // true

// aslida bu yerda ? kerak ham emas - taqqoslash o'zi true/false beradi:
let simpler = age > 18;
console.log(simpler);         // true''',
                "out": '''true
true''',
            }),

            ('h', "Bir nechta «?»"),
            ('p', "`?` lar ketma-ketligi bir nechta shartga bog'liq qiymat qaytaradi — bu oddiy ketma-ket tekshiruv (`if..else if` ga teng):"),
            ("code", {
                "code": '''let age = 18;

let message = (age < 3)   ? 'Salom, chaqaloq!' :
              (age < 18)  ? 'Salom!' :
              (age < 100) ? 'Assalomu alaykum!' :
                            'Qanday gayrioddiy yosh!';

console.log(message);   // Assalomu alaykum! (18 < 100)''',
                "out": "Assalomu alaykum!",
            }),
            ('warn', "`?` ni **`if` o'rniga** (natijani ishlatmay, turli kod bajarish uchun) ishlatish **tavsiya etilmaydi** — qisqaroq bo'lsa ham yomonroq o'qiladi. `?` ning maqsadi — shartga qarab **qiymat qaytarish**; turli tarmoq kerak bo'lsa `if` ishlating."),

            ('summary', [
                "`if (shart)` — shart **truthy** bo'lsa blokni bajaradi; ko'p buyruq uchun `{}`.",
                "falsy: `0`, `\"\"`, `null`, `undefined`, `NaN`; qolgan hammasi — truthy.",
                "`else` — shart yolg'onda; `else if` — bir nechta variant.",
                "`shart ? a : b` — ternar operator, shartga qarab qiymat qaytaradi.",
                "`?` ni `if` o'rniga ishlatmang.",
            ]),
        ],
        "exercises": [
            ("Shart rost bo'lsa blokni bajaradigan instruksiya?", ['if']),
            ("Shart yolg'onda bajariladigan blok?", ['else']),
            ("Ternar operator belgisi?", ['?', '? :']),
            ("`if (\"\")` bloki bajariladimi? (ha/yo'q)", ["yo'q", 'yoq']),
            ("Ternar nechta argument oladi?", ['3', 'uch', 'uchta']),
        ],
        "quiz": [
            ("`if(...)` qavs ichini qaysi turga aylantiradi?", ['Mantiqiy (boolean)', 'Son', 'Satr', 'Obyekt'], "Boolean."),
            ("Qaysi qiymat falsy EMAS?", ['"salom"', '0', '""', 'null'], "Bo'sh emas — truthy."),
            ("`if (1)` bloki?", ['Doim bajariladi', 'Hech qachon', 'Faqat strictda', 'Xato'], "1 truthy."),
            ("`else` qachon bajariladi?", ['Shart yolg\'on bo\'lganda', 'Shart rost bo\'lganda', 'Doim', 'Hech qachon'], "Yolg'onda."),
            ("`else if` nimaga kerak?", ['Bir nechta variantni tekshirishga', 'Siklga', 'Funksiyaga', 'Massivga'], "Ko'p shart."),
            ("`shart ? a : b` — shart rost bo'lsa?", ['a qaytariladi', 'b qaytariladi', 'Ikkalasi', 'undefined'], "Birinchi."),
            ("Ternar operator «ternar» deyilishining sababi?", ['Uchta argumenti bor', 'Uch marta ishlaydi', 'Uch turdi qaytaradi', 'Uch qavs'], "Uch argument."),
            ("`?` ni `if` o'rniga ishlatish?", ['Tavsiya etilmaydi — yomon o\'qiladi', 'Doim yaxshi', 'Tezroq', 'Majburiy'], "Qiymat uchun."),
        ],
    },
]

HOMEWORK = [
    "1) `prompt` dan son olib, `if/else if/else` bilan uch oraliqga ajrating.",
    "2) Xuddi shu mantiqني ternar `?` bilan qayta yozing.",
    "3) `0`, `\"\"`, `\"0\"`, `null` ni `if` ichiga qo'yib, qaysilari blokni ishga tushirishini ko'ring.",
]

EXTRA = [
    ("`if (null)` bloki bajariladimi?", ["Yo'q — null falsy", 'Ha', 'Faqat strictda', 'Xato'], "Falsy."),
    ("`\"0\"` satri `if` da?", ['truthy — blok bajariladi', 'falsy', 'Xato', 'NaN'], "Bo'sh emas."),
    ("Ternar `(5 > 3) ? 'ha' : 'yo\\'q'` natijasi?", ["'ha'", "'yo'q'", 'true', '5'], "Shart rost."),
    ("Ko'p shart uchun qaysi?", ['else if', 'while', 'for', 'switch faqat'], "else if."),
    ("`if` blokiga ko'p buyruq uchun?", ['Figurali qavs {}', 'Dumaloq qavs ()', 'Kvadrat []', 'Hech narsa'], "{}."),
]
