"""23-mavzu: Polimorfizm va maxsus metodlar.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 30-bobi (Operator Overloading) va "Method Overloading Python 8-dars" slaydi bilan solishtirilgan.
Qo'shilgan: NotImplemented, __hash__ va __eq__ bog'liqligi, total_ordering, __call__, __contains__, __bool__, __radd__.
"""

STYLE = 2

TOPIC = {
    "id": 23,
    "group": "3-daraja: Obyektga yo'naltirilgan dasturlash (OOP)",
    "title": "Polimorfizm va maxsus metodlar",
    "emoji": "🎭",
    "description": "Polimorfizm, duck typing, __len__/__eq__/__lt__/__add__ kabi maxsus metodlar va Python'da \"method overloading\".",
}

LESSONS = [
    {
        "id": "23.1",
        "title": "Polimorfizm va duck typing",
        "body": [
            ("p", "**Polimorfizm** — \"bir nom, ko'p shakl\": bir xil chaqiruv turli obyektlarda turlicha ishlaydi. Siz buni biladigansiz: `len(\"salom\")` va `len([1, 2])`, `2 + 3` va `\"a\" + \"b\"`."),
            ("life", "\"Ovoz chiqar\" deyilsa, it vovullaydi, mushuk miyovlaydi. Buyruq bitta, har kim o'zicha bajaradi."),
            ("code", {
                "code": '''class Email:
    def __init__(self, manzil):
        self.manzil = manzil

    def yubor(self, matn):
        return f"email -> {self.manzil}: {matn}"


class Telegram:
    def __init__(self, chat):
        self.chat = chat

    def yubor(self, matn):
        return f"telegram -> {self.chat}: {matn[:10]}"


def xabar_ber(kanallar, matn):
    return [k.yubor(matn) for k in kanallar]


for natija in xabar_ber([Email("a@b.uz"), Telegram(777)], "Darsingiz boshlandi"):
    print(natija)''',
                "out": '''email -> a@b.uz: Darsingiz boshlandi
telegram -> 777: Darsingiz ''',
                "lines": [(17, "Bu funksiya kanal turini **bilmaydi**. Unga faqat `yubor` metodi bo'lsa bas."),
                          (18, "Har obyekt o'zicha bajardi. `if isinstance(...)` zanjiri yo'q."),
                          (21, "Ertaga `Sms` klassi qo'shilsa, `xabar_ber` o'zgarmaydi — polimorfizmning kuchi shu.")],
            }),
            ("h", "Duck typing"),
            ("p", "Klasslarning umumiy otasi ham yo'q edi! Python **turiga emas, qobiliyatiga** qaraydi: \"o'rdakdek yursa va g'ag'alasa — o'rdak\"."),
            ("code", {
                "code": '''class SoxtaFayl:
    def __init__(self):
        self.matn = ""

    def write(self, s):
        self.matn += s


f = SoxtaFayl()
print("Salom", 5, file=f)
print(repr(f.matn))
for x in ["ab", [1, 2, 3], {"a": 1}, range(7)]:
    print(type(x).__name__, len(x), end="; ")''',
                "out": "'Salom 5\\n'\nstr 2; list 3; dict 1; range 7; ",
                "lines": [(5, "`write` metodi bor — demak \"fayl\" vazifasini bajara oladi."),
                          (10, "`print` haqiqiy fayl ekanini tekshirmadi."),
                          (12, "To'rt xil tur, bitta amal.")],
            }),
            ("code", {
                "title": "Qobiliyati bo'lmasa",
                "code": '''def xabar_ber(kanal):
    return kanal.yubor("salom")


print(xabar_ber("oddiy matn"))''',
                "out": '''''',
                "error": "AttributeError: 'str' object has no attribute 'yubor'",
                "lines": [(5, "Xato faqat chaqirilganda chiqadi. Oldindan kafolat kerak bo'lsa — abstrakt klass yoki Protocol (24-mavzu).")],
            }),
            ("summary", [
                "Polimorfizm — bir chaqiruv, turlicha bajarilish.",
                "Duck typing — tur emas, qobiliyat muhim.",
                "Yangi klass qo'shilganda eski kod o'zgarmaydi.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`class A:`\n`    def f(self): return 1`\n`class B:`\n`    def f(self): return 2`\n`print([x.f() for x in (A(), B())])`", ["[1, 2]"], "class A:\n    def f(self): return 1\nclass B:\n    def f(self): return 2\nprint([x.f() for x in (A(), B())])"),
            ("\"O'rdakdek yursa — o'rdak\" yondashuvi nomi (inglizcha)?", ["duck typing"]),
            ("Natija nima? `print(len(\"ab\") + len([1, 2, 3]))`", ["5"], 'print(len("ab") + len([1, 2, 3]))'),
        ],
        "quiz": [
            ("Polimorfizm nima?", ["Bir chaqiruv, turli bajarilish", "Ko'p meros", "Yashirish", "Nusxalash"], "Ko'p shakl."),
            ("Duck typing uchun umumiy ota shartmi?", ["Yo'q", "Ha", "Faqat abc", "Faqat object emas"], "Qobiliyat yetadi."),
            ("`print(..., file=f)` uchun `f` da nima bo'lishi kerak?", ["write metodi", "open", "name", "path"], "Duck typing."),
            ("Polimorfizm nimani kamaytiradi?", ["isinstance zanjirlarini", "Klasslarni", "Metodlarni", "Modullarni"], "if/elif."),
            ("Metodi yo'q obyekt berilsa?", ["AttributeError", "None", "Jim", "TypeError doim"], "Chaqirilganda."),
            ("Yangi kanal qo'shilsa `xabar_ber`?", ["O'zgarmaydi", "Qayta yoziladi", "O'chiriladi", "Xato beradi"], "Ochiq kengayish."),
        ],
    },
    {
        "id": "23.2",
        "title": "Maxsus (dunder) metodlar",
        "body": [
            ("p", "`a + b` yozganingizda Python `a.__add__(b)` ni chaqiradi. Ikki tomonida ikki chiziq bor metodlar (**dunder**) orqali klassingiz `+`, `==`, `len()`, `in`, `for` bilan ishlay oladi."),
            ("table", [
                ["Yozuv", "Metod"],
                ["`a + b`, `a - b`, `a * 2`", "`__add__`, `__sub__`, `__mul__`"],
                ["`2 * a`, `sum([...])`", "`__rmul__`, `__radd__`"],
                ["`a == b`, `a < b`", "`__eq__`, `__lt__`"],
                ["`len(a)`, `a[i]`, `x in a`", "`__len__`, `__getitem__`, `__contains__`"],
                ["`if a:`", "`__bool__` (bo'lmasa `__len__`)"],
                ["`a()`", "`__call__`"],
            ]),
            ("code", {
                "code": '''from functools import total_ordering


@total_ordering
class Pul:
    def __init__(self, som):
        self.som = som

    def __repr__(self):
        return f"Pul({self.som})"

    def __add__(self, boshqa):
        if isinstance(boshqa, int):
            boshqa = Pul(boshqa)
        if not isinstance(boshqa, Pul):
            return NotImplemented
        return Pul(self.som + boshqa.som)

    __radd__ = __add__

    def __eq__(self, boshqa):
        return isinstance(boshqa, Pul) and self.som == boshqa.som

    def __lt__(self, boshqa):
        return self.som < boshqa.som

    def __hash__(self):
        return hash(self.som)


a, b = Pul(5000), Pul(3000)
print(a + b, a + 100, sum([a, b]), a == Pul(5000), a >= b)
print(sorted([a, b]), max(a, b), len({a, Pul(5000)}))
print(a + "matn")''',
                "out": '''Pul(8000) Pul(5100) Pul(8000) True True
[Pul(3000), Pul(5000)] Pul(5000) 1''',
                "error": "TypeError: unsupported operand type(s) for +: 'Pul' and 'str'",
                "lines": [(16, "\"Men bilmayman\" — Python boshqa tomonni so'rab ko'radi, u ham bilmasa, `TypeError`."),
                          (19, "`sum` `0 + a` dan boshlaydi: son chapda turadi, shunda **o'ng** tomonning `__radd__` i ishlaydi."),
                          (21, "Yozilmasa, `==` faqat **ayni bir obyekt** ekanini tekshirardi."),
                          (24, "`@total_ordering` `<` va `==` dan qolgan `>`, `<=`, `>=` ni yasaydi."),
                          (27, "`__eq__` yozilsa, `set`/lug'at kaliti bo'lish uchun `__hash__` ham kerak: teng obyektlar xeshi **teng**."),
                          (33, "Teng ikki `Pul` to'plamda bitta bo'ldi.")],
            }),
            ("h", "To'plamga o'xshash klass"),
            ("code", {
                "code": '''class Sinf:
    def __init__(self, *ismlar):
        self._ismlar = list(ismlar)

    def __len__(self):
        return len(self._ismlar)

    def __getitem__(self, i):
        return self._ismlar[i]

    def __contains__(self, ism):
        return ism.lower() in (x.lower() for x in self._ismlar)

    def __call__(self, ism):
        self._ismlar.append(ism)
        return self


s = Sinf("Ali", "Lola")
s("Bek")("Zara")
print(len(s), s[0], s[-2:], "LOLA" in s, bool(Sinf()))
print([x for x in s], *reversed(s))''',
                "out": '''4 Ali ['Bek', 'Zara'] True False
['Ali', 'Lola', 'Bek', 'Zara'] Zara Bek Lola Ali''',
                "lines": [(8, "`s[0]` va kesmalar. Bundan tashqari `for` va `reversed` ham shu orqali ishlaydi!"),
                          (11, "`in` — o'z qoidamiz: katta-kichik harf farqsiz."),
                          (14, "Obyektni funksiyadek chaqirish. `self` qaytarsa — zanjir."),
                          (21, "`__bool__` yo'q, `__len__` 0 — demak yolg'on.")],
            }),
            ("warn", "Amallarga **kutilgan** ma'no bering: `+` qo'shish bo'lsin, fayl o'chirish emas. Tushunarsiz bo'lsa, oddiy nomli metod yozing."),
            ("summary", [
                "Dunder metodlar klassni Python amallariga ulaydi.",
                "Notanish turda `NotImplemented` qaytaring.",
                "`__eq__` bilan birga `__hash__`; `total_ordering` — solishtirishlar.",
                "`__len__`, `__getitem__`, `__contains__` — to'plamga o'xshatish.",
            ]),
        ],
        "exercises": [
            ("`a + b` qaysi metodni chaqiradi?", ["__add__", "__add__()"]),
            ("`len(a)` qaysi metodni chaqiradi?", ["__len__", "__len__()"]),
            ("Natija nima?\n`class A:`\n`    def __len__(self): return 3`\n`print(len(A()), bool(A()))`", ["3 True"], "class A:\n    def __len__(self): return 3\nprint(len(A()), bool(A()))"),
            ("Natija nima?\n`class A:`\n`    def __call__(self, x): return x * 2`\n`print(A()(5))`", ["10"], "class A:\n    def __call__(self, x): return x * 2\nprint(A()(5))"),
        ],
        "quiz": [
            ("`__eq__` yozilmasa `==`?", ["Ayni obyektmi deb tekshiradi", "Atributlarni solishtiradi", "Xato", "True"], "is kabi."),
            ("`NotImplemented` nima beradi?", ["Python boshqa tomonni so'raydi", "Xatoni yashiradi", "None", "0"], "Keyin TypeError."),
            ("`__eq__` bor, `__hash__` yo'q. `set` ga solish?", ["TypeError", "Ishlaydi", "Ikki nusxa", "None"], "Xeshlanmaydi."),
            ("`sum([a, b])` nega `__radd__` so'raydi?", ["0 + a dan boshlaydi", "Teskari qo'shadi", "Xato", "So'ramaydi"], "Chapda 0."),
            ("`total_ordering` uchun nima kerak?", ["__eq__ va bitta solishtirish", "Hammasi", "__len__", "Hech narsa"], "Qolganini yasaydi."),
            ("`s[0]` metodi?", ["__getitem__", "__index__", "__list__", "__contains__"], "Kesma ham."),
            ("`obj()` metodi?", ["__call__", "__init__", "__run__", "__exec__"], "Chaqirish."),
        ],
    },
    {
        "id": "23.3",
        "title": "Python'da \"method overloading\"",
        "body": [
            ("p", "Java va C++ da bir xil nomli, turli parametrli bir nechta metod yozsa bo'ladi (**overloading**). Python'da esa oxirgisi oldingilarini **bosib ketadi**:"),
            ("code", {
                "title": "Oxirgisi qoladi",
                "code": '''class Hisob:
    def qosh(self, a, b):
        return a + b

    def qosh(self, a, b, c):
        return a + b + c


print(Hisob().qosh(1, 2, 3))
print(Hisob().qosh(1, 2))''',
                "out": '''6''',
                "error": "TypeError: Hisob.qosh() missing 1 required positional argument: 'c'",
                "lines": [(5, "Ikkinchi `def` xuddi shu nomga yangi funksiyani bog'ladi. Birinchisi yo'qoldi — `x = 1`, keyin `x = 2` kabi.")],
            }),
            ("h", "1 va 2-usul: standart qiymat va *args"),
            ("code", {
                "code": '''class Hisob:
    def yuza(self, a, b=None):
        return a * a if b is None else a * b

    def yigindi(self, *sonlar):
        return sum(sonlar)


h = Hisob()
print(h.yuza(4), h.yuza(4, 5), h.yigindi(1, 2), h.yigindi(1, 2, 3, 4))''',
                "out": '''16 20 3 10''',
                "lines": [(2, "Bitta argument — kvadrat, ikkita — to'rtburchak."),
                          (5, "Istalgan sondagi argument (13.3).")],
            }),
            ("h", "3-usul: turga qarab — singledispatch"),
            ("code", {
                "code": '''from functools import singledispatch


@singledispatch
def korsat(x):
    return f"noma'lum: {x!r}"


@korsat.register
def _(x: int):
    return f"butun son {x}"


@korsat.register(list)
def _(x):
    return f"{len(x)} ta element: " + ", ".join(korsat(e) for e in x)


@korsat.register
def _(x: bool):
    return "ha" if x else "yo'q"


print(korsat(5), "|", korsat(True), "|", korsat(3.5))
print(korsat([1, False]))''',
                "out": '''butun son 5 | ha | noma'lum: 3.5
2 ta element: butun son 1, yo'q''',
                "lines": [(4, "Asosiy variant: boshqa hech biri mos kelmasa."),
                          (9, "Birinchi argumentning **turiga** qarab tanlanadi; tur izohidan o'qiydi. Nomi muhim emas — `_`."),
                          (14, "Tur izohisiz — qavsda ko'rsatiladi."),
                          (19, "Eng aniq tur yutadi: `True` ham `int`, lekin `bool` aniqroq.")],
            }),
            ("p", "To'rtinchi usul — `match` bilan tuzilmaga qarab tanlash: uni 6.3 va 11.3-darslarda ko'rdik."),
            ("table", [
                ["Vaziyat", "Usul"],
                ["Argumentlar soni har xil", "Standart qiymat, `*args`"],
                ["Argument turi har xil", "`singledispatch` yoki `match`"],
                ["Obyekt turi har xil", "Polimorfizm (23.1) — eng yaxshisi"],
                ["Yaratish usullari har xil", "`@classmethod` (25.1)"],
            ]),
            ("summary", [
                "Python'da klassik overloading yo'q — oxirgi `def` qoladi.",
                "O'rniga: standart qiymat, `*args`, `singledispatch`, `match`.",
                "Ko'pincha eng to'g'risi — polimorfizm.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`def f(): return 1`\n`def f(): return 2`\n`print(f())`", ["2"], "def f(): return 1\ndef f(): return 2\nprint(f())"),
            ("Turga qarab funksiya tanlaydigan dekorator (`functools`)?", ["singledispatch", "@singledispatch"]),
            ("Natija nima?\n`def f(a, b=None):`\n`    return a if b is None else a + b`\n`print(f(1), f(1, 2))`", ["1 3"], "def f(a, b=None):\n    return a if b is None else a + b\nprint(f(1), f(1, 2))"),
        ],
        "quiz": [
            ("Bir klassda ikki bir xil nomli metod?", ["Oxirgisi qoladi", "Ikkalasi ishlaydi", "SyntaxError", "Birinchisi qoladi"], "Nom qayta bog'landi."),
            ("Argumentlar soni har xil bo'lsa?", ["*args yoki standart qiymat", "Ikki def", "Ikki klass", "global"], "Bitta metod."),
            ("`singledispatch` nimaga qaraydi?", ["Birinchi argument turiga", "Argumentlar soniga", "Nomiga", "Natijaga"], "Tur."),
            ("Mos tur topilmasa?", ["Asosiy variant ishlaydi", "TypeError", "None", "Oxirgisi"], "@singledispatch li."),
            ("`True` uchun `int` va `bool` variantlari bo'lsa?", ["bool", "int", "Ikkalasi", "Xato"], "Aniqrog'i."),
            ("Overriding va overloading farqi?", ["Overriding — merosda qayta yozish", "Farqi yo'q", "Overloading — meros", "Ikkalasi Python'da yo'q"], "21.2."),
        ],
    },
]

HOMEWORK = [
    "1) `Vektor(x, y)`: `+`, `-`, `*` (songa), `==`, `abs()` (`__abs__`), `repr`, `bool` (nol vektor — yolg'on).",
    "2) `Playlist`: `len`, `[]`, `in`, `for`, `+` (ikki playlist), `__str__`.",
    "3) `Doira`, `Kvadrat`, `Uchburchak` — `yuza()`; `eng_katta(shakllar)` funksiyasi turini tekshirmasin.",
]

EXTRA = [
    ("`a == b` metodi?", ["__eq__", "__is__", "__cmp__", "__same__"], "Tenglik."),
    ("`x in a` metodi?", ["__contains__", "__in__", "__has__", "__find__"], "Bo'lmasa sikl."),
    ("Duck typing kafolati?", ["Yo'q, xato chaqirilganda chiqadi", "To'liq", "Import paytida", "Yozilganda"], "24-mavzu yordam beradi."),
    ("`__repr__` nima qaytaradi?", ["Matn", "None", "Son", "Ro'yxat"], "20.3."),
    ("Teng obyektlar xeshi?", ["Teng bo'lishi shart", "Har xil", "0", "Farqi yo'q"], "set/dict uchun."),
    ("`len()` polimorfmi?", ["Ha", "Yo'q", "Faqat str", "Faqat list"], "Ko'p turda."),
]
