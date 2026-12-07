"""29-mavzu: Standart kutubxona (collections, datetime, re).

STYLE = 2. Manbalar: Python hujjati (collections, datetime, zoneinfo, re, argparse, sqlite3), Lutz (6-nashr) 37-bob qisman.
"""

STYLE = 2

TOPIC = {
    "id": 29,
    "group": "4-daraja: Professional Python",
    "title": "Standart kutubxona: collections, vaqt, re",
    "emoji": "🧳",
    "description": "Counter, defaultdict, deque, vaqt mintaqalari bilan sana, regulyar ifodalar va sqlite3 bilan tanishuv.",
}

LESSONS = [
    {
        "id": "29.1",
        "title": "collections: Counter, defaultdict, deque",
        "body": [
            ("p", "`collections` — kundalik masalalar uchun tayyor, tez to'plamlar."),
            ("h", "Counter — sanovchi"),
            ("code", {
                "code": '''from collections import Counter

c = Counter("banan mangal")
print(c["a"], c["yoq"], c.most_common(2))
savdo = Counter({"non": 10, "sut": 3})
savdo.update(["non", "non", "choy"])
print(dict(savdo), savdo.total())
ombor = Counter(non=5, sut=3)
print(ombor - Counter(non=2, sut=3), Counter("olma") & Counter("mola") == Counter("olma"))''',
                "out": '''4 0 [('a', 4), ('n', 3)]
{'non': 12, 'sut': 3, 'choy': 1} 16
Counter({'non': 3}) True''',
                "lines": [(3, "Istalgan ketma-ketlikni sanaydi (11.3 dagi sikl o'rniga)."),
                          (4, "Yo'q kalit — xato emas, 0. `most_common(2)` — eng ko'p uchragan 2 tasi."),
                          (6, "`update` sonlarni **qo'shadi**, almashtirmaydi."),
                          (9, "Ayirish (manfiylar tashlanadi) va kesishma: bu yerda ikki so'z bir xil harflardan iborat (anagramma).")],
            }),
            ("h", "defaultdict — o'zi to'ldiradi"),
            ("code", {
                "code": '''from collections import defaultdict

guruh = defaultdict(list)
for ism, sinf in [("Ali", "9A"), ("Lola", "9B"), ("Bek", "9A")]:
    guruh[sinf].append(ism)
print(dict(guruh))
soni = defaultdict(int)
for harf in "aab":
    soni[harf] += 1
print(dict(soni), "z" in soni, soni["z"], "z" in soni)''',
                "out": '''{'9A': ['Ali', 'Bek'], '9B': ['Lola']}
{'a': 2, 'b': 1} False 0 True''',
                "lines": [(3, "Yo'q kalit so'ralsa, `list()` — bo'sh ro'yxat yaratiladi. `setdefault` kerak emas."),
                          (7, "Yo'q kalitga `int()` qiymati, ya'ni 0 beriladi."),
                          (10, "Diqqat: shunchaki **o'qish** ham kalit qo'shib qo'ydi! Tekshirish uchun `in` yoki `get`.")],
            }),
            ("h", "deque — ikki tomonli navbat"),
            ("code", {
                "code": '''from collections import ChainMap, deque

navbat = deque(["Ali", "Lola"])
navbat.append("Bek")
navbat.appendleft("VIP")
print(navbat.popleft(), navbat.pop(), list(navbat))
oxirgi = deque(maxlen=3)
for x in range(6):
    oxirgi.append(x)
print(list(oxirgi))
navbat.extend("xyz")
navbat.rotate(1)
print(list(navbat))
print(ChainMap({"til": "en"}, {"til": "uz", "tema": "oq"})["til"])''',
                "out": '''VIP Bek ['Ali', 'Lola']
[3, 4, 5]
['z', 'Ali', 'Lola', 'x', 'y']
en''',
                "lines": [(6, "Boshidan olish ham tez. Ro'yxatda `pop(0)` sekin edi (8.4)."),
                          (7, "`maxlen` — faqat oxirgi 3 tasini saqlaydi: \"oxirgi amallar\" tarixi."),
                          (12, "Aylantirish: oxirgisi boshiga o'tdi."),
                          (14, "Bir nechta lug'at ustma-ust: avval birinchisidan qidiradi (sozlamalar uchun).")],
            }),
            ("h", "heapq va bisect — tartib"),
            ("code", {
                "code": '''import heapq
from bisect import bisect, insort

vazifalar = []
for muhimlik, nom in [(3, "dam"), (1, "imtihon"), (2, "dars")]:
    heapq.heappush(vazifalar, (muhimlik, nom))
print(heapq.heappop(vazifalar), heapq.nlargest(2, [5, 1, 9, 7]))
ballar = [40, 60, 90]
insort(ballar, 75)
print(ballar, "FDCBA"[bisect([60, 70, 80, 90], 75)])''',
                "out": '''(1, 'imtihon') [9, 7]
[40, 60, 75, 90] C''',
                "lines": [(6, "Uyum: eng kichigi doim boshida — **muhimlik** navbati."),
                          (9, "Saralangan ro'yxatga tartibni buzmay qo'shish."),
                          (10, "Ball qaysi oraliqda? `bisect` o'rnini beradi — `if` zanjirisiz baho.")],
            }),
            ("summary", [
                "`Counter` — sanash, `most_common`.",
                "`defaultdict(list)` — guruhlash; o'qish ham kalit qo'shadi.",
                "`deque` — tez navbat, `maxlen`; `heapq` — muhimlik navbati.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`from collections import Counter`\n`print(Counter(\"aab\")[\"a\"])`", ["2"], 'from collections import Counter\nprint(Counter("aab")["a"])'),
            ("Natija nima?\n`from collections import deque`\n`d = deque([1, 2], maxlen=2)`\n`d.append(3)`\n`print(list(d))`", ["[2, 3]"], "from collections import deque\nd = deque([1, 2], maxlen=2)\nd.append(3)\nprint(list(d))"),
            ("Yo'q kalitga bo'sh ro'yxat beradigan lug'at: `defaultdict(____)`", ["list"]),
        ],
        "quiz": [
            ("`Counter()[\"yoq\"]`?", ["0", "KeyError", "None", "1"], "Nol."),
            ("`defaultdict(int)[\"x\"]` ni o'qish?", ["Kalitni qo'shadi", "Faqat 0 beradi", "KeyError", "None"], "Ehtiyot."),
            ("Boshidan tez olish uchun?", ["deque", "list", "tuple", "str"], "popleft."),
            ("`most_common(3)`?", ["Eng ko'p 3 ta", "Eng kam 3 ta", "Birinchi 3 ta", "3-element"], "Saralangan."),
            ("Muhimlik navbati uchun?", ["heapq", "deque", "set", "Counter"], "Eng kichigi boshida."),
            ("`deque(maxlen=5)` to'lganda?", ["Eski tomondan o'chadi", "Xato", "Kengayadi", "Qo'shilmaydi"], "Tarix."),
        ],
    },
    {
        "id": "29.2",
        "title": "Vaqt mintaqalari, regulyar ifodalar va sqlite3",
        "body": [
            ("h", "Vaqt va mintaqa"),
            ("p", "18.1 da sana bilan ishladik. Turli mamlakatdagi odamlar uchun qoida: **saqlash — UTC'da, ko'rsatish — mahalliy vaqtda**."),
            ("code", {
                "code": '''from datetime import datetime, timedelta, timezone

utc = datetime(2026, 1, 5, 9, 30, tzinfo=timezone.utc)
toshkent = timezone(timedelta(hours=5), "Toshkent")
mahalliy = utc.astimezone(toshkent)
print(utc.isoformat(), "|", mahalliy.strftime("%d.%m.%Y %H:%M %Z"))
print(utc == mahalliy, datetime.fromisoformat("2026-01-05T14:30:00+05:00") == utc)
try:
    datetime(2026, 1, 5) < utc
except TypeError as x:
    print(x)''',
                "out": '''2026-01-05T09:30:00+00:00 | 05.01.2026 14:30 Toshkent
True True
can't compare offset-naive and offset-aware datetimes''',
                "lines": [(3, "Mintaqali vaqt. Hozirgisi: `datetime.now(timezone.utc)`."),
                          (4, "O'zbekiston UTC+5. Yozgi vaqti bor mamlakatlar uchun `zoneinfo.ZoneInfo(\"Europe/London\")`."),
                          (7, "Bitta lahza, ikki ko'rinish — teng."),
                          (9, "Mintaqasiz va mintaqali vaqtni solishtirib bo'lmaydi: Python taxmin qilmaydi.")],
            }),
            ("h", "Regulyar ifodalar — re"),
            ("p", "Matndan **qolip** bo'yicha qidirish: telefon, email, sana. Qolip satrini `r\"...\"` bilan yozing (`\\d` buzilmasin)."),
            ("table", [
                ["Belgi", "Ma'nosi"],
                ["`\\d`, `\\w`, `\\s`", "Raqam; harf/raqam/_; bo'sh joy"],
                ["`.`", "Istalgan bitta belgi"],
                ["`+`, `*`, `?`, `{2,4}`", "1+; 0+; 0 yoki 1; 2 dan 4 gacha"],
                ["`[a-z]`, `[^0-9]`", "Shulardan biri; shulardan boshqa"],
                ["`^`, `$`, `\\b`", "Boshi, oxiri, so'z chegarasi"],
                ["`( )`, `(?P<nom> )`", "Guruh, nomli guruh"],
                ["`a|b`", "Yoki"],
            ]),
            ("code", {
                "code": '''import re

matn = "Ali: +998 90 123-45-67, Lola: +998 93 765-43-21. Sana 05.01.2026"
print(re.findall(r"\\+998 \\d{2} [\\d-]{9}", matn))
m = re.search(r"(?P<kun>\\d{2})\\.(?P<oy>\\d{2})\\.(?P<yil>\\d{4})", matn)
print(m["yil"], m.groups(), m.start() > 0)
print(re.sub(r"\\d{3}-\\d{2}-\\d{2}", "***-**-**", matn)[:30])
print(re.split(r"[,;\\s]+", "olma, nok;uzum  anor"))
print([bool(re.fullmatch(r"[a-z_]\\w{2,15}", s)) for s in ["ali_99", "9ali", "al"]])''',
                "out": '''['+998 90 123-45-67', '+998 93 765-43-21']
2026 ('05', '01', '2026') True
Ali: +998 90 ***-**-**, Lola: 
['olma', 'nok', 'uzum', 'anor']
[True, False, False]''',
                "lines": [(4, "`findall` — hamma mos bo'laklar. `\\+` — haqiqiy plyus belgisi."),
                          (5, "`search` — birinchisi (yoki `None`). Guruhlarga nom berdik."),
                          (7, "`sub` — almashtirish: raqamlarni yashirish."),
                          (8, "Bir nechta ajratuvchi bilan bo'lish — `str.split` qila olmaydi."),
                          (9, "`fullmatch` — **butun** matn qolipga mosmi: tekshiruv uchun shuni ishlating.")],
            }),
            ("warn", "Ikki nuqta: `.*` **ochko'z** — iloji boricha ko'p oladi; `.*?` — kam oladi. Va email/HTML'ni regulyar ifoda bilan to'liq tekshirib bo'lmaydi — oddiy qolip + tasdiqlash xati yetadi."),
            ("code", {
                "code": '''import re

html = "<b>bir</b> va <b>ikki</b>"
print(re.findall(r"<b>(.*)</b>", html))
print(re.findall(r"<b>(.*?)</b>", html))''',
                "out": '''['bir</b> va <b>ikki']
['bir', 'ikki']''',
                "lines": [(4, "Ochko'z: birinchi `<b>` dan **oxirgi** `</b>` gacha oldi."),
                          (5, "`?` bilan — eng qisqa mos kelgani.")],
            }),
            ("h", "sqlite3 — baza bitta faylda"),
            ("code", {
                "code": '''import sqlite3
from contextlib import closing

with closing(sqlite3.connect(":memory:")) as baza, baza:
    baza.execute("CREATE TABLE kitob (id INTEGER PRIMARY KEY, nom TEXT NOT NULL, narx INTEGER)")
    baza.executemany("INSERT INTO kitob (nom, narx) VALUES (?, ?)", [("Sarob", 45000), ("Kecha va kunduz", 60000)])
    izlash = "' OR 1=1 --"
    print(baza.execute("SELECT * FROM kitob WHERE nom = ?", (izlash,)).fetchall())
    for nom, narx in baza.execute("SELECT nom, narx FROM kitob WHERE narx > ? ORDER BY narx", (50000,)):
        print(nom, narx)
    print(baza.execute("SELECT COUNT(*), AVG(narx) FROM kitob").fetchone())''',
                "out": '''[]
Kecha va kunduz 60000
(2, 52500.0)''',
                "lines": [(4, "`:memory:` — xotirada; fayl nomi yozsangiz, diskda saqlanadi. `closing` yopadi, ikkinchi `baza` — tranzaksiya."),
                          (6, "Qiymatlar **`?`** orqali beriladi. f-string bilan **hech qachon** yozmang!"),
                          (8, "Hujum urinishi oddiy matn deb qabul qilindi — SQL in'eksiyasidan himoya.")],
            }),
            ("summary", [
                "Vaqtni UTC'da saqlang, mahalliyda ko'rsating.",
                "`re`: `search`, `findall`, `sub`, `split`, `fullmatch`; `r\"\"`; `.*?` — kam oladi.",
                "`sqlite3` — baza bitta faylda; qiymatlar faqat `?` bilan.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`import re`\n`print(re.findall(r\"\\d+\", \"a1b22\"))`", ["['1', '22']"], 'import re\nprint(re.findall(r"\\d+", "a1b22"))'),
            ("Butun matnni qolipga tekshiruvchi `re` funksiyasi?", ["fullmatch", "re.fullmatch"]),
            ("SQL'da qiymat o'rniga qo'yiladigan belgi (sqlite3)?", ["?"]),
        ],
        "quiz": [
            ("Vaqtni bazada qanday saqlash kerak?", ["UTC'da", "Mahalliy", "Matn bilan", "Mintaqasiz"], "Ko'rsatishda mahalliy."),
            ("`re.search` topa olmasa?", ["None", "[]", "Xato", "\"\""], "Tekshiring."),
            ("`.*` va `.*?` farqi?", ["Ochko'z va kam oluvchi", "Farqi yo'q", "Ikkinchisi xato", "Birinchisi tez"], "Eng uzun/qisqa."),
            ("Nega `r\"\\d\"`?", ["Teskari chiziq buzilmasin", "Tezlik", "Regex majburiy", "Rang uchun"], "Raw satr."),
            ("SQL'ga foydalanuvchi matni?", ["? parametri bilan", "f-string", "+ bilan", "format()"], "In'eksiya."),
            ("Mintaqali va mintaqasiz vaqtni solishtirish?", ["TypeError", "True", "False", "0"], "Taxmin qilmaydi."),
        ],
    },
]

HOMEWORK = [
    "1) Matn fayldan eng ko'p uchragan 10 so'z (`Counter`, `re`), \"to'xtash so'zlari\"ni hisobga olmasdan.",
    "2) Log qatorlaridan (`2026-01-05 14:30:01 ERROR baza: uzildi`) `re` bilan vaqt, daraja va xabarni ajrating; darajalar bo'yicha sanang.",
    "3) `sqlite3` bilan kontaktlar: jadval, qo'shish, qidirish, o'chirish — fayl bazada saqlansin.",
]

EXTRA = [
    ("Anagramma tekshirish?", ["Counter(a) == Counter(b)", "a == b", "set(a) == set(b)", "len(a) == len(b)"], "Harflar soni bilan."),
    ("`re.sub(r\"\\s+\", \" \", m)`?", ["Ortiqcha bo'shliqlarni bittaga keltiradi", "O'chiradi", "Bo'ladi", "Xato"], "Almashtirish."),
    ("`deque.rotate(1)`?", ["Oxirgisi boshiga", "Boshi o'chadi", "Saralaydi", "Teskari"], "Aylantirish."),
    ("`timezone.utc`?", ["UTC mintaqa", "Mahalliy", "Toshkent", "None"], "Nol siljish."),
    ("`bisect` nima beradi?", ["O'rnini", "Qiymatni", "Yangi ro'yxat", "Sonini"], "Saralanganda."),
    ("`sqlite3.connect(\":memory:\")`?", ["Xotirada, o'chsa yo'qoladi", "Faylda", "Serverda", "Xato"], "Sinov uchun."),
]
