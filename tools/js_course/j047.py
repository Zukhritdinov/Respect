"""47-mavzu: Rekursiya va stek (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 47,
    "group": "Chuqur",
    "title": "Rekursiya va stek",
    "emoji": "🔁",
    "description": "Funksiya o'zini o'zi chaqirishi — rekursiya: baza va qadam, rekursiya chuqurligi, bajarilish konteksti va kontekstlar steki, rekursiya va sikl, rekursiv aylanib chiqish, rekursiv tuzilmalar va bog'langan ro'yxat.",
}

LESSONS = [
    {
        "id": "47.1",
        "title": "Rekursiya va stek",
        "body": [
            ('h', 'Rekursiya nima?'),
            ('p', "**Rekursiya** — funksiya **o'zini o'zi chaqirishi**. U vazifani bir nechta o'xshash, lekin **soddaroq** vazifalarga bo'lish mumkin bo'lganda foydali. `x` ni `n`-darajaga ko'taradigan `pow(x, n)` ni ikki usulda yozish mumkin — **iterativ** (sikl) va **rekursiv**."),
            ("code", {
                "code": '''// Iterativ (sikl) usul
function pow(x, n) {
  let result = 1;
  for (let i = 0; i < n; i++) result *= x;
  return result;
}
console.log(pow(2, 3));   // 8''',
                "out": "8",
            }),

            ('h', 'Rekursiv usul: baza va qadam'),
            ('p', "`pow(x, n)` ikki tarmoqga bo'linadi: agar `n == 1` → `x` (bu **rekursiya bazasi** — darhol ravshan natija); aks holda → `x * pow(x, n-1)` (bu **rekursiya qadami** — vazifani soddaroq o'xshashiga keltirادi). `pow(2,4)` = `2*pow(2,3)` = `2*2*pow(2,2)` = … `n==1` gacha. Ichma-ich chaqiruvlar sonı — **rekursiya chuqurligı** (bu yerda `n`)."),
            ("code", {
                "code": '''function pow(x, n) {
  return (n == 1) ? x : x * pow(x, n - 1);
}
console.log(pow(2, 3));    // 8
console.log(pow(2, 10));   // 1024''',
                "out": '''8
1024''',
            }),
            ('warn', "Maksimal rekursiya chuqurligı dvigatel tomonidan **cheklangan** (odatda ~10000-17000). Oshsa `RangeError: Maximum call stack size exceeded` chiqadı."),

            ('h', 'Bajarilish konteksti va stek'),
            ('p', "Har funksiya chaqiruvıning holatı **bajarilιsh kontekstida** (lokal o'zgaruvchilar, qaysı kod joyı turgani) saqlanadı. Funksiya ichki chaqiruv qilganda joriy kontekst **kontekstlar stekiga** qo'yiladi, ichki chaqiruv tuganach esa stekdan olinib, to'xtagan joydan davom etادı. Chuqurlık — stekda bir vaqtda turgan kontekstlarning maksimal soni."),
            ("code", {
                "code": '''function pow(x, n, depth = 0) {
  let pad = "| ".repeat(depth);
  console.log(pad + "-> pow(" + x + ", " + n + ")");
  let result = (n == 1) ? x : x * pow(x, n - 1, depth + 1);
  console.log(pad + "<- " + result);
  return result;
}
pow(2, 3);''',
                "out": '''-> pow(2, 3)
| -> pow(2, 2)
| | -> pow(2, 1)
| | <- 2
| <- 4
<- 8''',
            }),

            ('h', 'Rekursiya va sikl: xotira'),
            ('p', "Rekursiya **tugallanmagan** chaqiruvlarning hammaسini stekda saqlaydı — `n`-daraja xotirada `n` ta kontekst. Sikl varianti esa **bitta** kontekstdan foydalanadı (xotira `n` ga bog'liq emas), shuning uchun **tejamkorroq**. Har rekursiyani siklga aylantirış mumkin, lekin rekursiya ko'pincha **qisqaroq va tushunarlıroq**."),
            ("code", {
                "code": '''function powRec(x, n) { return (n == 1) ? x : x * powRec(x, n - 1); }
function powLoop(x, n) { let r = 1; for (let i = 0; i < n; i++) r *= x; return r; }

console.log(powRec(2, 20), powLoop(2, 20));
try { powRec(1, 100000); }
catch (e) { console.log("powRec(1, 100000): " + e.name); }
console.log("powLoop(1, 100000) = " + powLoop(1, 100000));''',
                "out": '''1048576 1048576
powRec(1, 100000): RangeError
powLoop(1, 100000) = 1''',
            }),

            ('h', 'Rekursiv aylanıb chiqısh'),
            ('p', "Rekursiya murakkab **ichma-ich tuzilmalarni** aylanıb chiqışda ajoyib ishlaydı. Kompaniya bo'lımı yo **massiv** (xodimlar — rekursiya bazası, `reduce` bilan yig'amiz), yo **obyekt** (kichik bo'lımlar — rekursiya qadamı, har biri uchun rekursiv chaqıramiz). Shunda istalgan ichma-ichlık darajasida ishlaydı:"),
            ("code", {
                "code": '''let company = {
  sales: [{name: 'Jasur', salary: 1000}, {name: 'Aziza', salary: 600}],
  development: {
    sites: [{name: 'Botir', salary: 2000}, {name: 'Alisher', salary: 1800}],
    internals: [{name: 'Javlon', salary: 1300}]
  }
};
function sumSalaries(dep) {
  if (Array.isArray(dep)) {
    return dep.reduce((sum, e) => sum + e.salary, 0);   // baza
  } else {
    let sum = 0;
    for (let sub of Object.values(dep)) sum += sumSalaries(sub);  // qadam
    return sum;
  }
}
console.log(sumSalaries(company));   // 6700''',
                "out": "6700",
            }),

            ('h', "Rekursiv tuzilmalar va bog'langan ro'yxat"),
            ('p', "**Rekursiv tuzilma** — qismlarıda o'zını takrorlaydı (kompaniya, HTML daraxtı). **Bog'langan ro'yxat** (linked list) — har elementı `{value, next}` bo'lgan obyekt; `next` keyingiga havola yoki oxirida `null`. Massivdan farqlı o'laroq, boshıga qo'shısh/o'chırısh **tez** (qayta raqamlash yo'q): `list = {value: \"yangi\", next: list}`."),
            ("code", {
                "code": '''function show(list) {
  let p = [];
  for (let node = list; node; node = node.next) p.push(node.value);
  return p.join(" -> ") + " -> null";
}
let list = { value: 1, next: { value: 2, next: { value: 3, next: null } } };
console.log(show(list));

list = { value: "yangi", next: list };   // boshiga qo'shish
console.log(show(list));

list.next = list.next.next;               // o'rtadan o'chirish
console.log(show(list));''',
                "out": '''1 -> 2 -> 3 -> null
yangi -> 1 -> 2 -> 3 -> null
yangi -> 2 -> 3 -> null''',
            }),

            ('summary', [
                "**Rekursiya** — funksiya o'zını chaqırışı: **baza** (ravshan natija) + **qadam** (soddaroq o'xshash vazifa).",
                "**Chuqurlık** — ichma-ich chaqiruvlar sonı; dvigatel uni **cheklaydı** (RangeError).",
                "Har chaqiruv **kontekstı** stekda saqlanadı; rekursiya sikldan **ko'proq xotira** oladı.",
                "Rekursiya murakkab **ichma-ich tuzilmalar** (bo'lımlar, HTML daraxt) uchun qisqa va tushunarlı.",
                "**Bog'langan ro'yxat** `{value, next}` — boshdan qo'shısh/o'chırısh tez.",
            ]),
        ],
        "exercises": [
            ("Funksiya o'zını o'zı chaqırışı — ... ?", ['rekursiya']),
            ("Darhol ravshan natija beradıgan tarmoq — rekursiya ... ?", ['bazasi', 'baza']),
            ("Vazifani soddaroqqa keltiradıgan tarmoq — rekursiya ... ?", ['qadami', 'qadam']),
            ("Ichma-ich chaqiruvlar sonı — rekursiya ... ?", ['chuqurligi', 'chuqurlik']),
            ("Chuqurlık oshsa qanday xato chiqadı?", ['RangeError', 'Maximum call stack size exceeded', 'stek to`lib ketadi']),
        ],
        "quiz": [
            ("Rekursiya bazası nima?", ['Darhol ravshan natija beradıgan holat', 'Eng chuqur chaqiruv', 'Sikl', 'Xato'], "To'xtash sharti."),
            ("Rekursiya qadamı nima qiladı?", ['Vazifani soddaroq o\'xshashiga keltiradı', 'Darhol javob beradı', 'To\'xtatadı', 'Xato tashlaydı'], "Soddalashtirادı."),
            ("Har funksiya chaqiruvı nima bilan bog'langan?", ['Bitta bajarilısh kontekstı', 'Ikki kontekst', 'Stek', 'Hech narsa'], "Bitta."),
            ("Rekursiya sikl bilan solishtirganda xotira?", ['Ko\'proq oladı (n ta kontekst)', 'Kamroq', 'Bir xil', 'Xotira olmaydı'], "Stek to'ladı."),
            ("`RangeError` qachon chiqadı?", ['Chuqurlık chegaradan oshsa', 'n == 1 da', 'Baza yo\'q bo\'lsa', 'Doim'], "Stek to'ldı."),
            ("Rekursiya qaysı holatda ayniqsa qulay?", ['Murakkab ichma-ich tuzilmalar', 'Oddiy qo\'shısh', 'Bitta son', 'Hech qachon'], "Daraxtsimon."),
            ("Bog'langan ro'yxat elementı nimadan iborat?", ['{value, next}', '{index, data}', '[value]', 'Faqat value'], "Havola bilan."),
            ("Bog'langan ro'yxatga boshdan qo'shısh?", ['Tez - qayta raqamlash yo\'q', 'Sekin', 'Imkonsiz', 'Massivdek'], "O'zgartirmaydı."),
        ],
    },
]

HOMEWORK = [
    "1) `factorial(n)` ni rekursiv yozing: `n == 0` → 1, aks holda `n * factorial(n-1)`.",
    "2) `sumTo(n)` (1+2+...+n) ni rekursiv va iterativ yozıb, solishtiring.",
    "3) Bog'langan ro'yxat yaratıb, uning yig'indiسini rekursiv hisoblang.",
]

EXTRA = [
    ("`factorial(5)` rekursiv — bazası qaysı?", ['n == 0 (yoki 1) -> 1', 'n == 5', 'n * n', 'Yo\'q'], "To'xtash."),
    ("Sikl rekursiyadan nega tejamkorroq?", ['Bitta kontekstdan foydalanadı', 'Tezroq yoziladi', 'Qisqa', 'Chiroylı'], "Xotira kam."),
    ("`Object.values(obj)` nima qaytaradı?", ['Qiymatlar massivı', 'Kalitlar', 'Obyekt', 'Son'], "Qiymatlar."),
    ("Massivda boshdan o'chırısh (`shift`) nega sekin?", ['Hamma element qayta raqamlanadı', 'Xotira yo\'q', 'Tez aslida', 'Imkonsiz'], "Suriladı."),
    ("HTML hujjat qanday tuzilma?", ['Rekursiv (teg ichida teglar)', 'Tekis', 'Massiv', 'Son'], "O'zını takrorlaydı."),
]
