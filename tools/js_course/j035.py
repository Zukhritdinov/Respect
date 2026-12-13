"""35-mavzu: while va for sikllari (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 35,
    "group": "Fundamental",
    "title": "while va for sikllari",
    "emoji": "🔁",
    "description": "Kodni ko'p marta takrorlash: while, do..while va for(;;) sikllari, iteratsiya, ichki o'zgaruvchi, qismlarni tashlab ketish, break va continue, hamda belgilar (labels).",
}

LESSONS = [
    {
        "id": "35.1",
        "title": "while va for sikllari",
        "body": [
            ('h', "«while» sikli"),
            ('p', "**Sikl** kodning bir qismini ko'p marta takrorlashga mo'ljallangan. `while (condition) { ... }` — tanadagi kod `condition` **rost bo'lguncha** bajariladi. Tananing bir marta bajarilishi — **iteratsiya**. Hisoblagichni oshirish (`i++`) bo'lmasa, sikl **abadiy** takrorlanardი."),
            ("code", {
                "code": '''let i = 0;
while (i < 3) {   // 0, 1, 2
  console.log(i);
  i++;
}''',
                "out": '''0
1
2''',
            }),
            ('p', "Shart faqat taqqoslash emas, **istalgan ifoda** bo'lishi mumkin — u boolean'ga aylantiriladi. `while (i)` — `while (i != 0)` ning qisqa varianti. Tana bitta instruksiya bo'lsa, `{}` shart emas."),
            ("code", {
                "code": '''let i = 3;
while (i) {       // i 0 bo'lganda to'xtaydi
  console.log(i);
  i--;
}''',
                "out": '''3
2
1''',
            }),

            ('h', "«do…while» sikli"),
            ('p', "`do { ... } while (condition);` — avval **tanani** bajaradi, keyin shartni tekshiradi. Shuning uchun shart yolg'on bo'lsa ham tana **kamida bir marta** bajariladi. (Amalda ko'proq oddiy `while` ishlatiladi.)"),
            ("code", {
                "code": '''let k = 10;
do {
  console.log("k =", k, "- baribir bir marta");
} while (k < 3);   // shart darhol yolg'on, lekin tana bir marta bajarildi''',
                "out": "k = 10 - baribir bir marta",
            }),

            ('h', "«for» sikli"),
            ('p', "Eng ko'p ishlatiladigan sikl: `for (boshlanish; shart; qadam) { tana }`. **boshlanish** — siklga kirishda bir marta; **shart** — har iteratsiyadan oldin tekshiriladi (false bo'lsa to'xtaydi); **tana** — shart rost bo'lsa bajariladi; **qadam** — har iteratsiyada tanadan keyin."),
            ("table", [
                ["Qism", "Misol", "Qachon"],
                ["boshlanish", "let i = 0", "siklga kirishda bir marta"],
                ["shart", "i < 3", "har iteratsiyadan oldin"],
                ["tana", "console.log(i)", "shart rost bo'lsa"],
                ["qadam", "i++", "har iteratsiyada tanadan keyin"],
            ]),
            ("code", {
                "code": '''for (let i = 0; i < 3; i++) {
  console.log(i);   // 0, 1, 2
}''',
                "out": '''0
1
2''',
            }),
            ('tip', "`for` ichida e'lon qilingan `i` — **ichki** o'zgaruvchi: faqat sikl ichida mavjud. Tashqarida e'lon qilsangiz, sikldan keyin ham qoladi. `for` ning istalgan qismini **tashlab ketish** mumkin (`for (; i < 3;)` — `while` kabi); hammasini tashlasa `for (;;)` — cheksiz sikl (`;` lar shart)."),

            ('h', "break — siklni to'xtatish"),
            ('p', "**`break`** sikldan **istalgan paytda** chiqadi (shart false bo'lishini kutmay). «Cheksiz sikl + break» — to'xtash sharti o'rtada bo'lgan hollar uchun qulay."),
            ("code", {
                "code": '''let sum = 0;
for (let value of [5, 10, 0, 20]) {
  if (!value) break;   // 0 ga yetganda to'xtaydi
  sum += value;
}
console.log(sum);   // 15 (5 + 10)''',
                "out": "15",
            }),

            ('h', "continue — keyingi iteratsiya"),
            ('p', "**`continue`** — `break` ning «yengil» versiyasi: siklni to'xtatmay, **keyingi iteratsiyaga** o'tadi. Joriy takrorlashda boshqa ish qolmaganda ishlatiladi (ichma-ich `if` ni kamaytiradi)."),
            ("code", {
                "code": '''for (let i = 0; i < 10; i++) {
  if (i % 2 == 0) continue;   // juft bo'lsa - tashlab o'tamiz
  console.log(i);             // 1, 3, 5, 7, 9
}''',
                "out": '''1
3
5
7
9''',
            }),
            ('warn', "`break`/`continue` ni ternar `?` ning o'ng tomonida ishlatib bo'lmaydi (`(i>5) ? alert(i) : continue` — SyntaxError). `continue` faqat sikl ichida ishlaydi."),

            ('h', 'Belgilar (labels)'),
            ('p', "Bir vaqtda **bir nechta sikl darajasidan** chiqish uchun **belgi** ishlatiladি: sikl oldiga `labelName:` qo'yiladi. `break labelName` — shu belgili tashqi siklni to'xtatadi; `continue labelName` — uning keyingi iteratsiyasiga o'tadი. Belgilar kodning ixtiyoriy joyiga «sakrashga» imkon bermaydी."),
            ("code", {
                "code": '''outer: for (let i = 0; i < 3; i++) {
  for (let j = 0; j < 3; j++) {
    if (i === 1 && j === 1) break outer;  // ikkala sikldan chiqadi
    console.log(i, j);
  }
}
console.log("Tayyor!");''',
                "out": '''0 0
0 1
0 2
1 0
Tayyor!''',
            }),

            ('summary', [
                "`while` — shartni har iteratsiyadan **oldin** tekshiradi.",
                "`do..while` — shartni **keyin** tekshiradi (tana kamida bir marta).",
                "`for (boshlanish; shart; qadam)` — eng moslashuvchan; ichki o'zgaruvchi sikl ichida yashaydi.",
                "`break` — siklni to'xtatadi; `continue` — keyingi iteratsiyaga o'tadि.",
                "**Belgilar** — ichma-ich sikldan tashqi siklni boshqarishning yagona usuli.",
            ]),
        ],
        "exercises": [
            ("Shartni iteratsiyादan keyin tekshiradigan sikl?", ['do..while', 'do while']),
            ("Siklni butunlay to'xtatadigan direktiva?", ['break']),
            ("Keyingi iteratsiyaga o'tkazadिgan direktiva?", ['continue']),
            ("`for (;;)` qanday sikl?", ['cheksiz', 'abadiy', 'cheksiz sikl']),
            ("Ichma-ich sikldan chiqish uchun nima ishlatiladi?", ['belgi', 'label', 'belgilar']),
        ],
        "quiz": [
            ("`while` shartni qachon tekshiradi?", ['Har iteratsiyadan oldin', 'Keyin', 'Faqat boshida', 'Hech qachon'], "Oldin."),
            ("`do..while` ning farqi?", ['Tana kamida bir marta bajariladi', 'Tezroq', 'Shartsiz', 'Faqat bir marta'], "Keyin tekshiradி."),
            ("`for` da `qadam` qachon bajariladi?", ['Har iteratsiyada tanadan keyin', 'Faqat boshida', 'Shartdan oldin', 'Hech qachon'], "Tanadan keyin."),
            ("`break` nima qiladి?", ['Siklni butunlay to\'xtatadि', 'Keyingi iteratsiyaga o\'tadি', 'Qadamni o\'tkazadి', 'Hech narsa'], "To'xtatadი."),
            ("`continue` nima qiladි?", ['Keyingi iteratsiyaga o\'tadি', 'Siklni to\'xtatadि', 'Funksiyادan chiqadი', 'Xato'], "Keyingi iteratsiya."),
            ("`for` ichida e'lon qilingan `i`?", ['Faqat sikl ichida mavjud', 'Hamma joyda', 'Global', 'Xato'], "Ichki."),
            ("Ichma-ich sikldan chiqish?", ['break <belgi>', 'break faqat', 'return', 'exit'], "Belgili break."),
            ("`for (;;)` nima?", ['Cheksiz sikl', 'Xato', 'Bo\'sh sikl bajarilmaydi', 'Bir marta'], "Barchasi tashlangan."),
        ],
    },
]

HOMEWORK = [
    "1) `while` bilan 1 dan 5 gacha sonlarni chiqaring, keyin xuddi shuni `for` bilan yozing.",
    "2) `for` da `continue` bilan faqat juft sonlarni chiqaring.",
    "3) Ikki ichma-ich `for` yozib, belgili `break` bilan ikkalasidan birdaniga chiqing.",
]

EXTRA = [
    ("`while` va `do..while` farqi?", ['do..while tana kamida bir marta', 'Farqi yo\'q', 'while tezroq', 'do..while cheksiz'], "Keyin tekshiradি."),
    ("`for (let i=0; i<2; i++)` necha marta ishlaydি?", ['2', '3', '1', '0'], "i=0,1."),
    ("`break` qayerda ishlaydी?", ['Sikl va blok', 'Faqat funksiya', 'Hamma joyda', 'Faqat if'], "Siklda."),
    ("`continue` qayerda ishlaydी?", ['Faqat sikl ichida', 'Hamma joyda', 'Funksiyada', 'Blokda'], "Siklda."),
    ("Belgi kodning ixtiyoriy joyiga sakraydიmi?", ["Yo'q", 'Ha', 'Faqat oldinga', 'Faqat orqaga'], "Yo'q."),
]
