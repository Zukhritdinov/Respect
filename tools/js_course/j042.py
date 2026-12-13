"""42-mavzu: Kod uslubi bo'yicha maslahatlar (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 42,
    "group": "Fundamental",
    "title": "Kod uslubi bo'yicha maslahatlar",
    "emoji": "✨",
    "description": "Kod iloji boricha o'qiladigan bo'lishi kerak: figurali qavslar, qator uzunligi, chekinishlar, nuqtali vergul, ichma-ichlik darajalari, funksiyalarni joylashtirish, uslub qo'llanmalari va linterlar (ESLint).",
}

LESSONS = [
    {
        "id": "42.1",
        "title": "Kod uslubi bo'yicha maslahatlar",
        "body": [
            ('h', 'Uslub nima uchun kerak?'),
            ('p', "Kod iloji boricha **o'qiladigan va tushunarli** bo'lishi kerak. Dasturlash san'ati — murakkab vazifani ham to'g'ri ishlaydिgan, ham oson o'qiladigan kod bilan yechिsh. Quyidagi qoidalar — **uslubiy afzalliklar**, qat'iy majburiyat emas."),
            ("code", {
                "code": '''function isAdult(age) {
  return age >= 18;
}

for (let age = 10; age <= 25; age += 5) {
  if (!isAdult(age)) continue;
  console.log(age + " - kattalar");
}''',
                "out": '''20 - kattalar
25 - kattalar''',
            }),
            ("table", [
                ["Qoida", "Tavsiya"],
                ["Figurali qavslar", "«misrlik» uslub: `{` **o'sha qatorda**, oldidan bo'shliq"],
                ["Chekinish", "2 yoki 4 bo'shliq (gorizontal)"],
                ["Operatorlar atrofida", "bo'shliq: `x = 1`, `a + b`"],
                ["Har instruksiya oxirida", "`;`"],
                ["Qator uzunligi", "≤ 80 (yoki 120) belgi"],
                ["Mantiqiy bloklar orasida", "bo'sh qator (vertikal chekinish)"],
            ]),

            ('h', 'Figurali qavslar va qator uzunligi'),
            ('p', "Ochuvchi qavs `{` tegishli kalit so'z bilan **bir qatorda** («misrlik»), oldidan bo'shliq bilan. Juda qisqa kod uchun bir qator maqbul (`if (n < 0) return null`), lekin **kod bloki** odatda yaxshiroq o'qiladि. Uzun qatorlarni (satrlar, `if` shartlari) **bo'ling**."),
            ("code", {
                "code": '''let id = 123, moonPhase = 'Waning Gibbous', zodiacSign = 'Libra';

if (
  id === 123 &&
  moonPhase === 'Waning Gibbous' &&
  zodiacSign === 'Libra'
) {
  console.log("sehr boshlandi!");
}''',
                "out": "sehr boshlandi!",
            }),

            ('h', 'Ichma-ichlik va if/else + return'),
            ('p', "**Ichma-ichlik darajalari kam bo'lsin**. Siklda ortiqcha ichma-ichlikdan qochish uchun `continue`; funksiyada «alohida holat»ni **boshida** `return` bilan hal qilib, asosiy kodni ichma-ichliksiz yozing."),
            ("code", {
                "code": '''// "alohida holat" boshida hal qilinadi - o'qish osonroq
function pow(x, n) {
  if (n < 0) {
    console.log("Manfiy n qo'llab-quvvatlanmaydi");
    return;
  }
  let result = 1;
  for (let i = 0; i < n; i++) result *= x;
  return result;
}
console.log(pow(3, 3));   // 27''',
                "out": "27",
            }),

            ('h', 'Funksiyalarni joylashtirish va linterlar'),
            ('p', "Funksiyalarni ulardan **foydalanadิgan koddan keyin** qo'yish ko'pincha afzal — avval kod nima qilishi ko'rinadi (Function Declaration e'londan oldin chaqiriladि). **Uslub qo'llanmalari** (Google, Airbnb, StandardJS) umumiy qoidalarni belgilaydি. **Linterlar** (ESLint) uslubni va dasturiy xatolarni (nom xatolari) avtomatik tekshiradি — ESLint ishlatिsh tavsiya etiladी."),
            ("code", {
                "code": '''let eslintrc = {
  "extends": "eslint:recommended",
  "env": { "browser": true, "node": true, "es6": true },
  "rules": { "no-console": 0, "indent": ["warning", 2] }
};
console.log(JSON.stringify(eslintrc));''',
                "out": '{"extends":"eslint:recommended","env":{"browser":true,"node":true,"es6":true},"rules":{"no-console":0,"indent":["warning",2]}}',
            }),

            ('summary', [
                "Figurali qavs «misrlik»; operatorlar atrofida bo'shliq; har instruksiya oxirida `;`.",
                "Qator ≤ 80-120 belgi; uzun shartlar/satrlar bo'linadi.",
                "Ichma-ichlik kam bo'lsin — `continue` va boshida `return`.",
                "Funksiyalarni ulardan foydalangan koddan keyin qo'yish afzal.",
                "**ESLint** kabi linterlar uslub va xatolarni avtomatik topadi.",
            ]),
        ],
        "exercises": [
            ("Ochuvchi `{` ni qays uslubda qo'yamiz? (bitta so'z)", ['misrlik', 'misrlik uslub']),
            ("Tavsiya etiladिgan qator uzunligi (son)?", ['80', '120', '80 yoki 120']),
            ("Ichma-ichlikni kamaytiradigan direktiva?", ['continue']),
            ("Eng zamonaviy linter nomi?", ['ESLint', 'eslint']),
            ("Chekinish uchun necha bo'shliq ishlatiladi?", ['2', '4', '2 yoki 4']),
        ],
        "quiz": [
            ("«Misrlik» uslub nima?", ['Ochuvchi `{` oldingi qator oxirida', '`{` alohida qatorda', 'Qavssiz', 'Tab bilan'], "Bir qatorda."),
            ("Tavsiya etiladिgan qator uzunligi?", ['80 yoki 120 belgi', 'Cheksiz', '40', '200'], "Bo'ling."),
            ("Ichma-ichlikni qanday kamaytiramiz?", ['continue va boshida return', 'Ko\'proq if', 'Qavs qo\'shib', 'Hech qanday'], "Kam daraja."),
            ("Funksiyalarni qayerga qo'yish afzal?", ['Ulardan foydalangan koddan keyin', 'Doim boshida', 'Tasodifiy', 'Ahamiyatsiz'], "Avval kod."),
            ("Har instruksiya oxirida nima bo'lsin?", [';', ',', '.', 'Hech narsa'], "Nuqtali vergul."),
            ("Operatorlar atrofida?", ['Bo\'shliq qo\'yiladi', 'Bo\'shliq yo\'q', 'Tab', 'Vergul'], "`a + b`."),
            ("Linter nima qiladi?", ['Uslub va xatolarni avtomatik tekshiradी', 'Kodni bajaradी', 'Kodni o\'chiradி', 'Sahifani ochadী'], "Tekshiradी."),
            ("Mashhur uslub qo'llanmasi?", ['Airbnb JavaScript Style Guide', 'HTML Guide', 'CSS Guide', 'SQL Guide'], "JS uslublari."),
        ],
    },
]

HOMEWORK = [
    "1) Yomon formatlangan kod bo'lagini olib, «misrlik» qavs va bo'shliqlar bilan tartiblang.",
    "2) Ichma-ich `if` li siklni `continue` bilan qayta yozing.",
    "3) ESLint haqida o'qib, `.eslintrc` fayl namunasini yozib ko'ring.",
]

EXTRA = [
    ("`{` ni qayerga qo'yamiz (misrlik)?", ['Oldingi qator oxiriga', 'Yangi qatorga', 'Ahamiyatsiz', 'Olib tashlaymiz'], "Bir qatorda."),
    ("Qator juda uzun bo'lsa?", ['Bo\'lamiz', 'Qoldiramiz', 'O\'chiramiz', 'Ahamiyatsiz'], "≤ 80-120."),
    ("ESLint nima?", ['Linter (uslub/xato tekshiruvchi)', 'Brauzer', 'Dvigatel', 'Freymvork'], "Linter."),
    ("Vertikal chekinish nima?", ['Mantiqiy bloklar orasida bo\'sh qator', 'Tab', '4 bo\'shliq', 'Vergul'], "Bo'sh qator."),
    ("Qoidalar qat'iy majburiymi?", ["Yo'q — uslubiy afzalliklar", 'Ha', 'Faqat ESLintda', 'Faqat jamoada'], "Afzalliklar."),
]
