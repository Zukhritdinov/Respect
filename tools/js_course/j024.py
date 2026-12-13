"""24-mavzu: Kod tuzilishi (eski interaktiv mavzudan ko'chirilgan). STYLE = 2."""

STYLE = 2

TOPIC = {
    "id": 24,
    "group": "Fundamental",
    "title": "Kod tuzilishi",
    "emoji": "📘",
    "description": "Kodning asosiy qurilish bloklari: instruksiyalar, nuqtali vergul va uni avtomatik qo'yish (ASI), hamda bir va ko'p qatorli izohlar.",
}

LESSONS = [
    {
        "id": "24.1",
        "title": "Kod tuzilishi",
        "body": [
            ('h', 'Instruksiyalar'),
            ('p', "**Instruksiyalar** (statements) — amal bajaradigan sintaktik konstruksiya va buyruqlar. Masalan `alert('Salom')` — bitta instruksiya. Kodda xohlancha instruksiya bo'lishi mumkin; ular bir-biridan **nuqtali vergul** `;` bilan ajratiladi. Odatda o'qish oson bo'lishi uchun har bir instruksiya **alohida qatorga** yoziladi."),
            ("code", {
                "files": {'index.html': '<p>Ikki instruksiya.</p>'},
                "code": '''alert('Salom');
alert('Dunyo');''',
                "out": '''[alert] Salom
[alert] Dunyo''',
            }),

            ('h', "Nuqtali vergul va ASI"),
            ('p', "Ko'p hollarda **qator ko'chishi** bo'lsa, nuqtali vergulni qo'ymasa ham bo'ladi — JavaScript uni «yashirin» nuqtali vergul deb hisoblaydi. Bu **ASI** (Automatic Semicolon Insertion, nuqtali vergulni avtomatik qo'yish). Lekin «ko'p hollarda» — «har doim» degani emas: satr `+` bilan tugasa, ifoda tugallanmagan deb hisoblanadi va nuqtali vergul qo'yilmaydi."),
            ("code", {
                "files": {'index.html': '<p>ASI.</p>'},
                "code": '''alert('Salom')
alert('Dunyo')

alert(3 +
1
+ 2)''',
                "out": '''[alert] Salom
[alert] Dunyo
[alert] 6''',
            }),

            ('h', 'ASI qachon xato keltiradi'),
            ('p', "Ba'zan JavaScript kerakli joyda nuqtali vergulni «unutadi». Masalan qator `[` bilan boshlansa, dvigatel oldingi qator bilan **qo'shib** yuboradi:"),
            ("code", {
                "run": False,
                "code": '''alert('Hello')
[1, 2].forEach(alert);

// Dvigatel buni bitta instruksiya deb ko'radi:
// alert('Hello')[1, 2].forEach(alert);''',
                "out": '''[alert] Hello
❌ TypeError: Cannot read properties of undefined (reading '2')''',
            }),
            ('warn', "Kvadrat qavs `[` yoki ochuvchi qavs `(` bilan boshlangan qatordan oldin **o'zingiz** `;` qo'ying. `alert('Hello');` deb qo'yilsa, kod to'g'ri: `Hello`, `1`, `2` chiqadi."),
            ('tip', "Dasturchilar hamjamiyatida keng tarqalgan tavsiya: instruksiyalar orasiga **doim** nuqtali vergul qo'ying — ayniqsa yangi boshlovchiga xavfsizroq."),

            ('h', 'Izohlar'),
            ('p', "**Izohlar** (comments) kod nima qilishini va nima uchun ekanini tushuntiradi; dvigatel ularni **e'tiborsiz** qoldiradi. Bir qatorli izoh `//` bilan boshlanadi (qatorning qolgan qismi izoh); ko'p qatorli izoh `/* ... */` orasida yoziladi."),
            ("code", {
                "files": {'index.html': '<p>Izohlar.</p>'},
                "code": '''/* Ko'p qatorli izoh:
   bu misol ikki xabar chiqaradi */
alert('Salom');   // bir qatorli izoh
alert('Dunyo');

/* vaqtincha o'chirib qo'yilgan kod:
alert('Bu chiqmaydi');
*/
alert('Bu chiqadi');''',
                "out": '''[alert] Salom
[alert] Dunyo
[alert] Bu chiqadi''',
            }),
            ('warn', "Ichma-ich izoh qo'llanmaydi: `/* ... /* ... */ ... */` — birinchi `*/` tashqi izohni yopadi, keyingisi kod sifatida o'qilib **SyntaxError** beradi."),
            ('tip', "Muharrirlarda qatorni tez izohga aylantirish: **Ctrl+/** (Mac: Cmd+/). Bu kurs muharririda ham ishlaydi. Izohlar ishchi kodga zarar bermaydi — minifikatsiya ularni olib tashlaydi."),
            ("code", {
                "code": '''// Chegirma narxini hisoblaymiz (aksiya: 15%)
let price = 200000;
let discount = 0.15;
let finalPrice = price * (1 - discount);
console.log(finalPrice);''',
                "out": "170000",
            }),

            ('summary', [
                "Instruksiyalar `;` bilan ajratiladi; har birini alohida qatorga yozing.",
                "**ASI** — qator ko'chishini ko'pincha `;` deb hisoblaydi, lekin **har doim emas**.",
                "`[` yoki `(` bilan boshlangan qatordan oldin `;` qo'yish xavfsiz.",
                "Izohlar: `//` — bir qatorli, `/* ... */` — ko'p qatorli; dvigatel ularni e'tiborsiz qoldiradi.",
                "Ichma-ich `/* */` izoh qo'llanmaydi.",
            ]),
        ],
        "exercises": [
            ("Instruksiyalar bir-biridan qaysi belgi bilan ajratiladi?", [';', 'nuqtali vergul']),
            ("Qator ko'chishini avtomatik `;` deb hisoblash qanday ataladi (3 harf)?", ['ASI']),
            ("Bir qatorli izoh qaysi belgi bilan boshlanadi?", ['//']),
            ("Ko'p qatorli izoh qanday ochiladi?", ['/*']),
            ("`[` bilan boshlangan qatordan oldin nima qo'yish xavfsiz?", [';', 'nuqtali vergul']),
        ],
        "quiz": [
            ('Instruksiya nima?', ['Amal bajaradigan sintaktik konstruksiya yoki buyruq', 'Izoh', "O'zgaruvchi nomi", 'HTML teg'], "Buyruq."),
            ('Instruksiyalar odatda nima bilan ajratiladi?', ['Nuqtali vergul ;', 'Vergul ,', 'Nuqta .', 'Ikki nuqta :'], "Nuqtali vergul."),
            ('ASI nima?', ["Nuqtali vergulni avtomatik qo'yish", 'Avtomatik sintaksis tekshiruvi', 'Asinxron skript', 'Massiv metodi'], "Auto semicolon."),
            ('Qator ko\'chishi har doim `;` ni bildiradimi?', ["Yo'q — ko'p hollarda, lekin har doim emas", 'Ha, har doim', 'Hech qachon', "Faqat Chrome'da"], "Har doim emas."),
            ("`alert(3 +` [qator] `1` [qator] `+ 2)` natijasi?", ['6', '3', '4', 'Xato'], "Ifoda tugallanmagan — davom etadi."),
            ("`alert('Hello')` keyin yangi qatorda `[1,2].forEach(alert)` — nuqtali vergulsiz?", ['Hello, keyin xato', 'Hello, 1, 2', '1, 2', 'Xato yo\'q'], "[ bilan qo'shilib ketadi."),
            ('Bir qatorli izoh belgisi?', ['//', '/* */', '#', '--'], "Ikki qiya chiziq."),
            ("Ichma-ich `/* */` izoh?", ["Qo'llanmaydi — SyntaxError", 'Ishlaydi', 'Faqat strict rejimda', 'Ogohlantirish beradi'], "Birinchi */ yopadi."),
        ],
    },
]

