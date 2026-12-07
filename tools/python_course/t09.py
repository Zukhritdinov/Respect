"""9-mavzu: Tuple va unpacking.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 9-bobi bilan solishtirilgan.
Qo'shilgan: qavs emas, vergul tuple yasashi; namedtuple; tuple'ni "o'zgartirish"; lug'at kaliti bo'la olishi; ichma-ich unpacking.
"""

STYLE = 2

TOPIC = {
    "id": 9,
    "group": "1-daraja: Asoslar",
    "title": "Tuple va unpacking",
    "emoji": "📦",
    "description": "O'zgarmas ketma-ketlik, bitta elementli tuple tuzog'i, namedtuple, qiymatlarni ajratib olish va yulduzcha.",
}

LESSONS = [
    {
        "id": "9.1",
        "title": "Tuple — o'zgarmas ro'yxat",
        "body": [
            ("p", "**Tuple** (kortej) ro'yxatga juda o'xshaydi, lekin yaratilgach **o'zgarmaydi**."),
            ("life", "Tug'ilgan sana — kun, oy, yil — birga yuradi va hech qachon o'zgarmaydi. Uni bexosdan o'zgartirib qo'ymaslik uchun qulflab qo'yish kerak. Tuple — qulflangan ro'yxat."),
            ("code", {
                "code": '''sana = (7, 11, 2026)
ranglar = "qizil", "yashil"
print(sana[2], sana[:2], len(sana), 11 in sana)
print(type(ranglar).__name__, ranglar + ("ko'k",), (0,) * 3)
print(sana.count(7), sana.index(2026))''',
                "out": '''2026 (7, 11) 3 True
tuple ('qizil', 'yashil', "ko'k") (0, 0, 0)
1 2''',
                "lines": [(1, "Dumaloq qavs. Indeks, kesma, `len`, `in` — hammasi ro'yxatdagidek."),
                          (2, "Qavssiz ham tuple! Tuple'ni **vergul** yasaydi, qavs faqat o'qishni osonlashtiradi."),
                          (4, "`+` va `*` yangi tuple beradi, eskisini o'zgartirmaydi."),
                          (5, "Faqat ikki metodi bor: sanash va qidirish. `append`, `sort` yo'q — o'zgarmas-ku.")],
            }),
            ("h", "Bitta elementli tuple — tuzoq"),
            ("code", {
                "code": '''a = (5)
b = (5,)
c = ()
print(type(a).__name__, type(b).__name__, type(c).__name__)
narx = 5000,
print(narx)''',
                "out": '''int tuple tuple
(5000,)''',
                "lines": [(1, "Bu oddiy son: qavs matematikadagidek guruhlash xolos."),
                          (2, "**Vergul** bo'lgani uchun tuple."),
                          (5, "Adashib qo'yilgan vergul sonni tuple'ga aylantirib yubordi. Keyin `narx + 1` xato beradi — sababini topish qiyin.")],
            }),
            ("h", "O'zgartirib bo'lmaydi"),
            ("code", {
                "code": '''sana = (7, 11, 2026)
yangi = (8,) + sana[1:]
print(yangi, sana)
sana[0] = 8''',
                "out": '''(8, 11, 2026) (7, 11, 2026)''',
                "error": "TypeError: 'tuple' object does not support item assignment",
                "lines": [(2, "O'zgartirish o'rniga kerakli bo'laklardan **yangi** tuple yasaymiz — xuddi satrdagidek."),
                          (4, "To'g'ridan-to'g'ri o'zgartirishga urinish — `TypeError`.")],
            }),
            ("p", "Tuple'ning ichidagi **ro'yxat** esa o'zgaraveradi: tuple faqat \"qaysi obyektlar turibdi\" degan ro'yxatni qulflaydi, obyektlarning ichini emas:"),
            ("code", {
                "code": '''t = ([1, 2], 3)
t[0].append(99)
print(t)
xarita = {(41.3, 69.2): "Toshkent"}
print(xarita[(41.3, 69.2)])''',
                "out": '''([1, 2, 99], 3)
Toshkent''',
                "lines": [(2, "Tuple elementini almashtirmadik, o'sha ro'yxatning ichini o'zgartirdik."),
                          (4, "O'zgarmas bo'lgani uchun tuple lug'at **kaliti** bo'la oladi (11-mavzu). Ro'yxat bo'la olmaydi.")],
            }),
            ("h", "namedtuple — nomli tuple"),
            ("p", "`sana[2]` — bu yilmi, oymi? Raqamlar chalkashtiradi. `namedtuple` o'sha tuple'ning o'zi, lekin maydonlariga **nom** beradi:"),
            ("code", {
                "code": '''from collections import namedtuple

Talaba = namedtuple("Talaba", ["ism", "yosh", "sinf"])
t = Talaba("Lola", 15, "9-A")
print(t)
print(t.ism, t[1], len(t))
katta = t._replace(yosh=16)
print(katta.yosh, t.yosh)''',
                "out": '''Talaba(ism='Lola', yosh=15, sinf='9-A')
Lola 15 3
16 15''',
                "lines": [(3, "Yangi tur yaratamiz: nomi va maydonlari."),
                          (6, "Nom bilan ham, indeks bilan ham murojaat qilsa bo'ladi — u baribir tuple."),
                          (7, "`_replace` o'zgartirmaydi, **yangi** nusxa qaytaradi. Asl `t` joyida.")],
            }),
            ("table", [
                ["", "list", "tuple"],
                ["O'zgaradimi?", "Ha", "Yo'q"],
                ["Lug'at kaliti bo'ladimi?", "Yo'q", "Ha (ichi ham o'zgarmas bo'lsa)"],
                ["Odatda", "Bir xil narsalar, soni o'zgaradi: ballar", "Har o'rni o'z ma'nosiga ega: (kun, oy, yil)"],
            ]),
            ("summary", [
                "Tuple — o'zgarmas ketma-ketlik; uni **vergul** yasaydi.",
                "Bitta elementli: `(5,)`.",
                "Ichidagi ro'yxat o'zgarishi mumkin.",
                "`namedtuple` — maydonlarga nom beradi.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print(type((5)).__name__)`", ["int"], "print(type((5)).__name__)"),
            ("Bitta 5 dan iborat tuple yozing.", ["(5,)", "5,"]),
            ("Natija nima? `print((1, 2) + (3,))`", ["(1, 2, 3)"], "print((1, 2) + (3,))"),
            ("Natija nima?\n`t = ([1], 2)`\n`t[0].append(5)`\n`print(t)`", ["([1, 5], 2)"], "t = ([1], 2)\nt[0].append(5)\nprint(t)"),
        ],
        "quiz": [
            ("Tuple'ni nima yasaydi?", ["Vergul", "Qavs", "tuple so'zi", "Nuqta"], "Qavs ixtiyoriy."),
            ("`t = (1, 2); t[0] = 5`?", ["TypeError", "(5, 2)", "None", "[5, 2]"], "O'zgarmas."),
            ("`x = 10,` dan keyin `x`?", ["(10,)", "10", "Xato", "\"10,\""], "Vergul tuple yasadi."),
            ("Qaysi biri lug'at kaliti bo'la oladi?", ["(1, 2)", "[1, 2]", "{1, 2}", "Hech biri"], "O'zgarmas."),
            ("Tuple'da qaysi metod bor?", ["count", "append", "sort", "pop"], "count va index."),
            ("`t._replace(yosh=16)` nima qiladi?", ["Yangi namedtuple qaytaradi", "t ni o'zgartiradi", "Xato", "None"], "Asli qoladi."),
            ("Kun, oy, yil uchun qaysi biri tabiiyroq?", ["tuple", "list", "set", "str"], "O'zgarmas, har o'rni ma'noli."),
        ],
    },
    {
        "id": "9.2",
        "title": "Unpacking — qiymatlarni ajratib olish",
        "body": [
            ("p", "**Unpacking** — ketma-ketlikdagi qiymatlarni bir qatorda alohida nomlarga tarqatish."),
            ("life", "Uchta narsa solingan paketni ochib, har birini o'z joyiga qo'yasiz: sut — muzlatgichga, non — savatga, tuz — javonga."),
            ("code", {
                "code": '''sana = (7, 11, 2026)
kun, oy, yil = sana
print(f"{yil}-yil, {oy}-oy, {kun}-kun")
a, b = "ok"
x, y = [10, 20]
print(a, b, x + y)
x, y = y, x
print(x, y)''',
                "out": '''2026-yil, 11-oy, 7-kun
o k 30
20 10''',
                "lines": [(2, "Chapda nechta nom bo'lsa, o'ngda shuncha qiymat bo'lishi kerak."),
                          (4, "Istalgan ketma-ketlik ochiladi: satr, ro'yxat, `range`..."),
                          (7, "Almashtirish: avval o'ng tomonda `(20, 10)` tuple yasaladi, keyin nomlarga tarqatiladi. Uchinchi o'zgaruvchi kerak emas.")],
            }),
            ("code", {
                "title": "Soni mos kelmasa",
                "code": '''kun, oy = (7, 11, 2026)''',
                "out": '''''',
                "error": "ValueError: too many values to unpack (expected 2",
                "lines": [(1, "Uch qiymat, ikki nom. Python qaysi birini tashlashni bilmaydi — xato.")],
            }),
            ("h", "Yulduzcha — \"qolganlari\""),
            ("code", {
                "code": '''ballar = [95, 88, 76, 64]
birinchi, *qolgan = ballar
*boshi, oxirgi = ballar
bosh, *orta, oxir = ballar
print(birinchi, qolgan)
print(boshi, oxirgi)
print(orta)
yolgiz, *bosh_royxat = [7]
print(yolgiz, bosh_royxat)
ism, _, yosh = ("Ali", "Toshkent", 15)
print(ism, yosh)''',
                "out": '''95 [88, 76, 64]
[95, 88, 76] 64
[88, 76]
7 []
Ali 15''',
                "lines": [(2, "`*qolgan` — ortganlarining hammasini **ro'yxat** qilib oladi."),
                          (4, "Yulduzcha o'rtada ham bo'lishi mumkin, lekin bitta qatorda faqat bitta."),
                          (8, "Qolgani bo'lmasa — bo'sh ro'yxat, xato emas."),
                          (10, "Kerak bo'lmagan qiymatga `_` nomi beriladi — \"buni ishlatmayman\" degan kelishuv.")],
            }),
            ("h", "Sikllarda va ichma-ich"),
            ("p", "`enumerate` va `zip` (7.4) har qadamda tuple beradi, biz esa uni darrov ochar edik. Ichma-ich tuzilmani ham shunday ochish mumkin:"),
            ("code", {
                "code": '''talabalar = [("Ali", 85), ("Lola", 92)]
for ism, ball in talabalar:
    print(f"{ism:<6}{ball}")
for raqam, (ism, ball) in enumerate(talabalar, start=1):
    print(raqam, ism, ball)''',
                "out": '''Ali   85
Lola  92
1 Ali 85
2 Lola 92''',
                "lines": [(2, "Har element — juftlik, uni ikki nomga ochamiz."),
                          (4, "`enumerate` beradigani `(1, (\"Ali\", 85))`. Shakli qanday bo'lsa, chap tomonni ham **shunday** yozamiz — ichki qavs shart.")],
            }),
            ("h", "Bir nechta natija"),
            ("code", {
                "code": '''butun, qoldiq = divmod(17, 5)
print(butun, qoldiq)
boshi, *_, oxiri = "Samarqand"
print(boshi, oxiri)
juft = [*range(3), *"ab"]
print(juft)''',
                "out": '''3 2
S d
[0, 1, 2, 'a', 'b']''',
                "lines": [(1, "`divmod` ikki natijani tuple qilib qaytaradi: bo'linma va qoldiq. O'z funksiyalaringiz ham shunday qila oladi (13-mavzu)."),
                          (3, "`*_` — o'rtadagilari kerak emas."),
                          (5, "Yulduzcha **o'ng** tomonda teskari ish qiladi: ketma-ketlikni ochib, yangi ro'yxatga soladi.")],
            }),
            ("summary", [
                "`a, b = juftlik` — soni teng bo'lishi shart, aks holda `ValueError`.",
                "`*qolgan` — ortganlari ro'yxat bo'lib tushadi.",
                "`x, y = y, x` — almashtirish.",
                "Ichma-ich shaklni chapda ham xuddi shunday yozing.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`a, *b = [1, 2, 3]`\n`print(b)`", ["[2, 3]"], "a, *b = [1, 2, 3]\nprint(b)"),
            ("Natija nima?\n`x, y = 1, 2`\n`x, y = y, x`\n`print(x, y)`", ["2 1"], "x, y = 1, 2\nx, y = y, x\nprint(x, y)"),
            ("Natija nima?\n`a, b, *c = \"ok\"`\n`print(c)`", ["[]"], 'a, b, *c = "ok"\nprint(c)'),
            ("Natija nima?\n`(a, b), c = (1, 2), 3`\n`print(a + b + c)`", ["6"], "(a, b), c = (1, 2), 3\nprint(a + b + c)"),
        ],
        "quiz": [
            ("`a, b = [1, 2, 3]`?", ["ValueError", "a=1, b=2", "a=1, b=[2, 3]", "None"], "Soni mos emas."),
            ("`a, *b = [1]` da `b`?", ["[]", "None", "Xato", "[1]"], "Bo'sh ro'yxat."),
            ("`*a, *b = [1, 2]`?", ["SyntaxError", "Ishlaydi", "a=[1], b=[2]", "None"], "Faqat bitta yulduzcha."),
            ("`a, b = b, a` nima qiladi?", ["Qiymatlarni almashtiradi", "Xato", "Ikkalasi b bo'ladi", "Hech narsa"], "O'ng tomon avval hisoblanadi."),
            ("`_` nomi odatda?", ["Kerak bo'lmagan qiymat", "Maxfiy", "Global", "Xato"], "Kelishuv."),
            ("`[*\"ab\", 1]`?", ["['a', 'b', 1]", "['ab', 1]", "Xato", "['*ab', 1]"], "Ochib soladi."),
            ("`for i, (a, b) in enumerate(juftlar)` da ichki qavs?", ["Shart", "Ixtiyoriy", "Xato", "Faqat tuple'da"], "Shakl mos bo'lsin."),
        ],
    },
]

HOMEWORK = [
    "1) `namedtuple` bilan `Mahsulot` (nom, narx, soni) yarating. 3 ta mahsulot uchun jami qiymatni hisoblang.",
    "2) Ballar ro'yxatidan eng yuqori va eng pastini tashlab, qolganlarining o'rtachasini toping (`sorted` va yulduzcha bilan).",
    "3) Foydalanuvchi `12:45:30` ko'rinishida vaqt kiritsin; uni soat, daqiqa, soniyaga oching va jami soniyani chiqaring.",
]

EXTRA = [
    ("`()` nima?", ["Bo'sh tuple", "Bo'sh ro'yxat", "None", "Xato"], "Vergulsiz yagona holat."),
    ("`(1, 2, 3)[1:]`?", ["(2, 3)", "[2, 3]", "2", "Xato"], "Kesma ham tuple."),
    ("`a, b, *c = range(5)` da `c`?", ["[2, 3, 4]", "(2, 3, 4)", "range(2, 5)", "2"], "Doim ro'yxat."),
    ("namedtuple maydoniga murojaat?", ["t.ism", "t{ism}", "t->ism", "t(ism)"], "Nuqta bilan."),
    ("`tuple([1, 2])`?", ["(1, 2)", "[1, 2]", "Xato", "((1, 2))"], "Aylantirish."),
    ("Tuple ichidagi ro'yxatga `append`?", ["Ishlaydi", "TypeError", "Yangi tuple", "Jim turadi"], "Ro'yxat o'zgaruvchan."),
]
