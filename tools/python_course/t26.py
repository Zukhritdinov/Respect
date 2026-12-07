"""26-mavzu: Iteratorlar va generatorlar.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 14 va 20-boblari bilan solishtirilgan.
Qo'shilgan: iterable va iterator farqi, __iter__ ni generator qilib yozish, yield from, send, tozalash (close/finally), itertools konveyeri.
"""

STYLE = 2

TOPIC = {
    "id": 26,
    "group": "4-daraja: Professional Python",
    "title": "Iteratorlar va generatorlar",
    "emoji": "♾️",
    "description": "iter() va next(), iterator protokoli, yield, generator funksiyalar, cheksiz ketma-ketliklar va itertools.",
}

LESSONS = [
    {
        "id": "26.1",
        "title": "Iteratorlar: for sikli qanday ishlaydi",
        "body": [
            ("p", "`for` matn, ro'yxat, lug'at, fayl, `range` — hammasi bilan ishlaydi. Qanday qilib? Ichida **iterator protokoli** bor: \"keyingisini ber\" deyaverasiz, tugaguncha."),
            ("life", "Kitob — **iterable** (o'qisa bo'ladigan). Xatcho'p — **iterator**: qayerga kelganini eslaydi. Bitta kitobga ikki odam ikki xatcho'p qo'yishi mumkin."),
            ("code", {
                "code": '''r = ["a", "b"]
x = iter(r)
y = iter(r)
print(next(x), next(x), next(y))
print(next(x, "tugadi"))
print(iter(x) is x, hasattr(r, "__next__"))
next(x)''',
                "out": '''a b a
tugadi
True False''',
                "error": "StopIteration",
                "lines": [(2, "`iter` — ro'yxatdan yangi iterator (xatcho'p) oladi."),
                          (4, "`next` — keyingi element. Ikki iterator mustaqil: `y` hali boshida."),
                          (5, "Tugaganda ikkinchi argument qaytadi."),
                          (6, "Iterator o'ziga iterator. Ro'yxat esa iterator emas, faqat iterable."),
                          (7, "Standart qiymat berilmasa, tugaganini `StopIteration` bilan aytadi. `for` uni o'zi ushlaydi.")],
            }),
            ("p", "Demak, `for x in r:` aslida shunday ishlaydi:"),
            ("code", {
                "code": '''mevalar = ["olma", "nok"]
it = iter(mevalar)
while True:
    try:
        meva = next(it)
    except StopIteration:
        break
    print(meva)''',
                "out": '''olma
nok''',
                "lines": [(2, "1-qadam: to'plamdan iterator olinadi."), (5, "2-qadam: keyingisi so'raladi; har aylanishda shu qator qayta ishlaydi."), (6, "3-qadam: tugaganda sikl jimgina to'xtaydi.")],
            }),
            ("h", "Bir martalik iteratorlar"),
            ("code", {
                "code": '''juftlar = zip([1, 2, 3], "abc")
print(next(juftlar))
print(list(juftlar))
print(list(juftlar))
sonlar = iter(range(6))
print(list(zip(sonlar, sonlar)))''',
                "out": '''(1, 'a')
[(2, 'b'), (3, 'c')]
[]
[(0, 1), (2, 3), (4, 5)]''',
                "lines": [(2, "Birinchi juftlikni qo'lda oldik."),
                          (3, "Qolganlari. Boshiga qaytmaydi."),
                          (4, "Endi bo'sh: `map`, `filter`, `zip`, `enumerate`, fayl va generatorlar — bir martalik."),
                          (6, "Hiyla: **bitta** iterator ikki marta berildi, shuning uchun juft-juft ajratdi.")],
            }),
            ("h", "O'z iteratoringiz"),
            ("code", {
                "code": '''class Sanoq:
    def __init__(self, n):
        self.n = n

    def __iter__(self):
        for i in range(self.n, 0, -1):
            yield i


s = Sanoq(3)
print(list(s), list(s), sum(s), 2 in s, max(s))
a, *b = s
print(a, b)''',
                "out": '''[3, 2, 1] [3, 2, 1] 6 True 3
3 [2, 1]''',
                "lines": [(5, "`__iter__` bo'lsa, obyekt iterable. Eng oson yozilishi — `yield` bilan (keyingi dars). Har chaqiruvda **yangi** iterator, shuning uchun qayta-qayta o'qiladi."),
                          (11, "Endi `list`, `sum`, `in`, `max`, unpacking — hammasi o'zi ishlaydi.")],
            }),
            ("summary", [
                "Iterable — `iter()` beradigan; iterator — `next()` beradigan.",
                "Tugaganda `StopIteration`; `for` uni o'zi ushlaydi.",
                "`zip`, `map`, fayl, generator — bir martalik.",
                "O'z klassingiz: `__iter__` + `yield`.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`i = iter([5, 6])`\n`next(i)`\n`print(next(i))`", ["6"], "i = iter([5, 6])\nnext(i)\nprint(next(i))"),
            ("Natija nima? `print(next(iter([]), 0))`", ["0"], "print(next(iter([]), 0))"),
            ("Iterator tugaganda chiqadigan istisno?", ["StopIteration"]),
        ],
        "quiz": [
            ("Iterable va iterator farqi?", ["Kitob va xatcho'p kabi", "Farqi yo'q", "Iterator — ro'yxat", "Iterable — funksiya"], "Biri manba, biri holat."),
            ("`iter(r)` ikki marta?", ["Ikki mustaqil iterator", "Bitta", "Xato", "Nusxa ro'yxat"], "Ikki xatcho'p."),
            ("`list(z); list(z)` (z — zip)?", ["Ikkinchisi bo'sh", "Bir xil", "Xato", "Teskari"], "Bir martalik."),
            ("`for` StopIteration'ni?", ["O'zi ushlaydi", "Ko'taradi", "Yashirmaydi", "Chaqirmaydi"], "Sikl tugaydi."),
            ("Klassni `for` ga moslash uchun?", ["__iter__", "__len__", "__for__", "__call__"], "Protokol."),
            ("`zip(it, it)` (bitta iterator)?", ["Juft-juft ajratadi", "Takrorlaydi", "Xato", "Bo'sh"], "Ikkalasi bir manbadan."),
        ],
    },
    {
        "id": "26.2",
        "title": "Generatorlar va yield",
        "body": [
            ("p", "Ichida `yield` bor funksiya — **generator**. U qiymatni qaytaradi va **to'xtab turadi**: keyingi `next` da aynan o'sha joydan, o'zgaruvchilari joyida davom etadi."),
            ("life", "`return` — ishni tugatib, idoradan chiqib ketish. `yield` — eshikdan bitta hujjat uzatib, ichkarida kutib turish."),
            ("code", {
                "code": '''def sanoq(n):
    print("[boshlandi]")
    while n > 0:
        yield n
        print("[davom]")
        n -= 1
    print("[tugadi]")


g = sanoq(2)
print("chaqirildi")
print(next(g))
print(next(g))
print(next(g, "yo'q"))''',
                "out": '''chaqirildi
[boshlandi]
2
[davom]
1
[davom]
[tugadi]
yo'q''',
                "lines": [(10, "Chaqirdik, lekin hech narsa bajarilmadi — generator obyekti yaraldi."),
                          (12, "Birinchi `next`: boshidan `yield` gacha."),
                          (13, "Ikkinchisi: `yield` dan **keyin** davom etdi, `n` ni eslab turgan ekan."),
                          (14, "Funksiya tugadi — `StopIteration`, bizda standart qiymat.")],
            }),
            ("h", "Nega kerak? Xotira va cheksizlik"),
            ("code", {
                "code": '''import sys
from itertools import islice, takewhile


def juftlar():
    n = 0
    while True:
        yield n
        n += 2


def fib():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


print(list(islice(juftlar(), 5)), list(takewhile(lambda x: x < 50, fib())))
print(sys.getsizeof(juftlar()) < 1000)
print(next(x for x in fib() if x > 1000))''',
                "out": '''[0, 2, 4, 6, 8] [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
True
1597''',
                "lines": [(7, "Cheksiz sikl — lekin xavfsiz: har safar faqat so'ralgancha hisoblanadi."),
                          (19, "`islice` — birinchi 5 tasi; `takewhile` — shart rost ekan. `list(juftlar())` esa abadiy osilib qolardi!"),
                          (20, "Cheksiz ketma-ketlik, lekin xotirada bir necha yuz bayt."),
                          (21, "Shartga mos birinchi qiymat.")],
            }),
            ("h", "Konveyer: generatorlar zanjiri"),
            ("code", {
                "files": {"log.txt": "INFO kirdi Ali\nERROR baza uzildi\nINFO chiqdi Ali\nERROR vaqt tugadi\n"},
                "code": '''def qatorlar(nom):
    with open(nom, encoding="utf-8") as f:
        for q in f:
            yield q.strip()


def xatolar(manba):
    for q in manba:
        if q.startswith("ERROR"):
            yield q.removeprefix("ERROR ")


def raqamli(manba):
    yield from enumerate(manba, start=1)


for n, matn in raqamli(xatolar(qatorlar("log.txt"))):
    print(n, matn)''',
                "out": '''1 baza uzildi
2 vaqt tugadi''',
                "lines": [(4, "Fayl bir qatordan o'qiladi — 10 GB bo'lsa ham."),
                          (8, "Har bosqich bittadan oladi va bittadan uzatadi."),
                          (14, "`yield from` — boshqa iteratorning hammasini uzatish."),
                          (17, "Hech qanday oraliq ro'yxat yo'q: konveyer tasmasi kabi.")],
            }),
            ("h", "Rekursiv generator va send"),
            ("code", {
                "code": '''def tekis(r):
    for x in r:
        if isinstance(x, list):
            yield from tekis(x)
        else:
            yield x


def ortacha():
    jami = soni = 0
    natija = None
    while True:
        qiymat = yield natija
        jami += qiymat
        soni += 1
        natija = jami / soni


print(list(tekis([1, [2, [3, 4]], 5])))
o = ortacha()
next(o)
print(o.send(10), o.send(20), o.send(60))''',
                "out": '''[1, 2, 3, 4, 5]
10.0 15.0 30.0''',
                "lines": [(4, "16.2 dagi tekislash — endi dangasa."),
                          (13, "`yield` qiymat **qabul** ham qila oladi: `send(x)` dagi `x` shu yerda `qiymat` ga tushadi."),
                          (21, "Birinchi `next` — generatorni birinchi `yield` gacha olib boradi."),
                          (22, "Har `send` yangi o'rtachani qaytardi — holat ichkarida saqlanmoqda.")],
            }),
            ("h", "itertools — tayyor asboblar"),
            ("code", {
                "code": '''from itertools import accumulate, chain, combinations, count, cycle, groupby, pairwise, product, zip_longest

print(list(chain([1, 2], "ab")), list(accumulate([1, 2, 3, 4])))
print(list(combinations("abc", 2)), len(list(product("ab", repeat=3))))
print(list(pairwise([1, 4, 9])), list(zip_longest([1, 2], "a", fillvalue="-")))
rang = cycle(["oq", "qora"])
print([next(rang) for _ in range(3)], next(count(10)))
sozlar = sorted(["nok", "olma", "anor", "uzum", "behi"], key=len)
print({k: list(g) for k, g in groupby(sozlar, key=len)})''',
                "out": '''[1, 2, 'a', 'b'] [1, 3, 6, 10]
[('a', 'b'), ('a', 'c'), ('b', 'c')] 8
[(1, 4), (4, 9)] [(1, 'a'), (2, '-')]
['oq', 'qora', 'oq'] 10
{3: ['nok'], 4: ['olma', 'anor', 'uzum', 'behi']}''',
                "lines": [(3, "`chain` — ketma-ket ulash; `accumulate` — yig'ilib boruvchi yig'indi."),
                          (4, "Juftliklar (takrorsiz) va hamma kombinatsiyalar."),
                          (5, "Qo'shni juftlar; uzunligi har xil ro'yxatlarni to'ldirib juftlash."),
                          (7, "`cycle` va `count` — cheksiz."),
                          (9, "`groupby` faqat **yonma-yon** turganlarni guruhlaydi — shuning uchun avval saraladik.")],
            }),
            ("summary", [
                "`yield` qiymat beradi va to'xtab turadi; holat saqlanadi.",
                "Cheksiz va katta ma'lumot — xotirasiz; `islice`, `takewhile`.",
                "`yield from` — uzatish; generatorlar zanjiri — konveyer.",
                "`itertools` — tayyor asboblar.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`def g():`\n`    yield 1`\n`    yield 2`\n`print(list(g()))`", ["[1, 2]"], "def g():\n    yield 1\n    yield 2\nprint(list(g()))"),
            ("Natija nima?\n`def g():`\n`    yield from \"ab\"`\n`print(list(g()))`", ["['a', 'b']"], 'def g():\n    yield from "ab"\nprint(list(g()))'),
            ("Cheksiz generatordan birinchi n tasini oluvchi `itertools` funksiyasi?", ["islice"]),
            ("Natija nima?\n`from itertools import accumulate`\n`print(list(accumulate([1, 2, 3])))`", ["[1, 3, 6]"], "from itertools import accumulate\nprint(list(accumulate([1, 2, 3])))"),
        ],
        "quiz": [
            ("Generator funksiya chaqirilganda?", ["Kodi hali bajarilmaydi", "Oxirigacha bajariladi", "Ro'yxat qaytaradi", "Xato"], "next kerak."),
            ("`yield` va `return` farqi?", ["yield to'xtab turadi", "Farqi yo'q", "return davom etadi", "yield tugatadi"], "Holat saqlanadi."),
            ("`list(cheksiz_generator())`?", ["Osilib qoladi", "Bo'sh", "Xato", "100 ta"], "islice ishlating."),
            ("`yield from r`?", ["r ning har elementini uzatadi", "r ni bitta element qiladi", "Xato", "Ro'yxat"], "Uzatish."),
            ("Generator konveyeri foydasi?", ["Oraliq ro'yxat yo'q", "Parallel", "Saralangan", "Qayta o'qiladi"], "Xotira."),
            ("`groupby` dan oldin nega saralaymiz?", ["Faqat yonma-yonlarni guruhlaydi", "Majburiy sintaksis", "Tezlik", "Kerak emas"], "Ketma-ket."),
            ("`g.send(x)` nima qiladi?", ["x ni yield natijasiga beradi", "x ni chiqaradi", "Tugatadi", "Xato"], "Ikki tomonlama."),
        ],
    },
]

HOMEWORK = [
    "1) `bolaklar(r, n)` generatori: ro'yxatni n tadan bo'lib bersin (`[1..7], 3` → `[1,2,3] [4,5,6] [7]`).",
    "2) Cheksiz `tub_sonlar()` generatori; birinchi 20 tasi va 1000 dan katta birinchi tub son.",
    "3) Katta CSV fayldan generatorlar zanjiri bilan: o'qish → filtrlash → hisoblash (faylni to'liq xotiraga olmasdan).",
]

EXTRA = [
    ("`next(g)` generator tugagan bo'lsa?", ["StopIteration", "None", "0", "Boshidan"], "Standart bering."),
    ("Iterable'ga misol?", ["list", "int", "float", "None"], "for bilan yuriladi."),
    ("Fayl obyekti nima?", ["Iterator", "Ro'yxat", "Matn", "Lug'at"], "Qatorlarni beradi."),
    ("`(x for x in r)` nima?", ["Generator", "Tuple", "Set", "Ro'yxat"], "12.2."),
    ("`pairwise([1, 2, 3])`?", ["(1,2), (2,3)", "(1,2), (3,)", "[1,2,3]", "(1,3)"], "Qo'shnilar."),
    ("`__iter__` ni yield bilan yozish foydasi?", ["Qayta-qayta o'qiladi", "Bir martalik", "Tezroq", "Majburiy"], "Har safar yangi."),
]
