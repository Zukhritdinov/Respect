"""28-mavzu: Tur izohlari va mypy.

STYLE = 2. Manbalar: Lutz "Learning Python" (6-nashr) 6-bob (Type Hinting), Python hujjati (typing), mypy hujjati.
Kod misollari Python'da ishga tushirilgan; mypy javoblari alohida muhitda mypy 2.4.1 bilan olingan (yig'uvchi muhitida mypy yo'q).
"""

STYLE = 2

TOPIC = {
    "id": 28,
    "group": "4-daraja: Professional Python",
    "title": "Tur izohlari va mypy",
    "emoji": "🏷️",
    "description": "To'plamlar va None turlari, TypedDict, Literal, umumiy (generic) funksiyalar, mypy bilan xatoni oldindan topish.",
}

LESSONS = [
    {
        "id": "28.1",
        "title": "Turlarni to'g'ri yozish",
        "body": [
            ("p", "2.5 va 13.4-darslarda tur izohlari bilan tanishdik. Ular ikki narsaga kerak: **odamga** (nima berish kerak, nima qaytadi) va **vositalarga** (muharrir, mypy, FastAPI)."),
            ("table", [
                ["Yozilishi", "Ma'nosi"],
                ["`list[int]`, `set[str]`", "Ichidagi tur"],
                ["`dict[str, float]`", "Kalit va qiymat"],
                ["`tuple[int, str]`, `tuple[int, ...]`", "Aniq shakl / istalgan uzunlik"],
                ["`int | str`", "Yoki"],
                ["`str | None`", "Bo'lmasligi mumkin"],
                ["`Callable[[int, int], int]`", "Funksiya: ikki int → int"],
                ["`Iterable[int]`, `Sequence[str]`", "\"Yurib chiqsa bo'ladi\", \"indeksi bor\""],
                ["`Literal[\"oq\", \"qora\"]`", "Faqat shu qiymatlar"],
            ]),
            ("code", {
                "code": '''from collections.abc import Callable, Iterable
from typing import Literal


def qolla(sonlar: Iterable[int], amal: Callable[[int], int]) -> list[int]:
    return [amal(x) for x in sonlar]


def tartibla(r: list[int], yonalish: Literal["osish", "kamayish"] = "osish") -> list[int]:
    return sorted(r, reverse=yonalish == "kamayish")


def topish(baza: dict[str, int], nom: str) -> int | None:
    return baza.get(nom)


print(qolla(range(4), lambda x: x * x), qolla({1}, abs))
print(tartibla([2, 9, 4], "kamayish"))
narx = topish({"non": 4000}, "sut")
print("yo'q" if narx is None else narx * 2)''',
                "out": '''[0, 1, 4, 9] [1]
[9, 4, 2]
yo'q''',
                "lines": [(5, "Parametrga **kengroq** tur yozing: `Iterable` — ro'yxat, to'plam, generator ham bo'laveradi."),
                          (9, "Faqat ikki so'z ruxsat etilgan. Xato yozsangiz, mypy aytadi."),
                          (20, "`None` bo'lishi mumkin — avval tekshiramiz. Tekshirilmasa, mypy ogohlantiradi.")],
            }),
            ("h", "Tuzilmalar: TypedDict va type"),
            ("code", {
                "code": '''from typing import NotRequired, TypedDict


class Talaba(TypedDict):
    ism: str
    ball: int
    guruh: NotRequired[str]


type Jurnal = dict[str, list[Talaba]]


def eng_yaxshi(r: list[Talaba]) -> Talaba:
    return max(r, key=lambda t: t["ball"])


j: Jurnal = {"A": [{"ism": "Ali", "ball": 85}, {"ism": "Lola", "ball": 92, "guruh": "A"}]}
print(eng_yaxshi(j["A"])["ism"], type(j["A"][0]).__name__)''',
                "out": '''Lola dict''',
                "lines": [(4, "Oddiy lug'at, lekin kalitlari va turlari ma'lum — JSON ma'lumot uchun qulay. Ishlash paytida u **oddiy `dict`**."),
                          (7, "Bu kalit bo'lmasligi ham mumkin."),
                          (10, "Uzun turga qisqa nom berish (3.12+).")],
            }),
            ("summary", [
                "`list[int]`, `dict[str, int]`, `X | None`, `Callable`, `Literal`.",
                "Parametrga keng (`Iterable`), natijaga aniq tur.",
                "`TypedDict` — kalitlari ma'lum lug'at; `type Nom = ...`.",
            ]),
        ],
        "exercises": [
            ("Matnlar ro'yxati yoki None: tipini yozing.", ["list[str] | None", "None | list[str]"]),
            ("Faqat belgilangan qiymatlarni bildiruvchi tip nomi?", ["Literal"]),
            ("Ikki int olib bool qaytaradigan funksiya turi: `Callable[____, bool]`", ["[int, int]", "[int,int]"]),
        ],
        "quiz": [
            ("`tuple[int, ...]`?", ["Istalgan sondagi int", "Aynan bitta", "Uch nuqta matni", "Xato"], "Uzunlik ixtiyoriy."),
            ("Parametrga `Iterable[int]` yozish foydasi?", ["Ro'yxat, set, generator ham mos", "Tezroq", "Faqat ro'yxat", "Tekshiradi"], "Keng tur."),
            ("TypedDict ishlash paytida?", ["Oddiy dict", "Klass obyekti", "Pydantic", "Xato"], "Faqat izoh."),
            ("Python izohlarni tekshiradimi?", ["Yo'q", "Ha", "Faqat Literal", "Faqat -O bilan"], "Vositalar."),
            ("`x: int = \"a\"`?", ["Ishlaydi, mypy xato deydi", "TypeError", "SyntaxError", "0"], "Tekshirilmaydi."),
            ("`str | None` qiymatni ishlatishdan oldin?", ["None tekshiruvi", "str() ga aylantirish", "Hech narsa", "print"], "is not None."),
        ],
    },
    {
        "id": "28.2",
        "title": "mypy va umumiy (generic) kod",
        "body": [
            ("p", "`mypy` kodni ishga tushirmasdan o'qiydi va turlar mos kelishini tekshiradi:"),
            ("shell", "pip install mypy\nmypy dokon.py\nmypy --strict dokon.py"),
            ("code", {
                "run": False,
                "title": "dokon.py",
                "code": '''def jami(narxlar: list[int]) -> int:
    return sum(narxlar)


def topish(baza: dict[str, int], nom: str) -> int | None:
    return baza.get(nom)


jami(["4000", "5000"])
print(topish({"non": 4000}, "sut") + 1)
natija: str = jami([1, 2])''',
                "lines": [(9, "Matnlar ro'yxati berildi, sonlar kutilgan."),
                          (10, "Natija `None` bo'lishi mumkin, unga 1 qo'shib bo'lmaydi."),
                          (11, "`int` natija `str` deb e'lon qilingan nomga yozilmoqda.")],
            }),
            ("code", {
                "run": False,
                "title": "mypy javobi",
                "code": '''dokon.py:9: error: List item 0 has incompatible type "str"; expected "int"  [list-item]
dokon.py:9: error: List item 1 has incompatible type "str"; expected "int"  [list-item]
dokon.py:10: error: Unsupported operand types for + ("None" and "int")  [operator]
dokon.py:10: note: Left operand is of type "int | None"
dokon.py:11: error: Incompatible types in assignment (expression has type "int", variable has type "str")  [assignment]
Found 4 errors in 1 file (checked 1 source file)''',
                "lines": [(3, "Eng qimmatli topilma — unutilgan `None`. Dastur ishga tushmasdan oldin bilindi.")],
            }),
            ("h", "Toraytirish: mypy kodingizni tushunadi"),
            ("code", {
                "code": '''def uzunlik(x: str | list[int] | None) -> int:
    if x is None:
        return 0
    if isinstance(x, str):
        return len(x.strip())
    return sum(x)


print(uzunlik(None), uzunlik("  ab "), uzunlik([1, 2]))''',
                "out": '''0 2 3''',
                "lines": [(4, "Shu yerdan keyin `x` — aniq `str`, `strip` xavfsiz."),
                          (6, "Qolgani faqat `list[int]` — mypy buni o'zi chiqarib oladi.")],
            }),
            ("h", "Generic: tur ham parametr"),
            ("p", "\"Ro'yxatning birinchisini qaytaradi\": ro'yxat matnli bo'lsa — matn, sonli bo'lsa — son. `Any` yozsak, bog'lanish yo'qoladi. Tur parametri uni saqlaydi (3.12+ yozuvi):"),
            ("code", {
                "code": '''from collections.abc import Callable


def birinchi[T](r: list[T], standart: T) -> T:
    return r[0] if r else standart


def guruhla[K, V](r: list[V], kalit: Callable[[V], K]) -> dict[K, list[V]]:
    natija: dict[K, list[V]] = {}
    for x in r:
        natija.setdefault(kalit(x), []).append(x)
    return natija


class Stek[T]:
    def __init__(self) -> None:
        self._r: list[T] = []

    def qosh(self, x: T) -> None:
        self._r.append(x)

    def ol(self) -> T | None:
        return self._r.pop() if self._r else None


print(birinchi([5, 6], 0), birinchi([], "bo'sh"))
print(guruhla(["olma", "anor", "nok"], len))
s = Stek[int]()
s.qosh(7)
print(s.ol(), s.ol())''',
                "out": '''5 bo'sh
{4: ['olma', 'anor'], 3: ['nok']}
7 None''',
                "lines": [(4, "`[T]` — tur parametri: nima kelsa, o'sha qaytadi."),
                          (8, "Ikki parametr: kalit turi va qiymat turi."),
                          (15, "Klass ham generic bo'ladi: `Stek[int]`, `Stek[str]`."),
                          (27, "`s.qosh(\"a\")` yozilsa, Python indamaydi, mypy esa xato deydi.")],
            }),
            ("tip", "Boshlanishiga hamma joyga izoh yozish shart emas: funksiya imzolaridan boshlang. `reveal_type(x)` — mypy `x` ni qaysi tur deb bilishini ko'rsatadi."),
            ("summary", [
                "`mypy fayl.py` — turlarni ishga tushirmasdan tekshirish.",
                "`is None`, `isinstance` turni toraytiradi.",
                "`def f[T](x: T) -> T`, `class Stek[T]` — generic.",
                "Imzolardan boshlang.",
            ]),
        ],
        "exercises": [
            ("Faylni qattiq rejimda tekshirish: `mypy ____ fayl.py`", ["--strict"]),
            ("Tur parametri bilan funksiya: `def f____(x: T) -> T:` (Python 3.12+)", ["[T]"]),
            ("Natija nima?\n`def f[T](r: list[T]) -> T: return r[-1]`\n`print(f([1, 2, 3]))`", ["3"], "def f[T](r: list[T]) -> T: return r[-1]\nprint(f([1, 2, 3]))"),
        ],
        "quiz": [
            ("mypy kodni ishga tushiradimi?", ["Yo'q", "Ha", "Faqat testlarni", "Qisman"], "Statik."),
            ("Generic nima uchun?", ["Kirish va chiqish turi bog'lanishini saqlash", "Tezlik", "Xotira", "Tekshirishni o'chirish"], "T."),
            ("`Any` kamchiligi?", ["Tekshiruv yo'qoladi", "Sekin", "Xato", "Taqiqlangan"], "Hammasi mumkin."),
            ("`isinstance` dan keyin mypy?", ["Turni toraytiradi", "E'tibor bermaydi", "Xato beradi", "Any qiladi"], "Tushunadi."),
            ("Qayerdan boshlash kerak?", ["Funksiya imzolaridan", "Hamma o'zgaruvchidan", "Testlardan", "Sinf nomlaridan"], "Eng foydali."),
            ("`Stek[int]` ga matn qo'shilsa Python'da?", ["Ishlaydi", "TypeError", "ValueError", "None"], "Faqat mypy aytadi."),
        ],
    },
]

