"""135-mavzu: Regex: guruhlar va tanlov.

STYLE = 2. Manbalar: MDN; ECMAScript. Misollar haqiqiy brauzerda (Edge) yoki Node.js da bajarib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 135,
    "group": "Regex va xavfsizlik",
    "title": "Regex: guruhlar va tanlov",
    "emoji": "🗂️",
    "description": "Guruhlar, nomli guruhlar, ortga havola, yoki (|), matchAll, oldinga va orqaga qarash."
}

LESSONS = [
    {
        "id": "135.1",
        "title": 'Guruhlar',
        "body": [
            ("code", {
                "code": 'const m = "Sana: 2026-11-26".match(/(\\d{4})-(\\d{2})-(\\d{2})/);\nconsole.log(m[0], m[1], m[2], m[3], m.length);\n\nconst { groups } = "2026-11-26".match(/(?<yil>\\d{4})-(?<oy>\\d{2})-(?<kun>\\d{2})/);\nconsole.log(groups.kun, groups.oy, { ...groups });\n\nconsole.log("http://a.uz".match(/(https?):\\/\\/(?:www\\.)?([\\w.]+)/).slice(1));\nconsole.log("12".match(/(\\d)(\\.\\d)?/)[2]);',
                "out": '''2026-11-26 2026 11 26 4
26 11 { yil: '2026', oy: '11', kun: '26' }
[ 'http', 'a.uz' ]
undefined''',
                "lines": [(2, '`m[0]` — butun topilma, keyin har qavs. Guruhlar **ochiluvchi qavs** tartibida raqamlanadi.'), (4, "`(?<nom>...)` — nomli guruh: kod o'qilishi oson, tartibga bog'liq emas."), (7, '`(?:...)` — faqat guruhlash uchun, natijaga kirmaydi.'), (8, 'Ixtiyoriy guruh topilmasa — `undefined`.')],
            }),
            ('h', 'matchAll — hammasi, guruhlari bilan'),
            ("code", {
                "code": 'const jurnal = "12:30 kirdi Ali\\n14:05 chiqdi Vali\\n";\n\nfor (const { groups: g, index } of jurnal.matchAll(/(?<vaqt>\\d\\d:\\d\\d) (?<amal>\\w+) (?<ism>\\w+)/g)) {\n  console.log(index, g.ism, g.amal, g.vaqt);\n}\nconsole.log(jurnal.match(/(\\d\\d):(\\d\\d)/g));\nconst sana = "a=1&b=2";\nconsole.log(Object.fromEntries([...sana.matchAll(/(\\w)=(\\w)/g)].map((m) => [m[1], m[2]])));',
                "out": '''0 Ali kirdi 12:30
16 Vali chiqdi 14:05
[ '12:30', '14:05' ]
{ a: '1', b: '2' }''',
                "lines": [(3, "`g` bayrog'i shart. Natija — iterator (81), har biri to'liq topilma."), (6, 'Solishtiring: `match` + `g` guruhlarni **bermaydi**, faqat butun topilmalar.'), (8, 'Guruhlardan obyekt yasash.')],
            }),
            ('h', 'Yoki va ortga havola'),
            ("code", {
                "code": 'console.log("rasm.png foto.jpeg hujjat.pdf".match(/\\w+\\.(?:png|jpe?g|webp)/g));\nconsole.log(/^(?:[01]\\d|2[0-3]):[0-5]\\d$/.test("23:59"), /^(?:[01]\\d|2[0-3]):[0-5]\\d$/.test("24:00"));\nconsole.log(`"u\'zi" \'bo"r\'`.match(/(["\']).*?\\1/g));\nconsole.log("bu bu juda juda yaxshi".match(/\\b(\\w+) \\1\\b/g));',
                "out": '''[ 'rasm.png', 'foto.jpeg' ]
true false
[ `"u'zi"`, `'bo"r'` ]
[ 'bu bu', 'juda juda' ]''',
                "lines": [(1, '`|` — yoki. Qavs bilan chegaralang: busiz `a|b.png` "a" yoki "b.png" degani.'), (2, 'Soat: 00–19 yoki 20–23. Mantiqni qolipda ifodaladik.'), (3, "`\\1` — birinchi guruhda **nima topilgan bo'lsa**, aynan o'sha: qaysi qo'shtirnoq ochilgan bo'lsa, o'shasi yopsin."), (4, "Takror yozilgan so'zlarni topish.")],
            }),
            ('h', 'Oldinga va orqaga qarash'),
            ("code", {
                "code": 'const s = "narxi 45000 so\'m, 20 dollar, $15";\nconsole.log(s.match(/\\d+(?= so\'m)/g), s.match(/(?<=\\$)\\d+/g));\nconsole.log(s.match(/\\b\\d+\\b(?! so\'m)/g));\nconsole.log("1234567".replace(/\\B(?=(?:\\d{3})+$)/g, " "));\nconsole.log(/^(?=.*\\d)(?=.*[A-Z]).{8,}$/.test("Parol1234"), /^(?=.*\\d)(?=.*[A-Z]).{8,}$/.test("parol1234"));',
                "out": '''[ '45000' ] [ '15' ]
[ '20', '15' ]
1 234 567
true false''',
                "lines": [(2, "`(?=...)` — keyin shu bo'lsin (o'zi natijaga kirmaydi). `(?<=...)` — oldin shu bo'lsin."), (3, "`(?!...)` — keyin shu **bo'lmasin**."), (4, "Minglik ajratgich: uchta-uchta raqam oldidagi har bo'shliq joyi."), (5, 'Bir nechta shart birga: raqam bor, katta harf bor, 8 belgidan kam emas.')],
            }),
            ('summary', ["`(...)`, `(?<nom>...)`, `(?:...)`; yo'q guruh — `undefined`.", '`matchAll(/.../g)` — guruhlari bilan.', '`a|b` qavsda; `\\1` — ortga havola.', '`(?=) (?!) (?<=) (?<!)` — qarash.']),
        ],
        "exercises": [('Nomli guruh: `(?____yil>\\d{4})` — tushib qolgan belgi?', ['<']), ('Hamma topilmani guruhlari bilan beruvchi metod?', ['matchAll', 'matchAll()']), ('Birinchi guruhga ortga havola?', ['\\1'])],
        "quiz": [('`(?:...)`?', ['Natijaga kirmaydigan guruh', 'Nomli guruh', 'Izoh', 'Inkor'], 'Faqat guruhlash.'), ('`match` + `g` guruhlarni beradimi?', ["Yo'q", 'Ha', 'Nomlisini', 'Birinchisini'], 'matchAll.'), ('`(?=x)`?', ["Keyin x bo'lsin", "Oldin x bo'lsin", "x bo'lmasin", 'x ixtiyoriy'], 'Oldinga qarash.'), ('Ixtiyoriy guruh topilmasa?', ['undefined', 'null', '""', 'Xato'], "Yo'q."), ('`a|b.png` qavssiz?', ['"a" yoki "b.png"', 'a.png yoki b.png', 'Xato', 'Ikkalasi'], 'Butun qolip.'), ('`\\1` nima?', ['1-guruhda topilgan matn', '1 raqami', 'Birinchi belgi', 'Qator'], 'Ortga havola.')],
    },
]

HOMEWORK = ["1) Server jurnalidan (vaqt, IP, metod, yo'l, holat) obyektlar massivi yasang va 5xx larni sanang.", '2) `#teg` va `@ism` larni ajratib, havolaga aylantiring (xavfsiz — DOM bilan).', "3) CSV qatorini o'quvchi qolip: qo'shtirnoq ichidagi vergul ajratuvchi emas."]

EXTRA = [('Guruh raqami?', ['Ochiluvchi qavs tartibi', 'Yopiluvchi', 'Uzunlik', 'Alifbo'], 'Chapdan.'), ('Nomli guruh qayerda?', ['m.groups.nom', 'm.nom', 'm[nom]', 'm.name'], 'groups.'), ('Minus-inkor qarash?', ['(?!...)', '(?=...)', '(?:...)', '[^...]'], "Bo'lmasin."), ('matchAll uchun bayroq?', ['g', 'i', 'm', 's'], 'Shart.'), ('Qarash natijaga kiradimi?', ["Yo'q", 'Ha', 'Faqat oldinga', 'Faqat nomli'], 'Shart xolos.')]
