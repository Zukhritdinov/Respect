"""23-mavzu: Salom, dunyo! (eski interaktiv mavzudan ko'chirilgan).

STYLE = 2. Manba: kursning o'z eski mavzusi (js-runtime.js).
Jonli misollar haqiqiy brauzerda (index.html bilan) bajariladi; markup namunalari shell blokida.
"""

STYLE = 2

TOPIC = {
    "id": 23,
    "group": "Fundamental",
    "title": "Salom, dunyo!",
    "emoji": "📘",
    "description": "Skriptni sahifada ishga tushirish: <script> tegi, eskirgan type va language atributlari, tashqi skriptlar (src) va keshlash.",
}

LESSONS = [
    {
        "id": "23.1",
        "title": "Salom, dunyo!",
        "body": [
            ('h', 'Skriptni qayerda ishga tushiramiz?'),
            ('p', "Bu qismda **JavaScript tilining o'zini** o'rganamiz. Lekin skriptni ishga tushirish uchun muhit kerak. Onlayn kurs bo'lgani uchun **brauzer** qulay tanlov. Server muhitida (Node.js) skript `node my.js` buyrug'i bilan ishga tushadi; brauzerda esa biroz boshqacha — `<script>` tegi orqali."),
            ('p', "Quyidagi jonli misolni ishga tushiring: brauzer sahifani yuqoridan pastga o'qiydi va `<script>` ga yetganda uning ichidagi kodni bajaradi."),
            ("code", {
                "files": {'index.html': '''<p>Brauzer skriptni ishga tushiradi.</p>'''},
                "code": '''console.log("JavaScript brauzerda ishlayapti!");
alert("Salom, dunyo!");''',
                "out": '''JavaScript brauzerda ishlayapti!
[alert] Salom, dunyo!''',
            }),

            ('h', "«script» tegi"),
            ('p', "JavaScript dasturini HTML hujjatning **istalgan joyiga** `<script>` tegi bilan qo'yish mumkin. Teg ichidagi kod brauzer uni qayta ishlaganda **avtomatik** bajariladi."),
            ('shell', '''<p>Skriptdan oldin...</p>

<script>
  alert("Salom, dunyo!");
</script>

<p>...Skriptdan keyin.</p>'''),
            ('p', "Brauzer avval «Skriptdan oldin» ni ko'rsatadi, so'ng `<script>` ga yetib `alert` ni bajaradi, undan keyingina «...Skriptdan keyin» paydo bo'ladi."),

            ('h', 'Zamonaviy belgilash'),
            ('p', "`<script>` tegining ba'zi atributlari bor — ular kam ishlatiladi, lekin eski kodda uchraydi:"),
            ('list', [
                "**`type`** (`<script type=\"text/javascript\">`) — HTML4 talabi edi, hozir kerak emas. Zamonaviy HTML'da uning ma'nosi o'zgargan: **modullar** uchun ishlatiladi (`type=\"module\"`, keyingi bo'limda).",
                "**`language`** — skript tilini ko'rsatishi kerak edi; JavaScript standart til bo'lgani uchun keraksiz.",
                "**`<!-- ... //-->`** izohlari — kodni `<script>` ni tushunmaydigan juda eski brauzerlardan yashirgan. Endi kerak emas; bo'lsa — juda qadimiy kod belgisi.",
            ]),

            ('h', 'Tashqi skriptlar'),
            ('p', "Agar JavaScript kodi ko'p bo'lsa, uni **alohida faylga** qo'yib, `src` atributi bilan ulash mumkin:"),
            ('shell', '''<script src="/path/to/script.js"></script>

<!-- joriy papkadan nisbiy yo'l -->
<script src="script.js"></script>
<script src="./script.js"></script>

<!-- to'liq URL (masalan CDN) -->
<script src="https://cdnjs.cloudflare.com/ajax/libs/lodash.js/4.17.21/lodash.js"></script>'''),
            ('p', "`/path/to/script.js` — sayt ildizidan absolyut yo'l; `script.js` yoki `./script.js` — joriy papkadagi fayl; to'liq URL ham bo'ladi."),

            ('h', "Bir nechta skript va alohida fayl foydasi"),
            ('p', "Bir nechta skriptni ulash uchun bir nechta teg ishlatiladi — ular **yozilgan tartibda** bajariladi. Odatda HTML ichiga faqat eng oddiy skriptlar yoziladi, murakkabroqlari alohida faylga chiqariladi."),
            ("code", {
                "files": {'index.html': '''<p>Uch skript, navbat bilan.</p>'''},
                "code": '''alert("1-skript");
alert("2-skript");
alert("3-skript");''',
                "out": '''[alert] 1-skript
[alert] 2-skript
[alert] 3-skript''',
            }),
            ('tip', "Alohida fayl foydasi — brauzer skriptni **keshda** saqlaydi. Shu skriptni ulagan boshqa sahifalar uni tarmoqdan qayta yuklamay keshdan oladi: trafik tejaladi, sahifalar tezroq yuklanadi."),

            ('h', "src bo'lsa, ichidagi kod e'tiborsiz qoldiriladi"),
            ('p', "Bitta `<script>` tegida `src` va ichki kodni **bir vaqtda** ishlatib bo'lmaydi. `src` bo'lsa, teg ichidagi kod **e'tiborsiz** qoldiriladi. Tanlang: yo tashqi skript, yo teg ichidagi kod."),
            ('shell', '''<!-- ISHLAMAYDI: src bor, ichidagi kod o'qilmaydi -->
<script src="file.js">
  alert("bu chiqmaydi!");
</script>

<!-- TO'G'RI: ikkita alohida teg -->
<script src="file.js"></script>
<script>
  alert("endi chiqadi");
</script>'''),

            ('summary', [
                "Sahifaga JavaScript `<script>` tegi bilan qo'shiladi; teg ichidagi kod avtomatik bajariladi.",
                "`type` va `language` atributlari **majburiy emas**.",
                "Tashqi fayl `<script src=\"path/to/script.js\"></script>` bilan ulanadi.",
                "Alohida fayl **keshlanadi** — tezlik va trafik tejaladi.",
                "Bitta tegda `src` va ichki kod birga ishlamaydi — `src` ustun.",
            ]),
        ],
        "exercises": [
            ("Sahifaga JavaScript qo'shadigan HTML teg nomi?", ['script', '<script>']),
            ("Tashqi skript faylini ulaydigan atribut nomi?", ['src']),
            ("Node.js'da `my.js` ni ishga tushirish buyrug'i? (ikki so'z)", ['node my.js']),
            ("Hozir majburiy bo'lmagan, HTML4'da kerak bo'lgan atribut?", ['type']),
            ("Zamonaviy HTML'da `type=\"...\"` nima uchun ishlatiladi? (bitta so'z)", ['module', 'modul', 'modullar']),
        ],
        "quiz": [
            ("Kursning bu qismida nima o'rganiladi?", ["JavaScript tilining o'zi", "Faqat brauzer API'lari", 'Faqat Node.js', 'HTML va CSS'], "Tilning o'zi."),
            ("Node.js'da skript qanday ishga tushiriladi?", ['node my.js', 'open my.js', '<script src="my.js">', 'run my.html'], "node buyrug'i."),
            ('Brauzerda JavaScript sahifaga qanday qo\'shiladi?', ['<script> tegi bilan', '<js> tegi bilan', '<code> tegi bilan', '<link rel="script">'], "script tegi."),
            ('<script> ichidagi kod qachon bajariladi?', ['Brauzer tegni qayta ishlaganda — avtomatik', 'Foydalanuvchi tugma bosganda', 'Faqat sahifa yopilganda', 'Hech qachon'], "Avtomatik."),
            ('<script> tegini HTML qayeriga qo\'yish mumkin?', ['Istalgan joyiga', 'Faqat <head> ga', 'Faqat </html> dan keyin', 'Faqat <title> ichiga'], "Istalgan joy."),
            ('type="text/javascript" hozir kerakmi?', ["Yo'q — bu HTML4 talabi edi", 'Ha, majburiy', 'Faqat tashqi skriptda', "Faqat Chrome'da"], "Keraksiz."),
            ("language atributi nima uchun kerak emas?", ['JavaScript — standart til', 'U xato beradi', 'U faqat CSS uchun', 'U eskirgan teg'], "Standart til."),
            ("Bitta tegda `src` va ichki kod birga bo'lsa?", ["Ichidagi kod e'tiborsiz qoldiriladi", 'Ikkalasi ishlaydi', 'Xato beradi', 'Faqat ichki kod ishlaydi'], "src ustun."),
        ],
    },
]