HOMEWORK = [
    "1) 13-mavzudagi uy vazifalaringizga to'liq tur izohlari yozing va `mypy --strict` ni toza o'tkazing.",
    "2) `Natija[T]` generic dataclass: `qiymat: T | None`, `xato: str | None`; `yoki(standart: T) -> T` metodi.",
    "3) API javobi uchun `TypedDict` lar (foydalanuvchi, manzil, buyurtmalar) yozing.",
]

EXTRA = [
    ("`Callable[[str], int]`?", ["str olib int qaytaradigan funksiya", "Ro'yxat", "Klass", "Xato"], "Funksiya turi."),
    ("`NotRequired` qayerda?", ["TypedDict kalitida", "Funksiyada", "Enum'da", "Importda"], "Ixtiyoriy kalit."),
    ("`reveal_type(x)` kim uchun?", ["mypy", "Python", "Foydalanuvchi", "Brauzer"], "Tekshiruvda."),
    ("Literal foydasi?", ["Xato qiymat oldindan bilinadi", "Tezlik", "Tarjima", "Saralash"], "Cheklangan."),
    ("`type X = ...` qaysi versiyadan?", ["3.12", "3.6", "2.7", "3.14"], "Tur nomi."),
    ("Tur izohlarini kim haqiqatan tekshiradi (ishlash paytida)?", ["Pydantic/FastAPI", "Python", "mypy", "Hech kim"], "FastAPI kursi."),
]
