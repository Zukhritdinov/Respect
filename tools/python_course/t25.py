"""25-mavzu: classmethod, dataclass va Enum.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 32-bob, Python hujjati (dataclasses, enum) va "Python'da ENUM" slaydi bilan solishtirilgan.
Qo'shilgan: merosda cls, __post_init__, slots/kw_only, replace/asdict, Flag, qiymatdan Enum olish.
"""

STYLE = 2

TOPIC = {
    "id": 25,
    "group": "3-daraja: Obyektga yo'naltirilgan dasturlash (OOP)",
    "title": "classmethod, dataclass va Enum",
    "emoji": "🧰",
    "description": "Klass va statik metodlar, @dataclass bilan qisqa klasslar, Enum, IntEnum, StrEnum va auto().",
}

LESSONS = [
    {
        "id": "25.1",
        "title": "@classmethod va @staticmethod",
        "body": [
            ("p", "Oddiy metod **obyekt** bilan ishlaydi (`self`). Ba'zi ishlar esa obyektga emas, **klassga** tegishli — masalan, obyektni boshqa ma'lumotdan yasash."),
            ("table", [
                ["Metod", "Birinchi parametr", "Vazifasi"],
                ["Oddiy", "`self` — obyekt", "Obyekt ma'lumoti bilan"],
                ["`@classmethod`", "`cls` — klass", "Muqobil yaratish, klass ma'lumoti"],
                ["`@staticmethod`", "Yo'q", "Yordamchi funksiya, mazmunan shu klassga yaqin"],
            ]),
            ("code", {
                "code": '''class Sana:
    def __init__(self, kun, oy, yil):
        self.kun, self.oy, self.yil = kun, oy, yil

    def __repr__(self):
        return f"{type(self).__name__}({self.kun:02}.{self.oy:02}.{self.yil})"

    @classmethod
    def matndan(cls, matn):
        return cls(*map(int, matn.split(".")))

    @classmethod
    def yil_boshi(cls, yil):
        return cls(1, 1, yil)

    @staticmethod
    def kabisa(yil):
        return yil % 4 == 0 and (yil % 100 != 0 or yil % 400 == 0)


class Bayram(Sana):
    pass


print(Sana.matndan("21.03.2026"), Sana.yil_boshi(2027))
print(Bayram.matndan("01.09.2026"))
print(Sana.kabisa(2024), Sana.kabisa(1900), Sana(1, 1, 2000).kabisa(2000))''',
                "out": '''Sana(21.03.2026) Sana(01.01.2027)
Bayram(01.09.2026)
True False True''',
                "lines": [(9, "`cls` — chaqirilgan **klassning o'zi**. `__init__` bitta, lekin yaratishning bir necha yo'li bo'ldi."),
                          (10, "`Sana(...)` emas, `cls(...)`: bola klassda chaqirilsa, bolani yasaydi."),
                          (16, "Statik: na obyekt, na klass kerak. Oddiy funksiya bo'lishi ham mumkin edi, lekin mazmunan shu yerda."),
                          (26, "`Bayram` obyekti qaytdi — `cls` ning foydasi.")],
            }),
            ("h", "Klass ma'lumoti bilan"),
            ("code", {
                "code": '''class Sozlama:
    _til = "uz"

    @classmethod
    def til_ozgartir(cls, til):
        if til not in {"uz", "ru", "en"}:
            raise ValueError(til)
        cls._til = til

    @classmethod
    def til(cls):
        return cls._til


Sozlama.til_ozgartir("en")
print(Sozlama.til())''',
                "out": '''en''',
                "lines": [(8, "Klass atributini tekshiruv bilan o'zgartiramiz (20.2). Obyekt yaratish shart emas.")],
            }),
            ("summary", [
                "`@classmethod` — `cls` bilan; muqobil konstruktor.",
                "`cls(...)` yozing — bolalarda ham to'g'ri ishlaydi.",
                "`@staticmethod` — mustaqil yordamchi.",
            ]),
        ],
        "exercises": [
            ("`@classmethod` ning birinchi parametri odatda?", ["cls"]),
            ("Natija nima?\n`class A:`\n`    @staticmethod`\n`    def f(x): return x + 1`\n`print(A.f(4))`", ["5"], "class A:\n    @staticmethod\n    def f(x): return x + 1\nprint(A.f(4))"),
            ("Natija nima?\n`class A:`\n`    @classmethod`\n`    def f(cls): return cls.__name__`\n`class B(A): pass`\n`print(B.f())`", ["B"], "class A:\n    @classmethod\n    def f(cls): return cls.__name__\nclass B(A): pass\nprint(B.f())"),
        ],
        "quiz": [
            ("Muqobil konstruktor uchun?", ["@classmethod", "@staticmethod", "@property", "Ikki __init__"], "cls(...)."),
            ("`cls` nima?", ["Klassning o'zi", "Obyekt", "Ota klass", "Modul"], "Chaqirilgan klass."),
            ("Statik metod `self` ga muhtojmi?", ["Yo'q", "Ha", "Faqat cls", "Ba'zan"], "Mustaqil."),
            ("`Sana(...)` o'rniga `cls(...)` nega?", ["Bola klassda bolani yasaydi", "Qisqa", "Tez", "Farqi yo'q"], "Meros."),
            ("`A.f()` ni obyektsiz chaqirish?", ["class/static metodda mumkin", "Mumkin emas", "Faqat property", "Xato"], "Klass orqali."),
            ("`Sana.matndan(\"1.2.2026\")` nima qaytaradi?", ["Sana obyekti", "Matn", "Tuple", "None"], "Yaratadi."),
        ],
    },
    {
        "id": "25.2",
        "title": "@dataclass — ma'lumot klasslarini qisqa yozish",
        "body": [
            ("p", "Faqat ma'lumot saqlaydigan klassda `__init__`, `__repr__`, `__eq__` ni qo'lda yozish zerikarli. `@dataclass` ularni **tur izohlaridan** o'zi yasaydi:"),
            ("code", {
                "code": '''from dataclasses import asdict, dataclass, field, replace


@dataclass
class Mahsulot:
    nom: str
    narx: int
    soni: int = 1
    teglar: list[str] = field(default_factory=list)

    def __post_init__(self):
        if self.narx < 0:
            raise ValueError("narx manfiy")

    @property
    def jami(self):
        return self.narx * self.soni


a = Mahsulot("Non", 4000, 3)
b = Mahsulot("Non", 4000, 3)
a.teglar.append("yangi")
print(a, a.jami)
print(a == b, Mahsulot("Non", 1) == Mahsulot("Non", 1))
print(replace(b, soni=10), asdict(b))''',
                "out": '''Mahsulot(nom='Non', narx=4000, soni=3, teglar=['yangi']) 12000
False True
Mahsulot(nom='Non', narx=4000, soni=10, teglar=[]) {'nom': 'Non', 'narx': 4000, 'soni': 3, 'teglar': []}''',
                "lines": [(4, "`__init__`, `__repr__`, `__eq__` avtomatik yaraladi."),
                          (9, "Ro'yxat uchun `default_factory`: har obyektga yangi (20.2 tuzog'i yo'q)."),
                          (11, "`__init__` tugagach chaqiriladi — tekshirish shu yerda."),
                          (23, "Tenglik maydonlar bo'yicha: `a` ning teglari boshqa, shuning uchun teng emas."),
                          (24, "`replace` — o'zgartirilgan nusxa; `asdict` — lug'at (JSON uchun).")],
            }),
            ("warn", "Dataclass turlarni **tekshirmaydi**: `Mahsulot(nom=5, narx=1)` o'tib ketadi. Tekshirish kerak bo'lsa — `__post_init__` yoki Pydantic (FastAPI kursi)."),
            ("h", "frozen, order, kw_only, slots"),
            ("code", {
                "code": '''from dataclasses import dataclass


@dataclass(frozen=True, order=True)
class Versiya:
    asosiy: int
    kichik: int = 0


@dataclass(kw_only=True, slots=True)
class Sozlama:
    port: int = 8000
    debug: bool = False


print(Versiya(1, 2) < Versiya(1, 10), max(Versiya(2), Versiya(1, 9)), len({Versiya(1), Versiya(1, 0)}))
print(Sozlama(debug=True))
v = Versiya(1)
v.asosiy = 5''',
                "out": '''True Versiya(asosiy=2, kichik=0) 1
Sozlama(port=8000, debug=True)''',
                "error": "FrozenInstanceError",
                "lines": [(4, "`frozen` — o'zgarmas (demak lug'at kaliti ham bo'ladi), `order` — `<`, `>` maydonlar tartibida."),
                          (10, "`kw_only` — faqat nom bilan beriladi; `slots` — xotira tejaydi (22.2)."),
                          (16, "Matn emas, son sifatida solishtirildi: 2 < 10."),
                          (19, "Muzlatilgan obyektni o'zgartirib bo'lmaydi.")],
            }),
            ("table", [
                ["Vosita", "Qachon"],
                ["`namedtuple` (9.1)", "Kichik, o'zgarmas, indeks ham kerak"],
                ["`@dataclass`", "Ma'lumot + bir nechta metod"],
                ["Oddiy klass", "Asosan xatti-harakat"],
                ["Pydantic", "Tashqaridan kelgan ma'lumotni tekshirish"],
            ]),
            ("summary", [
                "`@dataclass` `__init__`, `__repr__`, `__eq__` yasaydi.",
                "`field(default_factory=list)`, `__post_init__`.",
                "`frozen`, `order`, `kw_only`, `slots`; `replace`, `asdict`.",
                "Turlarni tekshirmaydi.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`from dataclasses import dataclass`\n`@dataclass`\n`class A:`\n`    x: int = 1`\n`print(A())`", ["A(x=1)"], "from dataclasses import dataclass\n@dataclass\nclass A:\n    x: int = 1\nprint(A())"),
            ("O'zgarmas dataclass parametri: `@dataclass(____=True)`", ["frozen"]),
            ("`__init__` dan keyin chaqiriladigan metod?", ["__post_init__", "__post_init__()"]),
        ],
        "quiz": [
            ("`@dataclass` nimani yasamaydi?", ["Tur tekshiruvini", "__init__", "__repr__", "__eq__"], "Izoh xolos."),
            ("`teglar: list = []` dataclass'da?", ["ValueError", "Ishlaydi", "Umumiy ro'yxat", "None"], "default_factory."),
            ("`replace(b, soni=10)`?", ["Yangi nusxa", "b ni o'zgartiradi", "Xato", "None"], "Asli qoladi."),
            ("`order=True` nima beradi?", ["Solishtirish amallari", "Saralangan maydonlar", "Tezlik", "Xesh"], "< > <= >=."),
            ("JSON uchun lug'at olish?", ["asdict(x)", "x.dict", "dict(x)", "x.json()"], "dataclasses.asdict."),
            ("`frozen=True` obyektga yozish?", ["FrozenInstanceError", "Ishlaydi", "Jim", "None"], "O'zgarmas."),
        ],
    },
    {
        "id": "25.3",
        "title": "Enum — nomlangan doimiy qiymatlar",
        "body": [
            ("p", "Buyurtma holati: `\"yangi\"`, `\"tolandi\"`... Kimdir `\"Yangi\"` yoki `\"tolandii\"` deb yozsa, xato jimgina ketadi. **Enum** — ruxsat etilgan qiymatlarning yopiq ro'yxati:"),
            ("life", "Svetoforda faqat uch rang bor. \"Pushti\" degan rang yo'q — uni yoqib bo'lmaydi."),
            ("code", {
                "code": '''from enum import Enum, auto


class Holat(Enum):
    YANGI = "yangi"
    TOLANDI = "tolandi"
    BEKOR = "bekor"

    @property
    def tugagan(self):
        return self is not Holat.YANGI


class Kun(Enum):
    DU = auto()
    SE = auto()


h = Holat.TOLANDI
print(h, h.name, h.value, h.tugagan)
print(Holat("bekor"), Holat["YANGI"], [x.name for x in Holat], Kun.SE.value)
print(h == "tolandi", h is Holat("tolandi"))
Holat("tolandii")''',
                "out": '''Holat.TOLANDI TOLANDI tolandi True
Holat.BEKOR Holat.YANGI ['YANGI', 'TOLANDI', 'BEKOR'] 2
False True''',
                "error": "ValueError: 'tolandii' is not a valid Holat",
                "lines": [(4, "Nomlar KATTA harfda — doimiylar."),
                          (10, "Enum'da metod va property ham bo'ladi."),
                          (15, "`auto()` — qiymatni o'zi beradi: 1, 2, ..."),
                          (21, "Qiymatdan (bazadan kelgan matn) Enum olish; nomidan — kvadrat qavs bilan."),
                          (22, "Oddiy Enum matnga **teng emas** — adashtirishdan himoya. Har a'zo yagona, shuning uchun `is` ishlaydi."),
                          (23, "Noto'g'ri qiymat darrov xato berdi.")],
            }),
            ("h", "match bilan"),
            ("code", {
                "code": '''from enum import Enum


class Rang(Enum):
    QIZIL = 1
    SARIQ = 2
    YASHIL = 3

    def keyingi(self):
        ranglar = list(Rang)
        return ranglar[(ranglar.index(self) + 1) % len(ranglar)]


def harakat(r: Rang) -> str:
    match r:
        case Rang.QIZIL:
            return "to'xta"
        case Rang.SARIQ:
            return "tayyorlan"
        case Rang.YASHIL:
            return "yur"


r = Rang.QIZIL
for _ in range(4):
    print(r.name, harakat(r), end="; ")
    r = r.keyingi()''',
                "out": '''QIZIL to'xta; SARIQ tayyorlan; YASHIL yur; QIZIL to'xta; ''',
                "lines": [(10, "Enum bo'ylab yurish — e'lon qilingan tartibda."),
                          (15, "Nuqtali nom — solishtirish. Hamma holat ko'rinib turibdi.")],
            }),
            ("h", "StrEnum, IntEnum va Flag"),
            ("code", {
                "code": '''import json
from enum import Flag, IntEnum, StrEnum, auto


class Rol(StrEnum):
    ADMIN = auto()
    MIJOZ = auto()


class Daraja(IntEnum):
    PAST = 1
    YUQORI = 3


class Ruxsat(Flag):
    OQISH = auto()
    YOZISH = auto()
    OCHIRISH = auto()


print(Rol.ADMIN == "admin", json.dumps({"rol": Rol.MIJOZ}), f"{Rol.ADMIN}")
print(Daraja.YUQORI > Daraja.PAST, Daraja.PAST + 1, sorted([Daraja.YUQORI, Daraja.PAST])[0].name)
r = Ruxsat.OQISH | Ruxsat.YOZISH
print(Ruxsat.YOZISH in r, Ruxsat.OCHIRISH in r, r.value)''',
                "out": '''True {"rol": "mijoz"} admin
True 2 PAST
True False 3''',
                "lines": [(5, "`StrEnum` (3.11+) — matn ham, Enum ham: JSON va bazaga qulay. `auto()` kichik harfli nom beradi."),
                          (10, "`IntEnum` — son sifatida solishtiriladi va qo'shiladi."),
                          (15, "`Flag` — bir nechtasini birga saqlash: ruxsatlar, sozlamalar."),
                          (24, "Qiymatlar 1, 2, 4 — ikkilik bitlar; `|` ularni birlashtiradi (3.4).")],
            }),
            ("summary", [
                "Enum — yopiq ro'yxat; xato qiymat darrov bilinadi.",
                "`Holat(\"qiymat\")`, `Holat[\"NOM\"]`, `.name`, `.value`.",
                "`StrEnum`/`IntEnum` — matn/son sifatida ham; `Flag` — birga bir nechta.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`from enum import Enum`\n`class A(Enum):`\n`    X = 5`\n`print(A.X.value, A(5).name)`", ["5 X"], "from enum import Enum\nclass A(Enum):\n    X = 5\nprint(A.X.value, A(5).name)"),
            ("Qiymatni o'zi beradigan funksiya?", ["auto()", "auto"]),
            ("Matn sifatida ham ishlaydigan Enum (3.11+)?", ["StrEnum"]),
        ],
        "quiz": [
            ("`Holat(\"yoq\")`?", ["ValueError", "None", "Yangi a'zo", "KeyError"], "Yopiq ro'yxat."),
            ("Oddiy Enum `== \"tolandi\"`?", ["False", "True", "Xato", "None"], "StrEnum'da True."),
            ("`Holat[\"YANGI\"]` nima bo'yicha?", ["Nom", "Qiymat", "Indeks", "Tartib"], "Kvadrat qavs."),
            ("Enum a'zolarini solishtirish?", ["is yoki ==", "Faqat .value", "< doim", "in"], "Yagona obyekt."),
            ("`Flag` nimaga qulay?", ["Ruxsatlar to'plami", "Matn", "Sana", "Saralash"], "| bilan."),
            ("`IntEnum` a'zosi + 1?", ["Son", "Xato", "Enum", "None"], "int sifatida."),
        ],
    },
]

HOMEWORK = [
    "1) `Kitob` dataclass (frozen, order=narx bo'yicha), `csv_qatoridan` classmethod bilan. 5 ta kitobni narx bo'yicha saralang.",
    "2) `BuyurtmaHolati` Enum: ruxsat etilgan o'tishlar (`YANGI → TOLANDI → YETKAZILDI`, istalganidan `BEKOR`). Noto'g'ri o'tishda xato.",
    "3) Fayl ruxsatlari uchun `Flag`: `rwx` matnidan `Ruxsat` yasovchi classmethod.",
]

EXTRA = [
    ("`@staticmethod` ga nima uzatiladi?", ["Faqat berilgan argumentlar", "self", "cls", "Ikkalasi"], "Mustaqil."),
    ("dataclass maydoni qanday e'lon qilinadi?", ["nom: tur", "nom = tur", "self.nom", "field nom"], "Tur izohi."),
    ("Enum nima uchun?", ["Ruxsat etilgan qiymatlar ro'yxati", "Saralash", "Sanash", "Tezlik"], "Yopiq."),
    ("`asdict(x)`?", ["Lug'at", "JSON matn", "Tuple", "Nusxa"], "dataclasses."),
    ("`cls` bola klassda?", ["Bola klass", "Ota klass", "object", "None"], "Chaqirilgan klass."),
    ("`list(Holat)`?", ["A'zolar tartib bilan", "Qiymatlar", "Nomlar", "Xato"], "E'lon tartibi."),
]
