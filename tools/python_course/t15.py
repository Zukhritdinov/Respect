"""15-mavzu: lambda va built-in funksiyalar.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 14 va 19-boblari bilan solishtirilgan.
Qo'shilgan: bir nechta mezon bilan saralash (tuple kalit), itemgetter; map bilan bir nechta ketma-ketlik; dangasa va bir martalik natijalar;
funksiyalar lug'ati (tanlov jadvali); isinstance va type farqi.
"""

STYLE = 2

TOPIC = {
    "id": 15,
    "group": "2-daraja: Funksiyalar va modullar",
    "title": "lambda va built-in funksiyalar",
    "emoji": "🛠️",
    "description": "Bir qatorli funksiyalar, key=, map, filter, reduce va eng foydali tayyor funksiyalar.",
}

LESSONS = [
    {
        "id": "15.1",
        "title": "lambda — bir qatorli funksiya",
        "body": [
            ("p", "Ba'zan funksiya **bir marta**, bir joyda kerak bo'ladi. Uning uchun `def` yozib, nom o'ylash ortiqcha. `lambda` — nomsiz, bir qatorli funksiya."),
            ("life", "Mehmonga yo'l ko'rsatish uchun rasmiy qo'llanma yozmaysiz, qog'oz parchasiga ikki og'iz yozib berasiz. `lambda` — o'sha qog'oz parchasi."),
            ("code", {
                "code": '''def kvadrat(x):
    return x * x


kvadrat2 = lambda x: x * x
print(kvadrat(5), kvadrat2(5))
print((lambda a, b=10: a + b)(3))''',
                "out": '''25 25
13''',
                "lines": [(5, "`lambda parametrlar: ifoda`. `return` yozilmaydi — ifoda natijasi o'zi qaytadi. (Bu yerda solishtirish uchun nomladik; aslida nom kerak bo'lsa `def` yozing.)"),
                          (7, "Standart qiymat ham bo'ladi. Qavsga olib, darrov chaqirdik.")],
            }),
            ("h", "Asl joyi: key="),
            ("code", {
                "code": '''talabalar = [("Lola", 92), ("Ali", 85), ("Bek", 92)]
print(sorted(talabalar, key=lambda t: t[1]))
print(sorted(talabalar, key=lambda t: (-t[1], t[0])))
print(max(talabalar, key=lambda t: t[1])[0])
sozlar = ["olma", "Anor", "banan"]
print(sorted(sozlar, key=lambda s: s[-1]), min(sozlar, key=lambda s: s.lower()))''',
                "out": '''[('Ali', 85), ('Lola', 92), ('Bek', 92)]
[('Bek', 92), ('Lola', 92), ('Ali', 85)]
Lola
['olma', 'banan', 'Anor'] Anor''',
                "lines": [(2, "Har juftlikdan ballini oladi — ball bo'yicha saralash."),
                          (3, "**Ikki mezon**: kalit — tuple. Avval ball (manfiy — kamayish tartibida), teng bo'lsa ism bo'yicha."),
                          (4, "Eng yuqori balli talaba. Teng bo'lsa — birinchisi."),
                          (6, "Oxirgi harf bo'yicha; keyin katta-kichik harfga qaramay eng kichigi.")],
            }),
            ("h", "Shart va funksiyalar jadvali"),
            ("code", {
                "code": '''amallar = {
    "+": lambda a, b: a + b,
    "-": lambda a, b: a - b,
    "/": lambda a, b: a / b if b else "nolga bo'lib bo'lmaydi",
}
for ifoda in ["6 + 3", "6 - 3", "6 / 0"]:
    a, amal, b = ifoda.split()
    print(ifoda, "=", amallar[amal](int(a), int(b)))''',
                "out": '''6 + 3 = 9
6 - 3 = 3
6 / 0 = nolga bo'lib bo'lmaydi''',
                "lines": [(1, "Belgi → funksiya. Uzun `if/elif` zanjiri o'rniga lug'at (6.2)."),
                          (4, "Lambda ichida qisqa shart (6.3) ishlatish mumkin. `if` bloki esa mumkin emas."),
                          (8, "Lug'atdan funksiyani oldik va darrov chaqirdik.")],
            }),
            ("h", "Cheklovlari"),
            ("code", {
                "title": "Lambda ichida buyruq yozib bo'lmaydi",
                "code": '''f = lambda x: return x''',
                "syntax": "SyntaxError: invalid syntax",
                "out": "    f = lambda x: return x\n                  ^^^^^^\nSyntaxError: invalid syntax",
                "lines": [(1, "Lambda tanasi faqat bitta **ifoda**. `return`, `if:` bloki, `for:`, `=` — buyruqlar, ular sig'maydi.")],
            }),
            ("tip", "Qoida: bir qarashda tushunilmasa yoki ikki joyda kerak bo'lsa — `def`. Tayyor funksiya bo'lsa, lambda kerak emas: `key=lambda s: len(s)` emas, `key=len`."),
            ("summary", [
                "`lambda x: ifoda` — nomsiz kichik funksiya.",
                "Asl joyi — `key=` kabi argumentlar.",
                "Ikki mezon: `key=lambda t: (-t[1], t[0])`.",
                "Faqat bitta ifoda; murakkab bo'lsa — `def`.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print((lambda x: x * 3)(4))`", ["12"], "print((lambda x: x * 3)(4))"),
            ("Natija nima? `print(sorted([3, -5, 1], key=lambda x: abs(x)))`", ["[1, 3, -5]"], "print(sorted([3, -5, 1], key=lambda x: abs(x)))"),
            ("Natija nima? `print(max([\"a\", \"ccc\", \"bb\"], key=lambda s: len(s)))`", ["ccc"], 'print(max(["a", "ccc", "bb"], key=lambda s: len(s)))'),
        ],
        "quiz": [
            ("`lambda` tanasi nima bo'lishi mumkin?", ["Bitta ifoda", "Bir nechta qator", "Sikl", "return"], "Natijasi o'zi qaytadi."),
            ("`key=lambda t: (-t[1], t[0])`?", ["Ball kamayish, ism o'sish", "Ikkalasi o'sish", "Xato", "Faqat ism"], "Tuple solishtiriladi."),
            ("`key=lambda s: len(s)` o'rniga?", ["key=len", "key=len()", "key=\"len\"", "key=s.len"], "Tayyor funksiya."),
            ("Lambda'ni nomlash kerak bo'lsa?", ["def yozgan ma'qul", "Shart", "Taqiqlangan", "global kerak"], "O'qishli."),
            ("`(lambda: 7)()`?", ["7", "None", "Xato", "lambda"], "Parametrsiz."),
            ("Lambda ichida `if`?", ["Faqat qisqa shart (a if s else b)", "Blok", "Mumkin emas", "Faqat elif"], "Ifoda."),
        ],
    },
    {
        "id": "15.2",
        "title": "map, filter va reduce",
        "body": [
            ("p", "Bu funksiyalar boshqa funksiyani olib, uni **har bir** elementga qo'llaydi."),
            ("h", "map — har biriga qo'llash"),
            ("code", {
                "code": '''narxlar = ["4000", "12000", "25000"]
print(list(map(int, narxlar)), sum(map(int, narxlar)))
print(list(map(str.upper, ["a", "b"])), list(map(len, ["olma", "nok"])))
print(list(map(lambda a, b: a * b, [2, 3], [10, 20])))
print(list(map(pow, [2, 3, 4], [3, 2, 1])))''',
                "out": '''[4000, 12000, 25000] 41000
['A', 'B'] [4, 3]
[20, 60]
[8, 9, 4]''',
                "lines": [(2, "`map(funksiya, ketma-ketlik)`. Funksiya qavssiz: uni `map` o'zi chaqiradi."),
                          (4, "Ikki ro'yxat: lambda har ikkisidan bittadan oladi (`zip` kabi)."),
                          (5, "Tayyor `pow`: 2³, 3², 4¹.")],
            }),
            ("code", {
                "code": '''a, b, c = map(int, input("Uchta son: ").split())
print(a + b + c)''',
                "stdin": ["5 10 20"],
                "out": '''Uchta son: 5 10 20
35''',
                "hide": False,
                "lines": [(1, "Juda keng tarqalgan usul: qatorni bo'lamiz, har birini songa aylantiramiz, uch nomga ochamiz.")],
            }),
            ("h", "filter — tanlab olish"),
            ("code", {
                "code": '''ballar = [45, 92, 67, 30]
print(list(filter(lambda b: b >= 60, ballar)))
print(list(filter(None, [0, 5, "", "a", None, [1]])))
print(list(filter(str.isdigit, ["12", "a", "7"])))''',
                "out": '''[92, 67]
[5, 'a', [1]]
['12', '7']''',
                "lines": [(2, "Funksiya rost qaytargan elementlar qoladi."),
                          (3, "Funksiya o'rniga `None` — elementning o'zi rostmi (4.2): bo'shlar tashlandi."),
                          (4, "Tayyor metod ham bo'laveradi.")],
            }),
            ("h", "Dangasa va bir martalik"),
            ("code", {
                "code": '''m = map(int, ["1", "2"])
print(type(m).__name__)
print(list(m), list(m))
r = range(2)
print(list(r), list(r))
print([int(x) for x in ["1", "2"]])''',
                "out": '''map
[1, 2] []
[0, 1] [0, 1]
[1, 2]''',
                "lines": [(1, "`map` hali hech narsa hisoblamadi — so'ralganda bajaradi."),
                          (3, "Birinchi `list` hammasini oldi, ikkinchisiga qolmadi. `filter`, `zip`, `enumerate` ham shunday (12.2)."),
                          (5, "`range` esa qayta-qayta o'qiladi — farqi bor."),
                          (6, "Xuddi shu ish comprehension bilan: darrov ro'yxat.")],
            }),
            ("tip", "Nimani tanlash? Tayyor funksiya bo'lsa — `map(int, r)` qisqa va toza. `lambda` kerak bo'lib qolsa — comprehension odatda o'qishliroq: `[x * 2 for x in r if x > 0]`."),
            ("h", "reduce — bittaga yig'ish"),
            ("code", {
                "code": '''import math
from functools import reduce

sonlar = [2, 3, 4]
print(reduce(lambda a, b: a * b, sonlar), math.prod(sonlar))
print(reduce(lambda a, b: a if len(a) > len(b) else b, ["nok", "tarvuz", "olma"]))
print(reduce(lambda a, b: a + b, [], 100))''',
                "out": '''24 24
tarvuz
100''',
                "lines": [(5, "Avval 2 × 3 = 6, keyin 6 × 4 = 24. Ko'paytma uchun tayyor `math.prod` bor."),
                          (6, "Har qadamda uzunrog'i qoladi. Bu ham `max(..., key=len)` bilan oson."),
                          (7, "Uchinchi argument — boshlang'ich qiymat. Busiz bo'sh ro'yxatda xato chiqardi.")],
            }),
            ("summary", [
                "`map(f, r)` — har biriga; `filter(f, r)` — tanlash; natija dangasa va bir martalik.",
                "`a, b = map(int, input().split())` — keng tarqalgan.",
                "`reduce` — ketma-ket yig'ish; avval `sum`, `max`, `math.prod` ni o'ylang.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print(list(map(len, [\"a\", \"bb\"])))`", ["[1, 2]"], 'print(list(map(len, ["a", "bb"])))'),
            ("Natija nima? `print(list(filter(lambda x: x > 1, [0, 1, 2, 3])))`", ["[2, 3]"], "print(list(filter(lambda x: x > 1, [0, 1, 2, 3])))"),
            ("Natija nima? `print(sum(map(int, \"123\")))`", ["6"], 'print(sum(map(int, "123")))'),
            ("`reduce` qaysi moduldan import qilinadi?", ["functools"]),
        ],
        "quiz": [
            ("`map(int, r)` nima qaytaradi?", ["Dangasa map obyekti", "Ro'yxat", "Tuple", "Son"], "list() kerak."),
            ("`filter(None, r)`?", ["Rost qiymatlarni qoldiradi", "None larni qoldiradi", "Xato", "Bo'sh"], "Elementning o'zi."),
            ("`list(m); list(m)` (m — map)?", ["Ikkinchisi bo'sh", "Bir xil", "Xato", "Teskari"], "Bir martalik."),
            ("`map(pow, [2, 3], [3, 2])`?", ["8 va 9", "Xato", "6 va 6", "[2, 3]"], "Juft-juft."),
            ("Lambda bilan map o'rniga odatda?", ["Comprehension", "while", "reduce", "global"], "O'qishliroq."),
            ("Ko'paytma uchun tayyor?", ["math.prod", "sum", "math.mul", "reduce yagona"], "import math."),
            ("Bo'sh ro'yxatda `reduce` (boshlang'ichsiz)?", ["TypeError", "0", "None", "[]"], "Uchinchi argument."),
        ],
    },
    {
        "id": "15.3",
        "title": "Eng foydali built-in funksiyalar",
        "body": [
            ("p", "Python'da 70 ga yaqin tayyor funksiya bor — import shart emas. Ko'pini bilasiz, bu dars — amaliy jamlanma."),
            ("h", "Sonlar"),
            ("code", {
                "code": '''print(abs(-7), round(3.14159, 2), round(1250, -2))
print(pow(2, 10), pow(2, 10, 1000), divmod(17, 5))
print(min(4, 9, 2), max([4, 9, 2]), sum([1, 2], 100))
print(bin(10), hex(255), int("1010", 2), int("ff", 16))''',
                "out": '''7 3.14 1200
1024 24 (3, 2)
2 9 103
0b1010 0xff 10 255''',
                "lines": [(1, "`round` ning manfiy xonasi — yuzliklargacha yaxlitlash. 1250 aniq o'rtada: juft tomonga (4.3)."),
                          (2, "Uch argumentli `pow` — darajaning qoldig'i. `divmod` — bo'linma va qoldiq birga."),
                          (3, "`sum` ning ikkinchi argumenti — boshlang'ich qiymat."),
                          (4, "Ikkilik va o'n oltilik ko'rinish; teskarisi — `int(matn, asos)`.")],
            }),
            ("h", "Tekshirish: any va all"),
            ("code", {
                "code": '''parol = "Salom2026"
shartlar = {
    "uzunligi 8+": len(parol) >= 8,
    "raqam bor": any(c.isdigit() for c in parol),
    "katta harf bor": any(c.isupper() for c in parol),
    "faqat harf va raqam": all(c.isalnum() for c in parol),
}
print(all(shartlar.values()))
print([nom for nom, ok in {**shartlar, "belgi bor": False}.items() if not ok])''',
                "out": '''True
['belgi bor']''',
                "lines": [(4, "`any` — kamida bitta belgi raqammi? Topishi bilan to'xtaydi."),
                          (6, "`all` — hammasi shartga mosmi?"),
                          (9, "Bajarilmagan shartlar ro'yxati — foydalanuvchiga aniq xabar berish uchun.")],
            }),
            ("h", "Turlar"),
            ("code", {
                "code": '''print(type(True) is int, isinstance(True, int), isinstance(3, (int, float)))
print(callable(len), callable(5))
print(list("ab"), tuple([1]), set([1, 1]), dict(a=1))''',
                "out": '''False True True
True False
['a', 'b'] (1,) {1} {'a': 1}''',
                "lines": [(1, "`type(x) is int` — **aynan** shu turmi; `isinstance` — shu tur yoki uning avlodimi (`bool` — `int` avlodi). Odatda `isinstance` ishlatiladi, bir nechta tur ham berish mumkin."),
                          (2, "`callable` — qavs bilan chaqirsa bo'ladimi?")],
            }),
            ("h", "Belgilar, tartib va yordam"),
            ("code", {
                "code": '''print(ord("A"), chr(65), chr(1071), ord("\\n"))
print("".join(chr(ord(c) + 1) for c in "abc"))
print(list(reversed([1, 2, 3])), sorted("bca"), list(zip("ab", [1, 2])))
print("upper" in dir(str), len.__doc__)
print(repr("a\\n"), f"{'ha'!r}")''',
                "out": "65 A Я 10\nbcd\n[3, 2, 1] ['a', 'b', 'c'] [('a', 1), ('b', 2)]\nTrue Return the number of items in a container.\n'a\\n' 'ha'",
                "lines": [(1, "`ord` — belgining raqami, `chr` — raqamning belgisi (Unicode)."),
                          (2, "Har harfni bittaga surish — eng oddiy shifr."),
                          (4, "`dir` — obyektning hamma metodlari, `__doc__` — hujjati. Interaktiv rejimda `help(str.split)` yozib o'qing."),
                          (5, "`repr` — \"dasturchi ko'rinishi\": qo'shtirnoq va maxsus belgilar ko'rinadi. Xato qidirishda juda foydali.")],
            }),
            ("h", "Ko'p ma'lumotli amaliy misol"),
            ("code", {
                "code": '''from operator import itemgetter

savdo = [
    {"nom": "non", "narx": 4000, "soni": 30},
    {"nom": "sut", "narx": 12000, "soni": 5},
    {"nom": "choy", "narx": 25000, "soni": 4},
]
print(sum(s["narx"] * s["soni"] for s in savdo))
for s in sorted(savdo, key=itemgetter("soni"), reverse=True):
    print(f"{s['nom']:<6}{s['narx'] * s['soni']:>9,}")
print(any(s["soni"] < 5 for s in savdo), max(savdo, key=itemgetter("narx"))["nom"])''',
                "out": '''280000
non     120,000
sut      60,000
choy    100,000
True choy''',
                "lines": [(1, "`itemgetter(\"soni\")` — `lambda s: s[\"soni\"]` ning tayyor, tezroq varianti."),
                          (8, "Generator bilan jami tushum: oraliq ro'yxat yasalmaydi."),
                          (11, "Tugayotgan mahsulot bormi va eng qimmati qaysi?")],
            }),
            ("warn", "Bu nomlarni o'zgaruvchi qilmang: `list`, `dict`, `sum`, `max`, `min`, `id`, `type`, `input`, `str` (14.1)."),
            ("summary", [
                "Sonlar: `abs`, `round`, `pow`, `divmod`, `bin`, `hex`.",
                "`any`/`all` + generator — ixcham tekshiruv.",
                "`isinstance(x, (int, float))` — tur tekshiruvi.",
                "`ord`/`chr`, `repr`, `dir`, `help` — tadqiqot uchun.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print(divmod(20, 6))`", ["(3, 2)"], "print(divmod(20, 6))"),
            ("Natija nima? `print(all(x > 0 for x in [1, 2, -3]))`", ["False"], "print(all(x > 0 for x in [1, 2, -3]))"),
            ("Natija nima? `print(int(\"101\", 2))`", ["5"], 'print(int("101", 2))'),
            ("Natija nima? `print(chr(ord(\"a\") + 2))`", ["c"], 'print(chr(ord("a") + 2))'),
        ],
        "quiz": [
            ("`isinstance(True, int)`?", ["True", "False", "Xato", "None"], "bool — int avlodi."),
            ("`any([0, \"\", None])`?", ["False", "True", "None", "Xato"], "Hammasi yolg'on."),
            ("`round(1250, -2)`?", ["1200", "1300", "1250", "12"], "Aniq o'rtada — juft tomonga."),
            ("`hex(255)`?", ["'0xff'", "'ff'", "255", "'0b11'"], "Matn."),
            ("`repr(\"a\\n\")` nega foydali?", ["Ko'rinmas belgilar ko'rinadi", "Chiroyli", "Tez", "Tarjima"], "Xato qidirishda."),
            ("`itemgetter(\"x\")` nimaga teng?", ["lambda d: d[\"x\"]", "d.x", "x()", "\"x\""], "Kalit bo'yicha oladi."),
            ("`sum([1, 2], 100)`?", ["103", "3", "Xato", "100"], "Boshlang'ich qiymat."),
        ],
    },
]

HOMEWORK = [
    "1) Talabalar lug'atlar ro'yxatini ball bo'yicha kamayish, teng bo'lsa ism bo'yicha saralang (bitta `key` bilan).",
    "2) `input` dan kelgan sonlar qatoridan musbatlarini tanlang, kvadratga oshiring va yig'indisini toping: bir marta `map`/`filter` bilan, bir marta comprehension bilan. Qaysi biri o'qishliroq?",
    "3) Sezar shifri: `shifrla(matn, siljish)` va `och(matn, siljish)` — faqat lotin harflari suriladi, qolgani o'zgarmaydi.",
]

EXTRA = [
    ("`list(map(str, [1, 2]))`?", ["['1', '2']", "[1, 2]", "'12'", "Xato"], "Matnga."),
    ("`sorted([\"bb\", \"a\"], key=len)`?", ["['a', 'bb']", "['bb', 'a']", "[1, 2]", "Xato"], "Uzunlik bo'yicha."),
    ("`all([])`?", ["True", "False", "None", "Xato"], "Qarshi misol yo'q."),
    ("`(lambda *a: sum(a))(1, 2, 3)`?", ["6", "(1, 2, 3)", "Xato", "3"], "args."),
    ("`filter` natijasini ko'rish?", ["list(...)", "print yetadi", "len(...)", "str(...)"], "Dangasa."),
    ("`max([\"b\", \"A\"], key=str.lower)`?", ["b", "A", "Xato", "bA"], "Kichik harfda taqqoslandi."),
]
