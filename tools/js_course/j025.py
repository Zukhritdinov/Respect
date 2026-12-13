"""25-mavzu: Qat'iy rejim — "use strict" (eski interaktiv mavzudan ko'chirilgan). STYLE = 2.

Sloppy (oddiy) rejim misollari brauzerda bajariladi (Node ESM doim strict).
"""

STYLE = 2

TOPIC = {
    "id": 25,
    "group": "Fundamental",
    "title": "Qat'iy rejim — \"use strict\"",
    "emoji": "📘",
    "description": "Nega JavaScript'da ikki rejim bor: ES5 (2009), \"use strict\" direktivasi, u qayerda turishi, bekor qilib bo'lmasligi va klass/modullarda avtomatik yoqilishi.",
}

LESSONS = [
    {
        "id": "25.1",
        "title": "Qat'iy rejim — \"use strict\"",
        "body": [
            ('h', 'Tarix: nega ikki rejim?'),
            ('p', "Uzoq vaqt JavaScript **orqaga moslik** muammosiz rivojlandi: yangi imkoniyatlar qo'shildi, eski funksionallik o'zgarmadi. Afzallik — mavjud kod ishlayverdi; kamchilik — yaratuvchilar qilgan har qanday xato tilda abadiy qoldi. 2009-yilda **ECMAScript 5** (ES5) ba'zi narsalarni o'zgartirdi. Eski kod buzilmasligi uchun bu o'zgarishlar standart holatda qo'llanmaydi — ularni maxsus direktiva bilan yoqish kerak: `\"use strict\"`."),
            ('p', "Oddiy (eski) rejimda xatolar «jimgina» o'tib ketadi. Masalan e'lon qilinmagan o'zgaruvchiga yozsangiz — yangi **global** o'zgaruvchi jimgina yaratiladi va harf xatosi yashirinib qoladi:"),
            ("code", {
                "files": {'index.html': '<p>Oddiy rejim.</p>'},
                "code": '''let userName = "Vali";
userNmae = "Ali";   // harf xatosi! yangi global jimgina yaratildi
alert(userName);    // "Vali" - biz o'zgartirdik deb o'ylaymiz, lekin yo'q''',
                "out": "[alert] Vali",
            }),

            ('h', "«use strict» direktivasi"),
            ('p', "Direktiva satrga o'xshaydi: `\"use strict\"` yoki `'use strict'`. U skript **boshida** tursa, butun skript zamonaviy rejimda ishlaydi. Endi xuddi o'sha harf xatosi darhol **ReferenceError** beradi — yashirish o'rniga ko'rsatadi:"),
            ("code", {
                "run": False,
                "code": '''"use strict";

let userName = "Vali";
userNaem = "Ali";   // ReferenceError - xato darhol ko'rinadi!''',
                "out": "❌ ReferenceError: userNaem is not defined",
            }),

            ('h', 'Funksiya ichida'),
            ('p', "`\"use strict\"` ni ko'pchilik funksiya turlarining boshiga ham qo'yish mumkin — bu qat'iy rejimni faqat shu funksiyada yoqadi. Lekin odatda uni **butun fayl** uchun ishlatishadi. Farqiga misol — strict funksiyada `this` qiymati `undefined`, oddiy funksiyada esa global obyekt:"),
            ("code", {
                "files": {'index.html': '<p>this.</p>'},
                "code": '''function modern() {
  "use strict";
  return this;          // strict: undefined
}
function legacy() {
  return this;          // oddiy rejim: global obyekt
}

console.log(modern());                 // undefined
console.log(legacy() === globalThis);  // true''',
                "out": '''undefined
true''',
            }),

            ('h', "«use strict» boshida bo'lishi kerak"),
            ('p', "`\"use strict\"` skriptning **birinchi bajariladigan qatorida** bo'lishini tekshiring — undan yuqorida faqat **izohlar** bo'lishi mumkin. Aks holda qat'iy rejim yoqilmaydi va direktiva oddiy satr sifatida e'tiborsiz qoldiriladi:"),
            ("code", {
                "files": {'index.html': '<p>Noto\'g\'ri joy.</p>'},
                "code": '''alert("kod");
"use strict";       // kech - birinchi qatorda emas, e'tiborsiz qoldiriladi

undeclared = 5;     // strict YOQILMAGAN, shuning uchun xato yo'q
console.log(undeclared);''',
                "out": '''[alert] kod
5''',
            }),

            ('h', "Bekor qilib bo'lmaydi va konsol"),
            ('p', "Qat'iy rejimga kirgach, uni **bekor qilib bo'lmaydi** — `\"no use strict\"` degan narsa yo'q. Brauzer **konsolida** esa `use strict` standart holatda o'chirilgan; yoqish uchun birinchi qatorga `'use strict'` yozib, Shift+Enter bilan davom eting. Ishonchli usul — kodni strict IIFE ichiga o'rash:"),
            ("code", {
                "files": {'index.html': '<p>IIFE.</p>'},
                "code": '''(function() {
  "use strict";
  let total = 10;
  total += 5;
  console.log("strict rejimda:", total);
  console.log("this:", this);   // undefined - strict ishlayapti
})();''',
                "out": '''strict rejimda: 15
this: undefined''',
            }),

            ('h', "Har doim «use strict» kerakmi?"),
            ('p', "Zamonaviy JavaScript **klasslar** va **modullar**ni qo'llaydi — ular qat'iy rejimni **avtomatik** yoqadi, shuning uchun ularda `\"use strict\"` yozish shart emas. Xulosa: hozircha skriptlaringiz boshiga `\"use strict\";` qo'yish juda ma'qul; keyinroq, butun kodingiz klass va modullardan iborat bo'lganda, uni tushirib qoldirsangiz bo'ladi."),
            ("code", {
                "files": {'index.html': '<p>Klass.</p>'},
                "code": '''class User {
  whoAmI() { return this; }
}
let u = new User();
let fn = u.whoAmI;               // metodni "uzib olamiz"
console.log(fn());               // undefined - klass ichida doim strict

function plain() { return this; }
console.log(plain() === globalThis);  // true''',
                "out": '''undefined
true''',
            }),

            ('summary', [
                "2009-yil **ES5** qat'iy rejimni olib keldi; eski kod buzilmasligi uchun u standart emas.",
                "`\"use strict\"` — skript (yoki funksiya) **boshida** turadigan satr; undan yuqorida faqat izoh.",
                "Strict rejim xatolarni yashirmaydi (masalan e'lon qilinmagan o'zgaruvchiga yozish — ReferenceError).",
                "Uni **bekor qilib bo'lmaydi**.",
                "**Klass va modullar** strict rejimni avtomatik yoqadi.",
            ]),
        ],
        "exercises": [
            ("Qat'iy rejimni yoqadigan direktiva (ikki so'z)?", ['use strict', '"use strict"']),
            ("Qaysi versiya (ES raqami) qat'iy rejimni olib keldi?", ['5', 'ES5', 'ECMAScript 5']),
            ("`\"use strict\"` skriptning qaysi qatorida bo'lishi kerak?", ['birinchi', 'birinchi qator', 'boshida']),
            ("Strict rejimni qaysi ikki tuzilma avtomatik yoqadi?", ['klass va modul', 'klass, modul', 'klasslar va modullar']),
            ("Strict rejimda funksiyadagi `this` (plain chaqiruvda) qiymati?", ['undefined']),
        ],
        "quiz": [
            ("2009-yilgacha JavaScript qanday rivojlandi?", ["Orqaga moslik saqlangan holda — eski funksionallik o'zgarmadi", 'Har yili butunlay o\'zgardi', 'Umuman rivojlanmadi', 'Faqat Java bilan'], "Orqaga moslik."),
            ('Bu yondashuvning kamchiligi nima edi?', ['Yaratuvchilarning xato qarorlari tilda abadiy qoldi', 'Eski kod ishlamay qoldi', 'Til sekinlashdi', "Brauzerlar qo'llamadi"], "Xatolar qoldi."),
            ("Qaysi versiya \"use strict\" ni olib keldi?", ['ECMAScript 5 (2009)', 'ECMAScript 3', 'ES2015', 'ES2020'], "ES5."),
            ("\"use strict\" qanday ko'rinishda yoziladi?", ["'use strict' — satr kabi", 'use strict() — funksiya kabi', '<strict> — teg kabi', '#strict — izoh kabi'], "Satr."),
            ("\"use strict\" skript boshida tursa?", ['Butun skript zamonaviy rejimda ishlaydi', 'Faqat birinchi qator', 'Hech narsa', "Skript to'xtaydi"], "Butun skript."),
            ("\"use strict\" qayerda bo'lishi kerak?", ['Birinchi bajariladigan qatorda', 'Istalgan joyda', 'Faylning oxirida', 'Har bir qatorda'], "Birinchi qator."),
            ("\"use strict\" dan oldin nima bo'lishi mumkin?", ['Faqat izohlar', 'Istalgan kod', 'Faqat alert', "Faqat o'zgaruvchilar"], "Faqat izoh."),
            ("Strict rejimni qaysi tuzilma avtomatik yoqadi?", ['Klass va modullar', 'Faqat sikllar', 'Faqat izohlar', 'Hech narsa'], "Klass/modul."),
        ],
    },
]

