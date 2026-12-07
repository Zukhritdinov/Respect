"""12-mavzu: Comprehension'lar.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 14 va 20-boblari bilan solishtirilgan.
Qo'shilgan: o'zgaruvchi comprehension ichida qolishi; jadval ustuni, diagonali, transponirlash; qachon ishlatmaslik; `:=` bilan; generator bir martaligi.
"""

STYLE = 2

TOPIC = {
    "id": 12,
    "group": "1-daraja: Asoslar",
    "title": "Comprehension'lar",
    "emoji": "⚡",
    "description": "Ro'yxat, lug'at va to'plamni bir qatorda yasash, filtr va tanlov, jadvallar, generator ifodalari.",
}

LESSONS = [
    {
        "id": "12.1",
        "title": "List comprehension",
        "body": [
            ("p", "Ko'pincha bir ro'yxatdan boshqasini yasaymiz: har elementni o'zgartiramiz yoki keraklisini tanlaymiz. Sikl bilan bu uch qator, **list comprehension** bilan — bitta."),
            ("life", "\"Qutidagi **har bir** olmadan sharbat siqib, yangi idishga soling\" — bitta gapda: nima qilish, nimadan olish, qaysilarini."),
            ("code", {
                "code": '''sonlar = [1, 2, 3, 4, 5]
kvadratlar = []
for x in sonlar:
    kvadratlar.append(x ** 2)
print(kvadratlar)
print([x ** 2 for x in sonlar])
print([s.upper() for s in "ok"], [len(w) for w in "men kitob o'qidim".split()])''',
                "out": '''[1, 4, 9, 16, 25]
[1, 4, 9, 16, 25]
['O', 'K'] [3, 5, 7]''',
                "lines": [(2, "Eski usul: bo'sh ro'yxat, sikl, `append`."),
                          (6, "Yangi usul: \"`sonlar` dagi har `x` uchun `x ** 2`\". Avval **nima** olinishi, keyin **qayerdan**."),
                          (7, "Istalgan ketma-ketlikdan: matndan, `split` natijasidan.")],
            }),
            ("h", "Filtr: faqat keraklilari"),
            ("code", {
                "code": '''ballar = [45, 92, 67, 88, 30]
print([b for b in ballar if b >= 60])
sozlar = ["Python", "", "SQL", "  ", "Git"]
print([s.lower() for s in sozlar if s.strip()])''',
                "out": '''[92, 67, 88]
['python', 'sql', 'git']''',
                "lines": [(2, "Oxiridagi `if` — **elak**: shartdan o'tmagani tashlanadi, ro'yxat qisqaradi."),
                          (4, "`strip()` dan keyin bo'sh qolsa — yolg'on (4.2), o'tmaydi.")],
            }),
            ("h", "Tanlov: if-else boshida"),
            ("code", {
                "code": '''ballar = [45, 92, 67]
print(["o'tdi" if b >= 60 else "yiqildi" for b in ballar])
print([b if b >= 60 else 0 for b in ballar if b < 90])''',
                "out": '''['yiqildi', "o'tdi", "o'tdi"]
[0, 67]''',
                "lines": [(2, "Bu 6.3 dagi qisqa shart: har element **albatta** bitta natija beradi, uzunlik o'zgarmaydi."),
                          (3, "Ikkalasi birga: oxiridagi `if` 92 ni tashladi, boshidagi `if-else` qolganlarini o'zgartirdi.")],
            }),
            ("warn", "Joyini adashtirmang: **elak** `if` — oxirida va `else` siz; **tanlov** `if-else` — boshida va `else` shart."),
            ("h", "Sikl o'zgaruvchisi ichkarida qoladi"),
            ("code", {
                "code": '''x = "eski"
natija = [x * 2 for x in range(3)]
print(natija, x)
for x in range(3):
    pass
print(x)''',
                "out": '''[0, 2, 4] eski
2''',
                "lines": [(2, "Comprehension o'zining `x` ini ishlatadi va tashqaridagiga tegmaydi."),
                          (4, "Oddiy `for` esa tashqaridagi `x` ni **bosib ketadi**.")],
            }),
            ("h", "Jadvallar va ichma-ich"),
            ("code", {
                "code": '''jadval = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print([qator[1] for qator in jadval])
print([jadval[i][i] for i in range(3)])
print([son for qator in jadval for son in qator if son % 2])
print([[qator[i] for qator in jadval] for i in range(3)])
toza = [[0] * 3 for _ in range(2)]
toza[0][0] = 1
print(toza)''',
                "out": '''[2, 5, 8]
[1, 5, 9]
[1, 3, 5, 7, 9]
[[1, 4, 7], [2, 5, 8], [3, 6, 9]]
[[1, 0, 0], [0, 0, 0]]''',
                "lines": [(2, "Ikkinchi ustun: har qatorning 1-elementi."),
                          (3, "Bosh diagonal: (0,0), (1,1), (2,2)."),
                          (4, "Ikki `for` — oddiy ichma-ich sikl **qaysi tartibda yozilsa, shu tartibda**: avval qatorlar, keyin sonlar."),
                          (5, "Qatorlarni ustunlarga almashtirish: ichida yana comprehension."),
                          (6, "8.4 dagi tuzoqning yechimi: har qator uchun **yangi** ro'yxat.")],
            }),
            ("idea", "Bir qarashda tushunilmasa — oddiy sikl yozing. Ikkitadan ortiq `for`, murakkab shart yoki ichida `print` kerak bo'lsa, comprehension o'rinli emas."),
            ("summary", [
                "`[ifoda for x in to'plam]` — yangi ro'yxat.",
                "`... if shart]` — elak; `[a if shart else b for ...]` — tanlov.",
                "Ichidagi `x` tashqariga chiqmaydi.",
                "Jadval: `[[0] * m for _ in range(n)]`.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print([x * 10 for x in range(3)])`", ["[0, 10, 20]"], "print([x * 10 for x in range(3)])"),
            ("Natija nima? `print([x for x in range(6) if x % 2])`", ["[1, 3, 5]"], "print([x for x in range(6) if x % 2])"),
            ("Natija nima? `print([\"j\" if x % 2 == 0 else \"t\" for x in [1, 2]])`", ["['t', 'j']"], 'print(["j" if x % 2 == 0 else "t" for x in [1, 2]])'),
            ("Natija nima? `print([a + b for a in \"xy\" for b in \"12\"])`", ["['x1', 'x2', 'y1', 'y2']"], 'print([a + b for a in "xy" for b in "12"])'),
        ],
        "quiz": [
            ("`[x ** 2 for x in [1, 2, 3]]`?", ["[1, 4, 9]", "[1, 2, 3]", "14", "(1, 4, 9)"], "Har birining kvadrati."),
            ("Elak `if` qayerda yoziladi?", ["Oxirida", "Boshida", "O'rtada", "Farqi yo'q"], "else siz."),
            ("`[x if x > 0 for x in a]`?", ["SyntaxError", "Ishlaydi", "Filtrlaydi", "None"], "Boshida bo'lsa else shart."),
            ("Comprehension'dan keyin tashqi `x`?", ["O'zgarmaydi", "Oxirgi qiymat", "None", "O'chadi"], "Ichkarida qoladi."),
            ("`[n for q in j for n in q]` nima qiladi?", ["Jadvalni tekis ro'yxat qiladi", "Xato", "Transponirlaydi", "Saralaydi"], "Ikki sikl."),
            ("`[[0] * 2 for _ in range(3)]` qatorlari?", ["Alohida ro'yxatlar", "Bitta ro'yxat", "Tuple", "Xato"], "8.4 tuzog'i yo'q."),
            ("Qachon oddiy sikl yaxshi?", ["Murakkab bo'lsa", "Har doim", "Hech qachon", "Ro'yxat qisqa bo'lsa"], "O'qishli bo'lsin."),
        ],
    },
    {
        "id": "12.2",
        "title": "Lug'at, to'plam va generator ifodalari",
        "body": [
            ("h", "Dict comprehension"),
            ("code", {
                "code": '''mevalar = ["olma", "anor", "uzum"]
print({m: len(m) for m in mevalar})
narxlar = {"non": 4000, "sut": 12000, "choy": 25000}
print({k: v for k, v in narxlar.items() if v > 10000})
print({k: v * 90 // 100 for k, v in narxlar.items()})
print({v: k for k, v in {"uz": "O'zbek", "ru": "Rus"}.items()})''',
                "out": '''{'olma': 4, 'anor': 4, 'uzum': 4}
{'sut': 12000, 'choy': 25000}
{'non': 3600, 'sut': 10800, 'choy': 22500}
{"O'zbek": 'uz', 'Rus': 'ru'}''',
                "lines": [(2, "Jingalak qavs va `kalit: qiymat`."),
                          (4, "Lug'atni elakdan o'tkazish — `items()` bilan juftlab."),
                          (5, "Hamma narxga 10% chegirma: kalit o'sha, qiymat yangi."),
                          (6, "Kalit va qiymatni almashtirish. Qiymatlar takrorlansa, oxirgisi qoladi.")],
            }),
            ("h", "Set comprehension"),
            ("code", {
                "code": '''sozlar = ["Olma", "olma", "NOK", "nok", "uzum"]
print(sorted({s.lower() for s in sozlar}))
print(sorted({len(s) for s in sozlar}))''',
                "out": '''['nok', 'olma', 'uzum']
[3, 4]''',
                "lines": [(2, "Ikki nuqta yo'q — demak to'plam: takrorlar o'zi yo'qoladi.")],
            }),
            ("h", "Generator ifodasi"),
            ("p", "Kvadrat qavs o'rniga **dumaloq** qavs yozilsa, ro'yxat yasalmaydi: qiymatlar **so'ralganda** bittadan hisoblanadi. Natija darrov `sum`, `max`, `any`ga berilsa, qulay va xotira sarflamaydi:"),
            ("code", {
                "code": '''import sys

print(sum(x * x for x in range(1, 4)), max(len(s) for s in ["olma", "nok"]))
ballar = [45, 92, 67]
print(any(b < 50 for b in ballar), all(b >= 40 for b in ballar))
royxat = [x for x in range(1_000_000)]
generator = (x for x in range(1_000_000))
print(sys.getsizeof(royxat) > 1000 * sys.getsizeof(generator))''',
                "out": '''14 4
True True
True''',
                "lines": [(3, "Funksiyaning yagona argumenti bo'lsa, ortiqcha qavs kerak emas."),
                          (5, "`any` — kamida bittasi; `all` — hammasi. Javob aniq bo'lishi bilan **to'xtaydi**, qolganini hisoblamaydi."),
                          (8, "Million elementli ro'yxat xotirada turibdi, generator esa faqat \"qanday hisoblash\"ni biladi.")],
            }),
            ("code", {
                "title": "Generator bir martalik",
                "code": '''g = (x * 2 for x in range(3))
print(list(g))
print(list(g))
print(tuple(x for x in "ab"))''',
                "out": '''[0, 2, 4]
[]
('a', 'b')''',
                "lines": [(2, "Birinchi o'qishda hamma qiymatlar olindi."),
                          (3, "Ikkinchisida bo'sh: generator tugagan. Qayta kerak bo'lsa — ro'yxat yasang."),
                          (4, "`(x for x in ...)` tuple emas, generator. Tuple kerak bo'lsa — `tuple(...)`.")],
            }),
            ("h", "Bir marta hisoblab, ikki marta ishlatish"),
            ("code", {
                "code": '''kirish = [" 12 ", "", " abc", "7"]
print([int(s) for x in kirish if (s := x.strip()).isdigit()])
sozlar = ["kitob", "daftar", "kitob", "ruchka", "kitob"]
print({s: sozlar.count(s) for s in sozlar})''',
                "out": '''[12, 7]
{'kitob': 3, 'daftar': 1, 'ruchka': 1}''',
                "lines": [(2, "`:=` (7.2) tozalangan matnni `s` ga oladi; uni ham shartda, ham natijada ishlatdik."),
                          (4, "Qisqa sanash. Lekin har so'z uchun ro'yxat **qayta** o'qiladi — uzun matnda 11.3 dagi usul ancha tez.")],
            }),
            ("table", [
                ["Yozilishi", "Natija"],
                ["`[x for x in a]`", "Ro'yxat"],
                ["`{x for x in a}`", "To'plam"],
                ["`{k: v for k, v in a}`", "Lug'at"],
                ["`(x for x in a)`", "Generator (dangasa, bir martalik)"],
            ]),
            ("summary", [
                "`{k: v for ...}` — lug'at, `{x for ...}` — to'plam.",
                "`(x for ...)` — generator: xotira tejaydi, bir martalik.",
                "`any`/`all`/`sum`/`max` ga generator bering.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print({x: x * x for x in [1, 2]})`", ["{1: 1, 2: 4}"], "print({x: x * x for x in [1, 2]})"),
            ("Natija nima? `print(sum(x for x in range(5) if x % 2 == 0))`", ["6"], "print(sum(x for x in range(5) if x % 2 == 0))"),
            ("Natija nima? `print(any(x > 5 for x in [1, 9]))`", ["True"], "print(any(x > 5 for x in [1, 9]))"),
            ("Natija nima?\n`g = (x for x in [1, 2])`\n`list(g)`\n`print(list(g))`", ["[]"], "g = (x for x in [1, 2])\nlist(g)\nprint(list(g))"),
        ],
        "quiz": [
            ("`{x for x in [1, 1, 2]}`?", ["{1, 2}", "[1, 2]", "{1: 1}", "Xato"], "To'plam."),
            ("`(x for x in a)` turi?", ["generator", "tuple", "list", "set"], "Tuple emas."),
            ("Generatorni ikki marta o'qish?", ["Ikkinchisi bo'sh", "Bir xil", "Xato", "Teskari"], "Bir martalik."),
            ("Generator foydasi?", ["Xotira tejaydi", "Tartib", "Qayta o'qish", "Indeks"], "Kerak bo'lganda hisoblaydi."),
            ("`all([])`?", ["True", "False", "None", "Xato"], "Qarshi misol yo'q."),
            ("`any([])`?", ["False", "True", "None", "Xato"], "Bittasi ham yo'q."),
            ("`{v: k for k, v in d.items()}` takror qiymatda?", ["Oxirgisi qoladi", "Xato", "Birinchisi", "Ro'yxat bo'ladi"], "Kalit bitta."),
        ],
    },
]

HOMEWORK = [
    "1) 1 dan 100 gacha 3 va 5 ga bo'linadigan sonlar kvadratlari ro'yxatini bitta comprehension bilan yasang.",
    "2) Narxlar lug'atidan 10 000 dan qimmatlarini tanlab, 15% chegirma bilan yangi lug'at yasang.",
    "3) 3×4 jadvalni transponirlang (qator va ustunlarni almashtiring) — avval sikl, keyin comprehension bilan.",
    "4) Parol kuchli ekanini `any` va `all` bilan tekshiring: uzunligi 8+, kamida bitta raqam, kamida bitta katta harf.",
]

EXTRA = [
    ("`[c for c in \"ab\"]`?", ["['a', 'b']", "'ab'", "{'a', 'b'}", "Xato"], "Harflar."),
    ("Tanlov `if-else` joyi?", ["Boshida", "Oxirida", "Alohida qatorda", "Farqi yo'q"], "Natija ifodasida."),
    ("Lug'at comprehension belgisi?", ["kalit: qiymat", "Faqat qiymat", "Kvadrat qavs", "Yulduzcha"], "Ikki nuqta."),
    ("`sum([x for x in r])` o'rniga tejamli?", ["sum(x for x in r)", "sum{x}", "sum[x]", "r.sum()"], "Generator."),
    ("`[x for x in a if x]` nima qiladi?", ["Yolg'on qiymatlarni tashlaydi", "Hammasini oladi", "Xato", "Saralaydi"], "Rost/yolg'on."),
    ("`[[1, 2], [3]]` ni tekislash?", ["[n for q in j for n in q]", "[q for n in j]", "sum(j)", "j.flat()"], "Ikki for."),
]
