"""16-mavzu: Rekursiya.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 19-bobi (Recursive Functions) bilan solishtirilgan.
Qo'shilgan: chaqiruvlar daraxtini chuqurlik bilan chiqarish; istalgan chuqurlikdagi ro'yxat; rekursiyasiz — o'z stekimiz bilan; halqali tuzilma.
"""

STYLE = 2

TOPIC = {
    "id": 16,
    "group": "2-daraja: Funksiyalar va modullar",
    "title": "Rekursiya",
    "emoji": "🪆",
    "description": "O'zini chaqiradigan funksiya, asosiy holat, faktorial, Fibonachchi, memoizatsiya, chuqurlik chegarasi va qachon sikl afzal.",
}

LESSONS = [
    {
        "id": "16.1",
        "title": "Rekursiya nima?",
        "body": [
            ("life", "Matryoshkani ochasiz — ichida kichikrog'i, uning ichida yana kichikrog'i... Eng kichigi ochilmaydi — **to'xtaysiz**. Rekursiya ham shunday: funksiya masalani **kichikroq** qilib, o'zini qayta chaqiradi."),
            ("p", "Har rekursiyada ikki qism bo'lishi **shart**: **asosiy holat** (to'xtash) va **rekursiv qadam** (kichikroq masala)."),
            ("code", {
                "code": '''def sanash(n):
    if n == 0:
        print("Start!")
        return
    print(n)
    sanash(n - 1)


sanash(3)''',
                "out": '''3
2
1
Start!''',
                "lines": [(2, "Asosiy holat: 0 bo'lganda to'xtaymiz."),
                          (6, "Rekursiv qadam: o'sha funksiya, lekin **kichikroq** son bilan. 3 → 2 → 1 → 0.")],
            }),
            ("h", "Faktorial: qaytish yo'li"),
            ("p", "`5! = 5 × 4 × 3 × 2 × 1`. E'tibor bering: `5! = 5 × 4!`. Ya'ni `n! = n × (n−1)!`, `0! = 1`. Chaqiruvlarni chuqurligi bilan chiqaramiz:"),
            ("code", {
                "code": '''def faktorial(n, daraja=0):
    bosh = "  " * daraja
    if n <= 1:
        print(f"{bosh}faktorial({n}) = 1")
        return 1
    print(f"{bosh}faktorial({n}) = {n} * faktorial({n - 1}) ...")
    natija = n * faktorial(n - 1, daraja + 1)
    print(f"{bosh}faktorial({n}) = {natija}")
    return natija


print(faktorial(4))''',
                "out": '''faktorial(4) = 4 * faktorial(3) ...
  faktorial(3) = 3 * faktorial(2) ...
    faktorial(2) = 2 * faktorial(1) ...
      faktorial(1) = 1
    faktorial(2) = 2
  faktorial(3) = 6
faktorial(4) = 24
24''',
                "lines": [(3, "Asosiy holat `n <= 1`: 0 uchun ham, 1 uchun ham to'xtaydi. `n == 1` deb yozilsa, `faktorial(0)` hech qachon to'xtamasdi."),
                          (7, "Bu yerda funksiya **kutib turadi**: ichki chaqiruv javob bergandan keyin ko'paytiradi. Har chaqiruvning o'z `n` i bor (14.1)."),
                          (8, "Qaytish yo'li: ichkaridan tashqariga, 1 → 2 → 6 → 24.")],
            }),
            ("code", {
                "title": "Asosiy holat unutilsa",
                "code": '''def cheksiz(n):
    return cheksiz(n + 1)


cheksiz(1)''',
                "out": '''''',
                "error": "RecursionError: maximum recursion depth exceeded",
                "lines": [(2, "To'xtash yo'q, har chaqiruv xotiradan joy oladi. Python chegaraga yetganda o'zi to'xtatadi.")],
            }),
            ("h", "Ro'yxat ustida"),
            ("code", {
                "code": '''def yigindi(sonlar):
    if not sonlar:
        return 0
    birinchi, *qolgan = sonlar
    return birinchi + yigindi(qolgan)


def teskari(matn):
    return matn if len(matn) <= 1 else teskari(matn[1:]) + matn[0]


print(yigindi([3, 5, 2, 10]), teskari("salom"))''',
                "out": '''20 molas''',
                "lines": [(2, "Eng kichik masala — bo'sh ro'yxat: yig'indisi 0."),
                          (4, "\"Birinchisi va qolganlari\" — ro'yxat rekursiyasining odatiy ajratilishi (9.2)."),
                          (9, "\"Qolganining teskarisi + birinchi harf\". (Amalda `matn[::-1]` yozasiz — bu mashq uchun.)")],
            }),
            ("summary", [
                "Rekursiya — funksiya o'zini kichikroq masala bilan chaqiradi.",
                "Asosiy holat shart, aks holda `RecursionError`.",
                "Har chaqiruvning o'z lokal o'zgaruvchilari bor; natija ichkaridan qaytadi.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`def f(n):`\n`    return 0 if n == 0 else n + f(n - 1)`\n`print(f(4))`", ["10"], "def f(n):\n    return 0 if n == 0 else n + f(n - 1)\nprint(f(4))"),
            ("Natija nima?\n`def f(s):`\n`    return \"\" if not s else f(s[1:]) + s[0]`\n`print(f(\"abc\"))`", ["cba"], 'def f(s):\n    return "" if not s else f(s[1:]) + s[0]\nprint(f("abc"))'),
            ("To'xtash sharti rekursiyada nima deyiladi?", ["asosiy holat", "asosiy holat (base case)", "base case"]),
        ],
        "quiz": [
            ("Rekursiyada nima shart?", ["Asosiy holat", "Sikl", "Global", "lambda"], "To'xtash uchun."),
            ("Asosiy holat bo'lmasa?", ["RecursionError", "Cheksiz kutish", "0", "None"], "Python to'xtatadi."),
            ("Har chaqiruvdagi `n`?", ["Alohida", "Umumiy", "Global", "O'zgarmas"], "Lokal."),
            ("`faktorial(0)` nimaga teng?", ["1", "0", "Xato", "None"], "0! = 1."),
            ("Rekursiv qadam qanday bo'lishi kerak?", ["Masalani kichraytirishi", "Kattalashtirishi", "O'zgartirmasligi", "Sikl ochishi"], "Asosiy holatga yaqinlashsin."),
            ("`print` rekursiv chaqiruvdan KEYIN turgan bo'lsa?", ["Teskari tartibda chiqadi", "Bir xil tartib", "Chiqmaydi", "Xato"], "Qaytish yo'lida."),
        ],
    },
    {
        "id": "16.2",
        "title": "Fibonachchi, chegaralar va rekursiya yoki sikl",
        "body": [
            ("p", "Fibonachchi: 0, 1, 1, 2, 3, 5, 8, 13... Har son oldingi ikkitasining yig'indisi. Ta'rifi o'zi rekursiv, lekin to'g'ridan-to'g'ri yozilgani **juda sekin**. Chaqiruvlarni sanaymiz:"),
            ("code", {
                "code": '''from collections import Counter

chaqiruv = Counter()


def fib(n):
    chaqiruv[n] += 1
    return n if n < 2 else fib(n - 1) + fib(n - 2)


print([fib(i) for i in range(10)])
chaqiruv.clear()
print(fib(20), sum(chaqiruv.values()), "ta chaqiruv, fib(3):", chaqiruv[3], "marta")''',
                "out": '''[0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
6765 21891 ta chaqiruv, fib(3): 2584 marta''',
                "lines": [(7, "Har `n` uchun necha marta chaqirilganini yozib boramiz (`Counter` — sanovchi lug'at)."),
                          (8, "Ikkita rekursiv chaqiruv: daraxt shoxlab ketadi."),
                          (13, "`fib(3)` minglab marta **qaytadan** hisoblandi! `fib(50)` ni bu usulda kutib o'tirolmaysiz.")],
            }),
            ("h", "Yechim 1: eslab qolish (memoizatsiya)"),
            ("code", {
                "code": '''from functools import lru_cache


def fib_xotira(n, xotira={}):
    if n < 2:
        return n
    if n not in xotira:
        xotira[n] = fib_xotira(n - 1) + fib_xotira(n - 2)
    return xotira[n]


@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)


print(fib_xotira(50), fib(50))
print(fib.cache_info().misses)''',
                "out": '''12586269025 12586269025
51''',
                "lines": [(4, "13.2 dagi \"tuzoq\" bu safar **ataylab**: lug'at chaqiruvlar orasida saqlanadi."),
                          (7, "Avval hisoblangan bo'lsa, qayta hisoblamaymiz."),
                          (12, "Tayyor dekorator (27-mavzu) xuddi shu ishni o'zi qiladi."),
                          (18, "Har son atigi bir martadan hisoblandi: 51 ta (0 dan 50 gacha).")],
            }),
            ("h", "Yechim 2: oddiy sikl"),
            ("code", {
                "code": '''import sys


def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


print(fib(50), len(str(fib(5000))))
print(sys.getrecursionlimit() >= 1000)''',
                "out": '''12586269025 1045
True''',
                "lines": [(7, "Ikki qo'shni sonni ushlab, oldinga suramiz (9.2). Xotira kerak emas."),
                          (11, "5000-son 1045 xonali! Rekursiya bilan chuqurlik chegarasiga urilardik."),
                          (12, "Chegara odatda 1000 chaqiruv. `sys.setrecursionlimit` bilan oshirish mumkin, lekin bu odatda noto'g'ri yo'l.")],
            }),
            ("h", "Rekursiya qayerda haqiqatan qulay? Ichma-ich tuzilmalar"),
            ("p", "Ro'yxat ichida ro'yxat, papka ichida papka, izohga javob, javobga javob... Chuqurligi **noma'lum** bo'lsa, oddiy sikl yetmaydi:"),
            ("code", {
                "code": '''def yigindi(r):
    jami = 0
    for x in r:
        jami += yigindi(x) if isinstance(x, list) else x
    return jami


def daraxt(papka, chuqurlik=0):
    for nom, ichi in papka.items():
        print("  " * chuqurlik + nom)
        if isinstance(ichi, dict):
            daraxt(ichi, chuqurlik + 1)


print(yigindi([1, [2, [3, 4], 5], [[6]]]))
daraxt({"loyiha": {"app": {"main.py": 120, "db.py": 80}, "README.md": 10}})''',
                "out": '''21
loyiha
  app
    main.py
    db.py
  README.md''',
                "lines": [(4, "Element ro'yxat bo'lsa — uning yig'indisini o'zimiz hisoblaymiz (rekursiya), son bo'lsa — qo'shamiz."),
                          (11, "Ichi lug'at — demak papka: uni bir pog'ona ichkaridan ko'rsatamiz.")],
            }),
            ("h", "Rekursiyasiz: o'z stekimiz"),
            ("code", {
                "code": '''def yigindi(r):
    stek, jami = list(r), 0
    while stek:
        x = stek.pop()
        if isinstance(x, list):
            stek.extend(x)
        else:
            jami += x
    return jami


ichma_ich = 1
for _ in range(5000):
    ichma_ich = [ichma_ich]
print(yigindi([1, [2, [3, 4], 5], [[6]]]), yigindi(ichma_ich))''',
                "out": '''21 1''',
                "lines": [(2, "**Stek** — \"hali ko'rilmaganlar\" ro'yxati."),
                          (6, "Ro'yxat chiqsa, ichidagilarni stekka qo'shamiz — o'zimizni chaqirmaymiz."),
                          (13, "5000 qavatli ro'yxat! Rekursiv variant `RecursionError` berardi, bu esa bemalol.")],
            }),
            ("table", [
                ["Vaziyat", "Tanlov"],
                ["Oddiy takrorlash, sanash, yig'ish", "Sikl"],
                ["Ichma-ich tuzilma (papka, JSON, izohlar)", "Rekursiya"],
                ["Juda chuqur bo'lishi mumkin", "Stek bilan sikl"],
                ["Bir xil qiymat qayta-qayta hisoblanadi", "`lru_cache` yoki sikl"],
            ]),
            ("warn", "Tuzilmada **halqa** bo'lsa (ro'yxat o'zini o'z ichiga olsa), rekursiya ham, stek ham to'xtamaydi — ko'rilganlarni `set` da eslab qolish kerak."),
            ("summary", [
                "Sodda rekursiv Fibonachchi — takroriy hisob; yechim: `lru_cache` yoki sikl.",
                "Chuqurlik chegarasi odatda 1000.",
                "Ichma-ich, chuqurligi noma'lum tuzilmada rekursiya tabiiy.",
                "Juda chuqur bo'lsa — o'z stekingiz.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`def f(r):`\n`    return sum(f(x) if isinstance(x, list) else x for x in r)`\n`print(f([1, [2, [3]]]))`", ["6"], "def f(r):\n    return sum(f(x) if isinstance(x, list) else x for x in r)\nprint(f([1, [2, [3]]]))"),
            ("Natija nima?\n`def f(n):`\n`    return n if n < 2 else f(n - 1) + f(n - 2)`\n`print(f(7))`", ["13"], "def f(n):\n    return n if n < 2 else f(n - 1) + f(n - 2)\nprint(f(7))"),
            ("Natijalarni eslab qoluvchi tayyor dekorator? (`functools` dan)", ["lru_cache", "@lru_cache", "cache", "@cache"]),
        ],
        "quiz": [
            ("Sodda rekursiv `fib(40)` nega sekin?", ["Bir xil qiymatlar qayta hisoblanadi", "Son katta", "print ko'p", "Xotira yo'q"], "Shoxlanish."),
            ("`lru_cache` nima qiladi?", ["Natijalarni eslab qoladi", "Siklga aylantiradi", "Chegarani oshiradi", "Xatoni yashiradi"], "Memoizatsiya."),
            ("Standart chuqurlik chegarasi?", ["1000 atrofida", "Cheksiz", "10", "1 000 000"], "sys.getrecursionlimit()."),
            ("Papkalar daraxtini ko'rsatish uchun?", ["Rekursiya tabiiy", "Faqat for", "lambda", "map"], "Chuqurlik noma'lum."),
            ("Stek bilan sikl qachon?", ["Juda chuqur tuzilmada", "Har doim", "Faqat sonlarda", "Hech qachon"], "RecursionError bo'lmaydi."),
            ("1 dan n gacha yig'indi uchun?", ["Sikl yoki sum", "Rekursiya shart", "lru_cache", "Stek"], "Oddiy takrorlash."),
            ("Halqali tuzilmada nima kerak?", ["Ko'rilganlar to'plami", "Ko'proq xotira", "global", "Hech narsa"], "Cheksiz aylanmasin."),
        ],
    },
]

HOMEWORK = [
    "1) `daraja(a, n)` — `a` ning `n`-darajasini rekursiya bilan (`n` manfiy bo'lsa ham) hisoblang.",
    "2) `tekisla(royxat)` — istalgan chuqurlikdagi ro'yxatni tekis qiling; bir marta rekursiya, bir marta stek bilan.",
    "3) Izohlar daraxti: `{\"matn\": ..., \"javoblar\": [...]}`. Hammasini surilishi bilan chiqaring va nechta izoh borligini sanang.",
    "4) Xanoy minoralari: 3 ta disk uchun ko'chirishlar ro'yxatini chiqaring.",
]

EXTRA = [
    ("Rekursiya nima?", ["Funksiyaning o'zini chaqirishi", "Sikl turi", "Modul", "Xato"], "Kichikroq masala."),
    ("`def f(n): return f(n - 1)` ; `f(5)`?", ["RecursionError", "0", "5", "None"], "Asosiy holat yo'q."),
    ("`fib(6)` (0, 1, 1, 2, 3, 5, 8...)?", ["8", "5", "13", "6"], "0-dan sanaladi."),
    ("Ro'yxat rekursiyasida odatiy ajratish?", ["birinchi, *qolgan", "oxirgi()", "sort", "len"], "9.2."),
    ("Memoizatsiya nima?", ["Hisoblanganni eslab qolish", "Xotirani tozalash", "Saralash", "Siqish"], "Qayta hisoblamaslik."),
    ("Chuqurlik chegarasini oshirish?", ["Odatda noto'g'ri yo'l", "Eng yaxshi yechim", "Mumkin emas", "Shart"], "Sikl yoki stek."),
]
