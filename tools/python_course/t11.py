"""11-mavzu: Lug'atlar.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 8-bobi (Dictionaries) bilan solishtirilgan.
Qo'shilgan: lug'at yasashning boshqa yo'llari (dict(), zip, fromkeys, ** ochish); ko'rinishlar (views) jonli ekani va to'plam amallari;
1 va True kaliti; fromkeys tuzog'i; get va setdefault farqi; xavfsiz chuqur o'qish; match bilan tuzilmani o'qish.
"""

STYLE = 2

TOPIC = {
    "id": 11,
    "group": "1-daraja: Asoslar",
    "title": "Lug'atlar (dict)",
    "emoji": "📖",
    "description": "Kalit va qiymat, get, metodlar, sikllar, sanash va guruhlash, ichma-ich lug'atlar.",
}

LESSONS = [
    {
        "id": "11.1",
        "title": "Lug'at yaratish va qiymatga murojaat",
        "body": [
            ("p", "Ro'yxatda qiymatga **o'rni** bo'yicha murojaat qilamiz. Lug'atda (`dict`) esa har qiymatning o'z **nomi** — kaliti bor."),
            ("life", "Telefon kitobchasida \"17-qator\" deb emas, **ism** bo'yicha qidirasiz. Ism — kalit, raqam — qiymat."),
            ("code", {
                "code": '''talaba = {
    "ism": "Lola",
    "yosh": 15,
    "sinf": "9-A",
}
print(talaba["ism"], len(talaba))
print(talaba.get("yosh"), talaba.get("telefon"), talaba.get("telefon", "kiritilmagan"))''',
                "out": '''Lola 3
15 None kiritilmagan''',
                "lines": [(2, "`kalit: qiymat` juftligi, oralarida vergul."),
                          (6, "Kvadrat qavsda o'rin emas, **kalit** yoziladi. `len` — juftliklar soni."),
                          (7, "`get` — kalit bo'lmasa xato o'rniga `None` yoki siz bergan qiymatni qaytaradi.")],
            }),
            ("code", {
                "title": "Yo'q kalit",
                "code": '''talaba = {"ism": "Lola"}
print(talaba["telefon"])''',
                "out": '''''',
                "error": "KeyError: 'telefon'",
                "lines": [(2, "Kvadrat qavs kalit **albatta bor** deb hisoblaydi. Yo'q bo'lsa — `KeyError`.")],
            }),
            ("tip", "Kalit bo'lishi **shart** bo'lsa — `d[kalit]` (yo'qligi xato, darrov bilasiz). Bo'lmasligi ham **mumkin** bo'lsa — `d.get(kalit, standart)`."),
            ("h", "Qo'shish, o'zgartirish, o'chirish"),
            ("code", {
                "code": '''talaba = {"ism": "Lola", "yosh": 15}
talaba["yosh"] = 16
talaba["shahar"] = "Toshkent"
del talaba["ism"]
print(talaba)
print("shahar" in talaba, "Toshkent" in talaba)''',
                "out": '''{'yosh': 16, 'shahar': 'Toshkent'}
True False''',
                "lines": [(2, "Kalit bor — qiymat almashadi."),
                          (3, "Kalit yo'q — yangi juftlik qo'shiladi. Yozilishi bir xil!"),
                          (5, "Juftliklar **qo'shilgan tartibda** turadi (Python 3.7+)."),
                          (6, "`in` **kalitlarni** tekshiradi, qiymatlarni emas.")],
            }),
            ("h", "Kalit nima bo'lishi mumkin?"),
            ("code", {
                "code": '''d = {"a": 1, "a": 2, 1: "bir", True: "rost"}
print(d)
shaxmat = {(1, "e"): "oq shoh", (8, "e"): "qora shoh"}
print(shaxmat[(8, "e")])
print({[1, 2]: "x"})''',
                "out": '''{'a': 2, 1: 'rost'}
qora shoh''',
                "error": "TypeError",
                "lines": [(1, "Takror kalit — oxirgi qiymat qoladi. `1` va `True` **teng** (2.4), demak bitta kalit hisoblanadi: kalit `1` qoldi, qiymati almashdi."),
                          (3, "Tuple kalit — jadval yoki xarita uchun qulay."),
                          (5, "Ro'yxat o'zgaruvchan, kalit bo'la olmaydi.")],
            }),
            ("h", "Lug'at yasashning boshqa yo'llari"),
            ("code", {
                "code": '''a = dict(ism="Ali", yosh=20)
b = dict(zip(["non", "sut"], [4000, 12000]))
c = dict.fromkeys(["ona tili", "fizika"], 0)
print(a, b, c)
standart = {"til": "uz", "tema": "oq"}
tanlangan = {"tema": "qora"}
print(standart | tanlangan, {**standart, "shrift": 16})''',
                "out": '''{'ism': 'Ali', 'yosh': 20} {'non': 4000, 'sut': 12000} {'ona tili': 0, 'fizika': 0}
{'til': 'uz', 'tema': 'qora'} {'til': 'uz', 'tema': 'oq', 'shrift': 16}''',
                "lines": [(1, "Kalitlar oddiy nom bo'lsa, qo'shtirnoqsiz yozsa bo'ladi."),
                          (2, "Ikki ro'yxatdan lug'at (7.4)."),
                          (3, "Hamma kalitga bir xil boshlang'ich qiymat."),
                          (7, "`|` ikki lug'atni birlashtiradi, takror kalitda **o'ngdagisi** yutadi. `**` esa lug'atni yangi lug'at ichiga ochadi.")],
            }),
            ("warn", "`dict.fromkeys(kalitlar, [])` yozmang: hamma kalit **bitta** ro'yxatni ko'rsatadi (8.4 dagi tuzoq)."),
            ("summary", [
                "`{kalit: qiymat}`; `d[k]` — yo'q bo'lsa `KeyError`, `d.get(k, x)` — xavfsiz.",
                "`d[k] = v` — bor bo'lsa almashtiradi, bo'lmasa qo'shadi.",
                "`in` kalitlarni tekshiradi; kalit o'zgarmas bo'lishi shart.",
                "`d1 | d2`, `dict(zip(a, b))`, `dict.fromkeys`.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`d = {\"a\": 1}`\n`d[\"b\"] = 2`\n`print(len(d))`", ["2"], 'd = {"a": 1}\nd["b"] = 2\nprint(len(d))'),
            ("Natija nima? `print({\"x\": 5}.get(\"y\", 0))`", ["0"], 'print({"x": 5}.get("y", 0))'),
            ("Natija nima? `print({\"a\": 1} | {\"a\": 9})`", ["{'a': 9}"], 'print({"a": 1} | {"a": 9})'),
            ("Natija nima?\n`d = {\"non\": 4000}`\n`print(4000 in d)`", ["False"], 'd = {"non": 4000}\nprint(4000 in d)'),
        ],
        "quiz": [
            ("`d[\"yoq\"]`?", ["KeyError", "None", "0", "IndexError"], "get xavfsiz."),
            ("`d.get(\"yoq\")`?", ["None", "KeyError", "0", "\"\""], "Standart — None."),
            ("`\"Lola\" in {\"ism\": \"Lola\"}`?", ["False", "True", "Xato", "None"], "Kalitlar tekshiriladi."),
            ("`{\"a\": 1, \"a\": 2}`?", ["{'a': 2}", "{'a': 1}", "Xato", "{'a': [1, 2]}"], "Oxirgisi qoladi."),
            ("Kalit bo'la olmaydi?", ["[1, 2]", "(1, 2)", "\"ab\"", "7"], "O'zgaruvchan."),
            ("`d1 | d2` da takror kalit?", ["d2 niki qoladi", "d1 niki", "Xato", "Ikkalasi"], "O'ngdagi yutadi."),
            ("Juftliklar tartibi?", ["Qo'shilgan tartib", "Alifbo", "Tasodifiy", "Teskari"], "3.7+."),
        ],
    },
    {
        "id": "11.2",
        "title": "Lug'at metodlari va sikllar",
        "body": [
            ("h", "keys(), values(), items()"),
            ("code", {
                "code": '''narxlar = {"non": 4000, "sut": 12000, "choy": 25000}
for nom in narxlar:
    print(nom, end=" ")
print()
for nom, narx in narxlar.items():
    print(f"{nom:<5}{narx:>7,}")
print("Jami:", sum(narxlar.values()), "| eng qimmati:", max(narxlar, key=narxlar.get))''',
                "out": '''non sut choy 
non    4,000
sut   12,000
choy  25,000
Jami: 41000 | eng qimmati: choy''',
                "lines": [(2, "Lug'at bo'ylab oddiy sikl **kalitlarni** beradi."),
                          (5, "`items()` — kalit va qiymat juftliklari, ularni darrov ochamiz (9.2)."),
                          (6, "`,` — minglarni ajratadi (5.5)."),
                          (7, "`key=narxlar.get` — kalitlarni **qiymati** bo'yicha solishtir.")],
            }),
            ("h", "Ko'rinishlar jonli"),
            ("p", "`keys()`, `values()`, `items()` ro'yxat emas, **ko'rinish** (view) qaytaradi: lug'at o'zgarsa, ular ham o'zgaradi. Kalitlar esa to'plam kabi solishtiriladi:"),
            ("code", {
                "code": '''ombor = {"non": 5, "sut": 0}
kalitlar = ombor.keys()
ombor["choy"] = 8
print(kalitlar, list(kalitlar)[0])
yangi = {"choy": 1, "tuz": 2}
print(sorted(ombor.keys() & yangi.keys()), sorted(yangi.keys() - ombor.keys()))''',
                "out": '''dict_keys(['non', 'sut', 'choy']) non
['choy'] ['tuz']''',
                "lines": [(2, "Nusxa olinmadi — derazadan qarayapmiz."),
                          (4, "Yangi kalit ko'rinib turibdi. Indeks kerak bo'lsa, avval `list` ga aylantiriladi."),
                          (6, "Ikki lug'atning umumiy kalitlari va faqat ikkinchisida bori — 10.2 dagi amallar.")],
            }),
            ("h", "Foydali metodlar"),
            ("code", {
                "code": '''s = {"til": "uz", "tema": "oq"}
s.update({"tema": "qora", "shrift": 16})
print(s)
print(s.pop("til"), s.pop("yoq", "topilmadi"), s.popitem())
print(s)
nusxa = s.copy()
nusxa["tema"] = "kulrang"
print(s["tema"], nusxa == {"tema": "kulrang"})''',
                "out": '''{'til': 'uz', 'tema': 'qora', 'shrift': 16}
uz topilmadi ('shrift', 16)
{'tema': 'qora'}
qora True''',
                "lines": [(2, "`update` — bir nechta juftlikni qo'shadi yoki almashtiradi."),
                          (4, "`pop` olib tashlab, qiymatini qaytaradi; ikkinchi argument — yo'q bo'lgandagi javob. `popitem` — oxirgi qo'shilgan juftlik."),
                          (6, "`copy` — sayoz nusxa (8.4). `=` esa ikkinchi nom bo'lardi."),
                          (8, "Lug'atlar kalit va qiymatlari teng bo'lsa teng, tartib ahamiyatsiz.")],
            }),
            ("h", "Qiymat bo'yicha saralash"),
            ("code", {
                "code": '''ballar = {"Ali": 85, "Lola": 92, "Jasur": 78}
for orin, ism in enumerate(sorted(ballar, key=ballar.get, reverse=True), start=1):
    print(orin, ism, ballar[ism])
print(dict(sorted(ballar.items())))''',
                "out": '''1 Lola 92
2 Ali 85
3 Jasur 78
{'Ali': 85, 'Jasur': 78, 'Lola': 92}''',
                "lines": [(2, "`sorted(ballar)` kalitlarni oladi, `key=ballar.get` ularni qiymati bo'yicha solishtiradi."),
                          (4, "Juftliklarni alifbo bo'yicha saralab, qayta lug'at yasadik — tartib saqlanadi.")],
            }),
            ("h", "Tuzoq: sikl paytida o'chirish"),
            ("code", {
                "code": '''ombor = {"non": 0, "sut": 4, "choy": 0}
for nom in list(ombor):
    if ombor[nom] == 0:
        del ombor[nom]
print(ombor)
for nom in ombor:
    ombor["yangi"] = 1''',
                "out": '''{'sut': 4}''',
                "error": "RuntimeError: dictionary changed size during iteration",
                "lines": [(2, "`list(ombor)` — kalitlarning nusxasi. Nusxa bo'ylab yurib, aslidan o'chirish xavfsiz."),
                          (7, "Lug'atning o'zi bo'ylab yurayotib kalit qo'shdik — Python xato berdi. (Qiymatni almashtirish mumkin.)")],
            }),
            ("summary", [
                "Sikl kalitlarni beradi; `items()` — juftliklar.",
                "Ko'rinishlar jonli; `keys()` da `&`, `-` ishlaydi.",
                "`update`, `pop(k, standart)`, `copy`, `sorted(d, key=d.get)`.",
                "Sikl paytida kalit qo'shmang/o'chirmang — `list(d)` bo'ylab yuring.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`d = {\"a\": 1, \"b\": 2}`\n`print(sum(d.values()))`", ["3"], 'd = {"a": 1, "b": 2}\nprint(sum(d.values()))'),
            ("Natija nima? `print(list({\"x\": 1, \"y\": 2}))`", ["['x', 'y']"], 'print(list({"x": 1, "y": 2}))'),
            ("Natija nima?\n`d = {\"a\": 5}`\n`print(d.pop(\"a\"), len(d))`", ["5 0"], 'd = {"a": 5}\nprint(d.pop("a"), len(d))'),
            ("Natija nima? `print(max({\"a\": 3, \"b\": 1}, key={\"a\": 3, \"b\": 1}.get))`", ["a"], 'print(max({"a": 3, "b": 1}, key={"a": 3, "b": 1}.get))'),
        ],
        "quiz": [
            ("`for x in d:` da `x`?", ["Kalit", "Qiymat", "Juftlik", "Indeks"], "Kalitlar."),
            ("`d.items()` nima beradi?", ["(kalit, qiymat) juftliklari", "Faqat qiymatlar", "Ro'yxat", "Son"], "Ochib olinadi."),
            ("`k = d.keys()`, keyin kalit qo'shildi. `k`?", ["Yangisini ham ko'rsatadi", "Eskicha", "Xato", "Bo'sh"], "Jonli ko'rinish."),
            ("`d.pop(\"yoq\", 0)`?", ["0", "KeyError", "None", "{}"], "Standart qiymat."),
            ("Sikl paytida kalit o'chirish?", ["RuntimeError", "Xavfsiz", "Jim", "KeyError"], "`list(d)`."),
            ("`sorted(d, key=d.get)`?", ["Kalitlar, qiymati bo'yicha", "Qiymatlar", "Juftliklar", "Xato"], "Solishtirish mezoni."),
            ("`{\"a\": 1, \"b\": 2} == {\"b\": 2, \"a\": 1}`?", ["True", "False", "Xato", "None"], "Tartib ahamiyatsiz."),
        ],
    },
    {
        "id": "11.3",
        "title": "Sanash, guruhlash va ichma-ich lug'atlar",
        "body": [
            ("h", "Sanash — lug'atning mashhur vazifasi"),
            ("code", {
                "code": '''matn = "olma nok olma uzum olma nok"
soni = {}
for soz in matn.split():
    soni[soz] = soni.get(soz, 0) + 1
print(soni)
print(max(soni, key=soni.get))''',
                "out": '''{'olma': 3, 'nok': 2, 'uzum': 1}
olma''',
                "lines": [(2, "Bo'sh lug'at: so'z → necha marta."),
                          (4, "`get(soz, 0)` — ilgari uchragan bo'lsa soni, bo'lmasa 0. Ustiga 1 qo'shib yozamiz. `soni[soz] += 1` birinchi uchrashda `KeyError` berardi."),
                          (6, "Eng ko'p uchragan so'z: kalitlar qiymati bo'yicha solishtiriladi.")],
            }),
            ("tip", "Tayyor vosita: `from collections import Counter`, keyin `Counter(matn.split())`. Lekin yuqoridagi usulni tushunish muhim — u istalgan hisobga yaraydi."),
            ("h", "Guruhlash"),
            ("code", {
                "code": '''sozlar = ["olma", "anor", "nok", "ananas", "olcha"]
guruh = {}
for soz in sozlar:
    guruh.setdefault(soz[0], []).append(soz)
print(guruh)''',
                "out": '''{'o': ['olma', 'olcha'], 'a': ['anor', 'ananas'], 'n': ['nok']}''',
                "lines": [(4, "`setdefault(kalit, [])` — kalit bor bo'lsa qiymatini beradi, bo'lmasa avval `[]` ni **qo'yib**, keyin beradi. Natija — ro'yxat, unga `append` qilamiz.")],
            }),
            ("h", "Ichma-ich lug'atlar"),
            ("p", "Saytlar va ilovalar bir-biriga ma'lumotni shu ko'rinishda (JSON) yuboradi: lug'at ichida lug'at va ro'yxat."),
            ("code", {
                "code": '''odam = {
    "ism": "Aziz",
    "manzil": {"shahar": "Samarqand", "tuman": "Urgut"},
    "tillar": ["uz", "ru"],
}
print(odam["manzil"]["shahar"], odam["tillar"][-1])
odam["tillar"].append("en")
odam["manzil"]["uy"] = 12
print(odam["manzil"], len(odam["tillar"]))
print(odam.get("ish", {}).get("lavozim", "noma'lum"))''',
                "out": '''Samarqand ru
{'shahar': 'Samarqand', 'tuman': 'Urgut', 'uy': 12} 3
noma'lum''',
                "lines": [(6, "Qadam-baqadam o'qing: avval `odam[\"manzil\"]` — lug'at, undan `[\"shahar\"]`."),
                          (7, "Ichki ro'yxatni ham, ichki lug'atni ham joyida o'zgartirsa bo'ladi."),
                          (10, "Xavfsiz chuqur o'qish: `ish` yo'q bo'lsa bo'sh lug'at qaytadi, undan ikkinchi `get` xatosiz ishlaydi.")],
            }),
            ("h", "Lug'atlar ro'yxati — jadval"),
            ("code", {
                "code": '''talabalar = [
    {"ism": "Ali", "ball": 85, "guruh": "A"},
    {"ism": "Lola", "ball": 92, "guruh": "B"},
    {"ism": "Jasur", "ball": 78, "guruh": "A"},
]
guruhlar = {}
for t in talabalar:
    guruhlar.setdefault(t["guruh"], []).append(t["ball"])
for nom, ballar in guruhlar.items():
    print(nom, "o'rtacha:", sum(ballar) / len(ballar))
eng = max(talabalar, key=lambda t: t["ball"])
print("Eng yaxshi:", eng["ism"])''',
                "out": '''A o'rtacha: 81.5
B o'rtacha: 92.0
Eng yaxshi: Lola''',
                "lines": [(1, "Har element — bitta qator (talaba), kalitlar — ustun nomlari."),
                          (8, "Guruh nomi → shu guruhdagi ballar ro'yxati (guruhlash namunasi)."),
                          (11, "`lambda t: t[\"ball\"]` — har talabadan solishtiriladigan qiymatni oladi (15-mavzu).")],
            }),
            ("h", "Tuzilmani match bilan o'qish"),
            ("code", {
                "code": '''xabarlar = [
    {"tur": "matn", "matn": "Salom"},
    {"tur": "rasm", "eni": 640, "boyi": 480},
    {"tur": "video"},
]
for x in xabarlar:
    match x:
        case {"tur": "matn", "matn": m}:
            print("Matn:", m)
        case {"tur": "rasm", "eni": e, "boyi": b}:
            print("Rasm:", e, "x", b)
        case _:
            print("Noma'lum xabar")''',
                "out": '''Matn: Salom
Rasm: 640 x 480
Noma'lum xabar''',
                "lines": [(8, "6.3 dagi `match` lug'at **shaklini** ham taniydi: `tur` aynan `matn`, `matn` kaliti esa bor bo'lsin — qiymati `m` ga olinadi."),
                          (10, "Ortiqcha kalitlar xalaqit bermaydi, kerakli kalit yo'q bo'lsa — mos kelmaydi.")],
            }),
            ("summary", [
                "Sanash: `d[k] = d.get(k, 0) + 1`.",
                "Guruhlash: `d.setdefault(k, []).append(x)`.",
                "Ichma-ich: `d[\"a\"][\"b\"]`; xavfsiz — `d.get(\"a\", {}).get(\"b\")`.",
                "Lug'atlar ro'yxati — jadval; `match` lug'at shaklini taniydi.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`d = {}`\n`for c in \"aab\":`\n`    d[c] = d.get(c, 0) + 1`\n`print(d)`", ["{'a': 2, 'b': 1}"], 'd = {}\nfor c in "aab":\n    d[c] = d.get(c, 0) + 1\nprint(d)'),
            ("Natija nima?\n`d = {\"a\": {\"b\": [1, 2]}}`\n`print(d[\"a\"][\"b\"][1])`", ["2"], 'd = {"a": {"b": [1, 2]}}\nprint(d["a"]["b"][1])'),
            ("Natija nima? `print({}.get(\"x\", {}).get(\"y\", 7))`", ["7"], 'print({}.get("x", {}).get("y", 7))'),
        ],
        "quiz": [
            ("`d[k] = d.get(k, 0) + 1` nima qiladi?", ["Sanaydi", "Saralaydi", "O'chiradi", "Guruhlaydi"], "Uchrashlar soni."),
            ("`setdefault(k, [])` kalit yo'q bo'lsa?", ["[] ni qo'yib, qaytaradi", "None", "KeyError", "Faqat qaytaradi"], "get esa qo'ymaydi."),
            ("`get` va `setdefault` farqi?", ["setdefault lug'atni o'zgartiradi", "Farqi yo'q", "get o'zgartiradi", "setdefault tez"], "Qo'yib ketadi."),
            ("`odam[\"a\"][\"b\"]` da `a` yo'q bo'lsa?", ["KeyError", "None", "{}", "Jim"], "get zanjiri xavfsiz."),
            ("JSON ma'lumot Python'da odatda?", ["Lug'at va ro'yxatlar", "Faqat matn", "Set", "Tuple"], "Ichma-ich."),
            ("`case {\"tur\": \"rasm\"}` ortiqcha kalitli lug'atga?", ["Mos keladi", "Mos kelmaydi", "Xato", "Faqat bittasiga"], "Kerakligi bo'lsa yetadi."),
            ("Lug'atlar ro'yxatida eng kattasini topish?", ["max(r, key=lambda t: t[\"ball\"])", "max(r)", "r.max()", "sorted(r)[0]"], "key kerak."),
        ],
    },
]

HOMEWORK = [
    "1) Telefon kitobi: qo'shish, qidirish, o'chirish, hammasini alifbo tartibida chiqarish (`while` menyu bilan).",
    "2) Matndagi har harf necha marta uchrashini sanang va eng ko'p uchragan 3 tasini chiqaring.",
    "3) Talabalar ro'yxati (ism, fan, baho) dan har fan bo'yicha o'rtacha bahoni hisoblang.",
    "4) Ikki lug'at — eski va yangi narxlar. Qo'shilgan, o'chgan va narxi o'zgargan mahsulotlarni chiqaring.",
]

EXTRA = [
    ("`{\"a\": 1}[\"a\"]`?", ["1", "a", "KeyError", "{'a'}"], "Kalit bo'yicha."),
    ("Kalitni xavfsiz o'qish?", ["d.get(k)", "d[k]", "d.k", "d->k"], "None qaytadi."),
    ("`len({\"a\": 1, \"b\": 2})`?", ["2", "4", "1", "3"], "Juftliklar."),
    ("`d.setdefault(\"x\", []).append(1)`?", ["x → [1]", "Xato", "x → None", "Hech narsa"], "Guruhlash."),
    ("`{1: \"a\", True: \"b\"}` nechta kalit?", ["1", "2", "0", "Xato"], "1 == True."),
    ("`dict(zip(\"ab\", [1, 2]))`?", ["{'a': 1, 'b': 2}", "[('a', 1)]", "Xato", "{1: 'a', 2: 'b'}"], "Juftlab."),
]
