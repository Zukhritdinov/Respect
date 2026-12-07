"""10-mavzu: To'plamlar (set va frozenset).

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 5-bob (Sets) bilan solishtirilgan.
Qo'shilgan: update'ga matn berish tuzog'i; xeshlanuvchanlik; tartibni saqlab takrorni olib tashlash; amal va metod farqi.
Natijalar barqaror bo'lishi uchun matnli set'lar `sorted` bilan chiqariladi.
"""

STYLE = 2

TOPIC = {
    "id": 10,
    "group": "1-daraja: Asoslar",
    "title": "To'plamlar: set va frozenset",
    "emoji": "🎯",
    "description": "Takrorlanmas qiymatlar, tez tekshirish, birlashma va kesishma, qism to'plam, o'zgarmas frozenset.",
}

LESSONS = [
    {
        "id": "10.1",
        "title": "set — takrorlanmas qiymatlar to'plami",
        "body": [
            ("p", "**set** (to'plam) ro'yxatga o'xshaydi, lekin uchta farqi bor: takrorlanish **yo'q**, tartib **yo'q**, \"bormi?\" degan savolga javob **juda tez**."),
            ("life", "Sinfdagilardan qaysi shaharga borganini so'radingiz: Toshkent, Samarqand, Toshkent, Buxoro, Samarqand... Sizga har shahar **bir marta** kerak — kim nechanchi bo'lib aytgani muhim emas."),
            ("code", {
                "code": '''shaharlar = {"Toshkent", "Samarqand", "Toshkent", "Buxoro"}
print(len(shaharlar), sorted(shaharlar))
harflar = set("banan")
print(sorted(harflar))
print(type({}).__name__, type(set()).__name__)''',
                "out": '''3 ['Buxoro', 'Samarqand', 'Toshkent']
['a', 'b', 'n']
dict set''',
                "lines": [(1, "Jingalak qavs. Toshkent ikki marta yozildi, lekin bittasi qoldi."),
                          (2, "Set'ni chiqarsak, tartibi har safar boshqacha bo'lishi mumkin. Shuning uchun `sorted` bilan ro'yxatga aylantirdik."),
                          (3, "`set()` istalgan ketma-ketlikdan to'plam yasaydi: matndan — takrorlanmas harflar."),
                          (5, "Tuzoq: `{}` — bo'sh **lug'at** (11-mavzu). Bo'sh to'plam faqat `set()`.")],
            }),
            ("code", {
                "title": "Indeks yo'q",
                "code": '''s = {1, 2, 3}
print(s[0])''',
                "out": '''''',
                "error": "TypeError: 'set' object is not subscriptable",
                "lines": [(2, "Tartib bo'lmagani uchun \"birinchi element\" degan tushuncha ham yo'q. Elementlarni `for` bilan ko'rib chiqsa bo'ladi.")],
            }),
            ("h", "Qo'shish va o'chirish"),
            ("code", {
                "code": '''teglar = {"python"}
teglar.add("sql")
teglar.add("python")
teglar.update(["git", "html"])
teglar.discard("java")
teglar.remove("html")
print(sorted(teglar))
xato = set()
xato.update("ab")
xato.add("cd")
print(sorted(xato))''',
                "out": '''['git', 'python', 'sql']
['a', 'b', 'cd']''',
                "lines": [(3, "Allaqachon bor — hech narsa o'zgarmaydi, xato ham yo'q."),
                          (4, "`update` — bir nechta elementni birdan qo'shadi."),
                          (5, "`discard` — bo'lsa o'chiradi, bo'lmasa **jim** turadi."),
                          (6, "`remove` — bo'lmasa `KeyError` beradi."),
                          (9, "Tuzoq: `update` ga matn bersangiz, u **harflarga** ajraladi."),
                          (10, "`add` esa matnni bitta element qilib qo'shadi.")],
            }),
            ("h", "Eng katta kuchi: tez tekshirish"),
            ("p", "`x in royxat` ro'yxatni boshidan oxirigacha ko'radi. `x in toplam` esa hajmidan qat'i nazar deyarli bir zumda javob beradi. Millionta elementda o'lchaymiz:"),
            ("code", {
                "code": '''import time

royxat = list(range(1_000_000))
toplam = set(royxat)


def vaqt(qayerda):
    boshi = time.perf_counter()
    for _ in range(20):
        999_999 in qayerda
    return time.perf_counter() - boshi


print("set kamida 100 baravar tez:", vaqt(royxat) > 100 * vaqt(toplam))''',
                "out": '''set kamida 100 baravar tez: True''',
                "lines": [(7, "Kichik funksiya: berilgan to'plamda 20 marta qidirib, vaqtini o'lchaydi (funksiyalar — 13-mavzu)."),
                          (10, "Eng oxirgi element: ro'yxat uchun eng yomon holat — hammasini ko'rib chiqadi.")],
            }),
            ("h", "Takrorlarni olib tashlash"),
            ("code", {
                "code": '''ballar = [5, 3, 5, 4, 3, 5]
print(sorted(set(ballar)), len(set(ballar)), "xil baho")
tartibli = []
korildi = set()
for b in ballar:
    if b not in korildi:
        korildi.add(b)
        tartibli.append(b)
print(tartibli)''',
                "out": '''[3, 4, 5] 3 xil baho
[5, 3, 4]''',
                "lines": [(2, "Eng qisqa yo'l, lekin asl tartib yo'qoladi."),
                          (4, "Tartib kerak bo'lsa: \"ko'rilganlar\" to'plami — tez tekshirish uchun."),
                          (8, "Birinchi marta uchraganini qo'shamiz — tartib saqlandi.")],
            }),
            ("summary", [
                "`{1, 2}` yoki `set(...)`; bo'sh to'plam — `set()`.",
                "Takror yo'q, tartib yo'q, indeks yo'q.",
                "`add` — bitta, `update` — bir nechta; `discard` jim, `remove` — `KeyError`.",
                "`in` ro'yxatdagidan ancha tez.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print(len({1, 2, 2, 3, 3, 3}))`", ["3"], "print(len({1, 2, 2, 3, 3, 3}))"),
            ("Bo'sh to'plamni qanday yaratamiz?", ["set()"]),
            ("Natija nima? `print(sorted(set(\"salom\")))`", ["['a', 'l', 'm', 'o', 's']"], 'print(sorted(set("salom")))'),
            ("Element bo'lmasa ham xato bermaydigan o'chirish metodi?", ["discard", "discard()"]),
        ],
        "quiz": [
            ("`type({})`?", ["dict", "set", "list", "tuple"], "Bo'sh lug'at."),
            ("`s = {1, 2}; s.add(2)`?", ["Hech narsa o'zgarmaydi", "Xato", "{1, 2, 2}", "{2}"], "Takror yo'q."),
            ("`s.update(\"ab\")` nima qo'shadi?", ["'a' va 'b'", "'ab'", "Xato", "Hech narsa"], "Harflarga ajraladi."),
            ("`s[0]`?", ["TypeError", "Birinchi element", "None", "0"], "Indeks yo'q."),
            ("Millionta elementda \"bormi?\" tekshiruvi uchun?", ["set", "list", "tuple", "str"], "Deyarli bir zumda."),
            ("`remove` yo'q elementga?", ["KeyError", "Jim", "None", "ValueError"], "discard jim."),
            ("Set'ni chiqarganda tartib?", ["Kafolatlanmagan", "Qo'shilgan tartib", "Alifbo", "Teskari"], "`sorted` ishlating."),
        ],
    },
    {
        "id": "10.2",
        "title": "Set amallari va frozenset",
        "body": [
            ("p", "Set'lar matematikadagi to'plamlar kabi. Ikki to'garakni solishtiramiz:"),
            ("table", [
                ["Amal", "Belgi", "Metod", "Ma'nosi"],
                ["Birlashma", "`a | b`", "`a.union(b)`", "Birida bo'lsa ham"],
                ["Kesishma", "`a & b`", "`a.intersection(b)`", "Ikkalasida ham"],
                ["Ayirma", "`a - b`", "`a.difference(b)`", "`a` da bor, `b` da yo'q"],
                ["Simmetrik ayirma", "`a ^ b`", "`a.symmetric_difference(b)`", "Faqat bittasida"],
            ]),
            ("code", {
                "code": '''futbol = {"Ali", "Bek", "Lola"}
shaxmat = {"Lola", "Zara"}
print("hammasi:", sorted(futbol | shaxmat))
print("ikkalasiga ham:", futbol & shaxmat)
print("faqat futbolga:", sorted(futbol - shaxmat))
print("faqat bittasiga:", sorted(futbol ^ shaxmat))
print(sorted(futbol.union(["Umid"])), len(futbol))''',
                "out": '''hammasi: ['Ali', 'Bek', 'Lola', 'Zara']
ikkalasiga ham: {'Lola'}
faqat futbolga: ['Ali', 'Bek']
faqat bittasiga: ['Ali', 'Bek', 'Zara']
['Ali', 'Bek', 'Lola', 'Umid'] 3''',
                "lines": [(3, "Lola ikkalasida ham bor, lekin natijada bir marta."),
                          (5, "Ayirmada tartib muhim: `shaxmat - futbol` boshqa natija beradi."),
                          (7, "**Metod** ro'yxatni ham qabul qiladi; `futbol | [\"Umid\"]` esa xato bergan bo'lardi. Amallar yangi to'plam qaytaradi, `futbol` o'zgarmadi.")],
            }),
            ("h", "Joyida o'zgartirish va solishtirish"),
            ("code", {
                "code": '''bilimlar = {"python", "git"}
bilimlar |= {"sql"}
bilimlar -= {"git"}
print(sorted(bilimlar))
kerakli = {"python", "sql"}
print(kerakli <= bilimlar, kerakli < bilimlar, bilimlar >= {"sql"})
print({"java"}.isdisjoint(bilimlar), {1, 2} == {2, 1})
yetishmaydi = {"python", "docker", "git"} - bilimlar
print("o'rganish kerak:", sorted(yetishmaydi))''',
                "out": '''['python', 'sql']
True False True
True True
o'rganish kerak: ['docker', 'git']''',
                "lines": [(2, "`|=` — joyida qo'shish, `-=` — joyida ayirish."),
                          (6, "`<=` — qism to'plammi (hammasi bormi)? `<` — **qat'iy** qism to'plam: teng bo'lsa `False`."),
                          (7, "`isdisjoint` — umumiy elementi yo'qmi? Tenglikda tartib ahamiyatsiz."),
                          (8, "Vakansiyaga nima yetishmaydi? Bitta ayirish bilan javob.")],
            }),
            ("h", "Set'ga nimani solsa bo'ladi?"),
            ("p", "Faqat **o'zgarmas** (xeshlanadigan) qiymatlarni: son, matn, tuple. Ro'yxat yoki boshqa set'ni solib bo'lmaydi:"),
            ("code", {
                "code": '''nuqtalar = {(0, 0), (1, 2), (0, 0)}
print(len(nuqtalar))
guruhlar = {frozenset({1, 2}), frozenset({2, 1})}
print(len(guruhlar))
print({[1, 2]})''',
                "out": '''2
1''',
                "error": "TypeError",
                "lines": [(1, "Tuple o'zgarmas — bemalol."),
                          (3, "`frozenset` — o'zgarmas set. Ikkalasi teng bo'lgani uchun bittasi qoldi."),
                          (5, "Ro'yxat o'zgaruvchan: u set ichida turganda o'zgarib qolsa, to'plam buzilardi. Shuning uchun `TypeError`.")],
            }),
            ("h", "frozenset"),
            ("code", {
                "code": '''dam_kunlari = frozenset({6, 7})
print(7 in dam_kunlari, sorted(dam_kunlari | {1}))
dam_kunlari.add(5)''',
                "out": '''True [1, 6, 7]''',
                "error": "AttributeError: 'frozenset' object has no attribute 'add'",
                "lines": [(1, "list ↔ tuple qanday bo'lsa, set ↔ frozenset ham shunday."),
                          (2, "Tekshirish va amallar ishlaydi — ular yangi to'plam beradi."),
                          (3, "O'zgartiruvchi metodlar esa yo'q.")],
            }),
            ("summary", [
                "`|` birlashma, `&` kesishma, `-` ayirma, `^` faqat bittasida.",
                "`<=` — qism to'plam; `isdisjoint` — umumiysi yo'q.",
                "Elementlar o'zgarmas bo'lishi shart.",
                "`frozenset` — o'zgarmas set.",
            ]),
        ],
        "exercises": [
            ("Natija nima? `print({1, 2, 3} & {2, 3, 4})`", ["{2, 3}"], "print({1, 2, 3} & {2, 3, 4})"),
            ("Natija nima? `print({1, 2, 3} - {2, 3, 4})`", ["{1}"], "print({1, 2, 3} - {2, 3, 4})"),
            ("Natija nima? `print({1, 2} <= {1, 2, 3})`", ["True"], "print({1, 2} <= {1, 2, 3})"),
            ("O'zgarmas to'plam turi nomi?", ["frozenset"]),
        ],
        "quiz": [
            ("`{1, 2} ^ {2, 3}`?", ["{1, 3}", "{2}", "{1, 2, 3}", "{}"], "Faqat bittasida bor."),
            ("`{1, 2} | [3]`?", ["TypeError", "{1, 2, 3}", "[1, 2, 3]", "{3}"], "Amal faqat set bilan; metod ro'yxatni ham oladi."),
            ("`{1, 2} < {1, 2}`?", ["False", "True", "Xato", "None"], "Qat'iy qism to'plam emas."),
            ("Set elementi bo'la olmaydi?", ["Ro'yxat", "Tuple", "Son", "Matn"], "O'zgaruvchan."),
            ("`a - b` va `b - a`?", ["Odatda har xil", "Doim teng", "Xato", "Bo'sh"], "Ayirmada tartib muhim."),
            ("`isdisjoint` qachon True?", ["Umumiy element yo'q", "Teng", "Qism to'plam", "Bo'sh emas"], "Kesishmaydi."),
            ("frozenset nimaga kerak?", ["Set elementi yoki lug'at kaliti bo'lishga", "Tezlikka", "Tartibga", "Saralashga"], "O'zgarmas."),
        ],
    },
]

HOMEWORK = [
    "1) Foydalanuvchi ikki gap kiritsin. Umumiy so'zlar, faqat birinchisida va faqat ikkinchisida bor so'zlarni chiqaring.",
    "2) Tashrif jurnali (ismlar ro'yxati, takrorlar bilan) berilgan: nechta turli odam kelgan va kim bir martadan ko'p kelgan?",
    "3) Vakansiya talablari va nomzod bilimlari to'plam bo'lsin: mos keladimi, nimalar yetishmaydi, necha foiz mos?",
]

EXTRA = [
    ("`set([1, 1, 2])`?", ["{1, 2}", "[1, 2]", "{1, 1, 2}", "Xato"], "Takror yo'q."),
    ("Ikkala to'plamda ham bori?", ["&", "|", "-", "^"], "Kesishma."),
    ("`discard` va `remove` farqi?", ["discard xato bermaydi", "Farqi yo'q", "remove jim", "discard hammasini o'chiradi"], "KeyError."),
    ("`len(set(\"aabb\"))`?", ["2", "4", "1", "Xato"], "a va b."),
    ("`{1, 2} == {2, 1}`?", ["True", "False", "Xato", "None"], "Tartib ahamiyatsiz."),
    ("Bo'sh to'plam?", ["set()", "{}", "[]", "()"], "{} — lug'at."),
]