HOMEWORK = [
    "1) Uch `alert` ni alohida qatorlarda, har birini `;` bilan tugatib yozing.",
    "2) `[` bilan boshlangan qatordan oldin `;` qo'ymay, xatoni konsolda ko'ring; keyin tuzating.",
    "3) Kodingizga bir qatorli va ko'p qatorli izoh qo'shing.",
]

EXTRA = [
    ("Qator ko'chishini `;` deb talqin qilish nima deyiladi?", ['ASI', 'DOM', 'JSON', 'API'], "Automatic Semicolon Insertion."),
    ('Ko\'p qatorli izoh qanday yopiladi?', ['*/', '//', '-->', '*)'], "Yulduz-chiziq."),
    ("Izohlarni ishchi koddan kim olib tashlaydi?", ['Minifikatsiya vositalari', 'Brauzer', 'Dvigatel', 'Foydalanuvchi'], "Minifikatsiya."),
    ("Muharrirda qatorni tez izoh qilish?", ['Ctrl+/', 'Ctrl+S', 'Ctrl+Z', 'Ctrl+C'], "Comment toggle."),
    ('Izohlar dastur ishiga ta\'sir qiladimi?', ["Yo'q — e'tiborsiz qoldiriladi", 'Ha, sekinlashtiradi', 'Ha, xato beradi', 'Faqat strictda'], "E'tiborsiz."),
]