HOMEWORK = [
    "1) Oddiy HTML sahifa yozing, `<script>` ichida `alert(\"Salom!\")` chiqaring.",
    "2) JavaScript kodini alohida `app.js` faylga chiqarib, `<script src=\"app.js\">` bilan ulang.",
    "3) Ikki `<script>` tegi qo'shib, qaysi tartibda ishlashini sinab ko'ring.",
]

EXTRA = [
    ("Tashqi skript ulaydigan atribut?", ['src', 'href', 'link', 'type'], "src."),
    ("Alohida skript fayl nega foydali?", ['Brauzer uni keshda saqlaydi', 'Tezroq yoziladi', 'Rang beradi', 'Xato bermaydi'], "Keshlanadi."),
    ("<script> ichidagi eski <!-- --> izoh nima uchun edi?", ["Kodni <script>'ni tushunmaydigan eski brauzerlardan yashirish", 'Tezlik', 'SEO', 'Xato yashirish'], "Eski brauzer uchun."),
    ("Bir nechta <script> qanday tartibda bajariladi?", ['Yozilgan tartibda', 'Teskari tartibda', 'Tasodifiy', "Bir vaqtda"], "Navbat bilan."),
    ("Taklif qilinmagan, eskirgan atribut?", ['language', 'src', 'id', 'class'], "language keraksiz."),
]