HOMEWORK = [
    "1) Skript boshiga `\"use strict\";` qo'yib, e'lon qilinmagan o'zgaruvchiga yozib ko'ring — ReferenceError chiqishini kuzating.",
    "2) `\"use strict\"` ni birinchi qatordan keyinga ko'chirib, nega ishlamasligini tushuntiring.",
    "3) Oddiy funksiya va klass metodida `this` qiymatini solishtiring.",
]

EXTRA = [
    ("Strict rejimni bekor qiladigan direktiva bormi?", ["Yo'q — bekor qilib bo'lmaydi", '"no use strict"', '"use sloppy"', '"end strict"'], "Yo'q."),
    ("Brauzer konsolida use strict standart holatda?", ["O'chirilgan", 'Yoqilgan', 'Majburiy', 'Mavjud emas'], "O'chirilgan."),
    ("Modullar strict rejimni qanday yoqadi?", ['Avtomatik', 'Qo\'lda direktiva bilan', 'Yoqmaydi', 'Faqat Chrome\'da'], "Avtomatik."),
    ("Oddiy rejimda e'lon qilinmagan o'zgaruvchiga yozish?", ['Jimgina global o\'zgaruvchi yaratadi', 'Darhol xato', 'Hech narsa', 'Skriptni to\'xtatadi'], "Yashirin global."),
    ("Kodni ishonchli strict qilish usuli?", ["'use strict' li IIFE ichiga o'rash", 'Konsolga yozish', 'HTML izohi', 'type atributi'], "Strict IIFE."),
]
