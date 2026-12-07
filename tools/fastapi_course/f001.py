"""1-mavzu: Python tiplari (FastAPI hujjati: Python Types Intro).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Python Types Intro), Python hujjati (typing), Pydantic hujjati (Models, Conversion Table).
Hamma Python misoli ishga tushirib tekshirilgan (Python 3.14, Pydantic 2.14). mypy yig'uvchi muhitida yo'q: uning natijasi alohida muhitda
mypy 2.4.1 bilan olingan. Muharrir haqidagi gaplar umumiy tajribaga asoslangan.
"""

STYLE = 2

TOPIC = {
    "id": 1,
    "group": "1-qism: Asoslar",
    "title": "Python tiplari",
    "emoji": "🐍",
    "description": "Tip ko'rsatmalari (type hints): nima, kim tekshiradi, ro'yxat va lug'at tiplari, None, Pydantic modellari, Annotated va FastAPI ulardan qanday foydalanadi.",
}

LESSONS = [
    {
        "id": "1.1",
        "title": "Tip ko'rsatmasi nima va uni kim tekshiradi?",
        "body": [
            ("life", "Qutiga \"SHISHA — ehtiyot bo'ling\" yorlig'i yopishtirilgan. Yorliq qutini o'zgartirmaydi, lekin uni ko'targan odam nima bilan ishlayotganini **oldindan** biladi."),
            ("p", "Python'da funksiya parametri yoniga ikki nuqta bilan turini yozish mumkin. Bu **tip ko'rsatmasi** (type hint) deyiladi. Qaytadigan qiymat turi esa strelka `->` bilan yoziladi:"),
            ("code", {
                "code": '''def toliq_ism(ism: str, familiya: str) -> str:
    return ism.title() + " " + familiya.title()


print(toliq_ism("ali", "valiyev"))
print(toliq_ism.__annotations__)''',
                "out": '''Ali Valiyev
{'ism': <class 'str'>, 'familiya': <class 'str'>, 'return': <class 'str'>}''',
                "lines": [(1, "`ism: str` — \"ism matn bo'ladi\". `-> str` — \"funksiya matn qaytaradi\"."),
                          (2, "`title()` — har so'zning birinchi harfini katta qiladi. Muharrir `ism` matn ekanini bilgani uchun `ism.` deb yozganda matn metodlarini taklif qiladi."),
                          (6, "Python ko'rsatmalarni funksiyada saqlab qo'yadi. Dasturlar (FastAPI ham) ularni **o'qiy oladi** — butun kursning siri shu.")],
            }),
            ("warn", "`ism: str` va `ism = \"ali\"` — boshqa-boshqa narsa. Ikki nuqta — **turi**, tenglik — **standart qiymati**. Ikkalasi birga ham bo'ladi: `ism: str = \"ali\"`."),
            ("h3", "Python tipni tekshiradimi?"),
            ("p", "Yo'q! Bu eng ko'p adashiladigan joy. Ko'rsatma yolg'on bo'lsa ham Python indamaydi:"),
            ("code", {
                "code": '''def ikki_baravar(son: int) -> int:
    return son * 2


print(ikki_baravar(21))
print(ikki_baravar("ha"))


def salom(ism: str) -> str:
    return ism.title()


try:
    salom(5)
except AttributeError as e:
    print("AttributeError:", e)''',
                "out": "42\nhaha\nAttributeError: 'int' object has no attribute 'title'",
                "lines": [(6, "Son o'rniga matn berdik. Python xato bermadi: matnni ikki marta takrorladi. Dastur **jimgina noto'g'ri** ishladi."),
                          (14, "Bu yerda xato chiqdi, lekin tip uchun emas — sonda `title` metodi yo'qligi uchun.")],
            }),
            ("table", [
                ["Kim", "Qachon tekshiradi"],
                ["Muharrir (PyCharm, VS Code)", "Kod yozayotganda — qizil yoki sariq chiziq"],
                ["`mypy`, `pyright`", "Buyruq berilganda, kod ishga tushmasdan (1.2)"],
                ["Pydantic va FastAPI", "Dastur ishlayotganda — kelgan ma'lumotni (1.7)"],
                ["Python'ning o'zi", "Tekshirmaydi"],
            ]),
            ("summary", [
                "`parametr: tip` va `-> tip` — tip ko'rsatmalari.",
                "Python ularni saqlaydi, lekin tekshirmaydi.",
                "Tekshiruvchilar: muharrir, mypy, Pydantic/FastAPI.",
                "Keyingi dars: xatoni ishga tushirmasdan topish.",
            ]),
        ],
        "exercises": [
            ("Funksiya butun son qaytarishini ko'rsating: `def yosh() ____ :`", ["-> int", "->int"]),
            ("`narx` parametri kasr son ekanini yozing: `def tolov(narx____):`", [": float", ":float"]),
        ],
        "quiz": [
            ("`def f(x: int)` ga matn berilsa, Python?", ["Tekshirmaydi", "TypeError beradi", "O'giradi", "Ogohlantiradi"], "Ko'rsatma xolos."),
            ("`ism: str = \"ali\"` da `\"ali\"` nima?", ["Standart qiymat", "Tip", "Izoh", "Xato"], "Tenglik."),
            ("Qaytish turi qanday yoziladi?", ["-> str", ": str", "= str", "return str"], "Strelka."),
            ("Tip ko'rsatmalari qayerda saqlanadi?", ["funksiyaning __annotations__ ida", "Alohida faylda", "Saqlanmaydi", "Bazada"], "Dastur o'qiy oladi."),
            ("Dastur ishlayotganda kelgan ma'lumotni kim tekshiradi?", ["Pydantic/FastAPI", "Python", "print", "Muharrir"], "1.7."),
        ],
    },
    {
        "id": "1.2",
        "title": "Xatoni ishga tushirmasdan topish: mypy",
        "body": [
            ("life", "Imlo tekshiruvchi xatoni xatni yuborishingizdan **oldin** qizil chiziq bilan ko'rsatadi. mypy ham shunday — mijoz topmasidan oldin."),
            ("p", "`mypy` kodni ishga tushirmaydi, faqat o'qiydi va tiplar mos kelishini tekshiradi. Uch xatosi bor faylni beramiz:"),
            ("code", {
                "run": False,
                "title": "narx.py",
                "code": '''def chegirma(narx: int, foiz: int) -> int:
    return narx - narx * foiz // 100


def xabar(nom: str, narx: int) -> str:
    return nom + " narxi: " + narx


def topish(nom: str) -> str | None:
    baza = {"non": "Yumshoq non"}
    return baza.get(nom)


chegirma("5000", 10)
print(topish("sut").upper())''',
                "lines": [(6, "Matnga son qo'shib bo'lmaydi. Bu qator faqat `xabar` chaqirilganda portlardi — balki mijoz oldida."),
                          (14, "Son o'rniga matn. Formadan kelgan qiymat bilan tez-tez bo'ladi."),
                          (15, "`topish` hech narsa topmasa `None` qaytaradi; `None` da `upper` yo'q.")],
            }),
            ("shell", "pip install mypy\nmypy narx.py"),
            ("code", {
                "run": False,
                "title": "mypy 2.4.1 javobi",
                "code": '''narx.py:6: error: Unsupported operand types for + ("str" and "int")  [operator]
narx.py:14: error: Argument 1 to "chegirma" has incompatible type "str"; expected "int"  [arg-type]
narx.py:15: error: Item "None" of "str | None" has no attribute "upper"  [union-attr]
Found 3 errors in 1 file (checked 1 source file)''',
                "lines": [(1, "`fayl:qator` — aynan qayerda. Qavs ichidagi nom — xato turi, uni internetdan qidirish mumkin."),
                          (3, "Eng qimmatli topilma: \"None bo'lishi ham mumkin, tekshirmadingiz\".")],
            }),
            ("p", "Tuzatilgan variant. Uni mypy xatosiz qabul qiladi, biz esa ishga tushirib ham ko'ramiz:"),
            ("code", {
                "code": '''def chegirma(narx: int, foiz: int) -> int:
    return narx - narx * foiz // 100


def xabar(nom: str, narx: int) -> str:
    return f"{nom} narxi: {narx}"


def topish(nom: str) -> str | None:
    baza = {"non": "Yumshoq non"}
    return baza.get(nom)


print(chegirma(5000, 10))
print(xabar("Non", 5000))
topildi = topish("sut")
if topildi is not None:
    print(topildi.upper())
else:
    print("topilmadi")''',
                "out": '''4500
Non narxi: 5000
topilmadi''',
                "lines": [(6, "f-string sonni matnga o'zi aylantiradi."),
                          (17, "`None` ni ajratdik. Shundan keyin mypy `topildi` aniq matn ekanini biladi.")],
            }),
            ("tip", "Boshlanishiga muharrirdagi tekshiruv yetadi: PyCharm'da tayyor, VS Code'da Pylance kengaytmasida `typeCheckingMode` ni `basic` qiling. mypy'ni jamoaviy loyihada qo'shing."),
            ("summary", [
                "mypy kodni ishga tushirmasdan tip xatolarini topadi.",
                "Eng ko'p foydasi — unutilgan `None` tekshiruvi.",
                "Muharrirlar ham xuddi shu ishni yozayotganda qiladi.",
                "Keyingi dars: oddiy tiplar.",
            ]),
        ],
        "exercises": [
            ("`main.py` ni mypy bilan tekshirish buyrug'i?", ["mypy main.py"]),
            ("`str | None` qiymatni ishlatishdan oldin shart: `if x ____ None:`", ["is not"]),
        ],
        "quiz": [
            ("mypy kodni ishga tushiradimi?", ["Yo'q, faqat o'qiydi", "Ha", "Faqat testlarni", "Yarmini"], "Statik tahlil."),
            ("`nom + narx` (str va int)?", ["TypeError", "Birlashadi", "0", "None"], "Turlar mos emas."),
            ("`d.get(\"yoq\")` nima qaytaradi?", ["None", "Xato", "0", "Bo'sh matn"], "Kalit yo'q."),
            ("mypy javobidagi `narx.py:15`?", ["Fayl va qator", "Versiya", "Xatolar soni", "Port"], "Joyi."),
            ("Muharrir tekshiruvi qachon ishlaydi?", ["Yozayotganda", "Ishga tushganda", "Serverda", "Hech qachon"], "Darhol."),
        ],
    },
    {
        "id": "1.3",
        "title": "Oddiy tiplar va Any",
        "body": [
            ("p", "Eng ko'p ishlatiladigan beshta oddiy tip va \"istalgan narsa\" degan `Any`:"),
            ("table", [
                ["Tip", "Nima", "Misol"],
                ["`str`", "Matn", "`\"salom\"`"],
                ["`int`", "Butun son", "`42`"],
                ["`float`", "Kasr son", "`3.14`"],
                ["`bool`", "Ha yoki yo'q", "`True`, `False`"],
                ["`bytes`", "Baytlar (fayl, tarmoq)", "`b\"abc\"`"],
                ["`Any`", "Istalgan narsa — tekshirma", "hammasi"],
            ]),
            ("p", "Bu tiplarda uch qiziq joy bor. Ularni hozir bilib qo'ysangiz, keyin ko'p vaqt tejaysiz:"),
            ("code", {
                "code": '''from decimal import Decimal

print(isinstance(True, int), True + True)
print(0.1 + 0.2, 0.1 + 0.2 == 0.3)
print(Decimal("0.1") + Decimal("0.2"), 2 ** 70)
print("salom".encode(), b"abc"[0], len("o'zbek"), len("ёш".encode()))''',
                "out": '''True 2
0.30000000000000004 False
0.3 1180591620717411303424
b'salom' 97 6 4''',
                "lines": [(3, "`bool` aslida `int` ning turi: `True` — 1. Shuning uchun \"son keldimi?\" tekshiruvidan `True` ham o'tib ketadi."),
                          (4, "Kasrlar kompyuterda aniq saqlanmaydi. Pul uchun `float` ishlatmang."),
                          (5, "Pul uchun `Decimal` (14.3) yoki butun son (so'm, tiyin). Butun sonning esa chegarasi yo'q."),
                          (6, "Matn va baytlar boshqa-boshqa: `encode()` matnni baytlarga aylantiradi. Kirill harfi ikki bayt egallaydi.")],
            }),
            ("h3", "Any — tekshiruvni o'chirish"),
            ("code", {
                "code": '''from typing import Any


def chiqar(narsa: Any) -> None:
    print(type(narsa).__name__, narsa)


for x in [5, "matn", None, [1, 2], {"a": 1}]:
    chiqar(x)''',
                "out": '''int 5
str matn
NoneType None
list [1, 2]
dict {'a': 1}''',
                "lines": [(4, "`-> None` — funksiya hech narsa qaytarmaydi. `Any` — muharrir ham, mypy ham bu parametrni **tekshirmaydi** va yordam bermaydi."),
                          (9, "Hammasi o'tdi. `Any` ni faqat haqiqatan har xil ma'lumot kelganda ishlating.")],
            }),
            ("summary", [
                "Oddiy tiplar: `str`, `int`, `float`, `bool`, `bytes`.",
                "`True` — bu 1; pul uchun `float` emas.",
                "`Any` tekshiruvni o'chiradi — kam ishlating.",
                "Keyingi dars: ro'yxat va lug'at tiplari.",
            ]),
        ],
        "exercises": [
            ("\"Istalgan tip\" degan ko'rsatma nomi (`typing` dan)?", ["Any"]),
            ("Hech narsa qaytarmaydigan funksiya: `def f() -> ____:`", ["None"]),
        ],
        "quiz": [
            ("`isinstance(True, int)`?", ["True", "False", "Xato", "None"], "bool — int turi."),
            ("Pul uchun yaramaydigan tip?", ["float", "int", "Decimal", "Hammasi yaraydi"], "Aniqlik."),
            ("`Any` parametrda muharrir yordami?", ["Yo'q", "To'liq", "Faqat matn uchun", "Faqat son uchun"], "Tekshirilmaydi."),
            ("`b\"abc\"` qaysi tip?", ["bytes", "str", "bool", "list"], "Baytlar."),
            ("Python'da eng katta `int`?", ["Chegara yo'q", "2 147 483 647", "2**63", "999999999"], "Xotira yetguncha."),
        ],
    },
    {
        "id": "1.4",
        "title": "Ro'yxat, lug'at va ichma-ich tiplar",
        "body": [
            ("life", "\"Savat\" desangiz, ichida nima borligi noma'lum. \"Olmalar savati\" desangiz — aniq. `list` — savat, `list[str]` — matnlar savati."),
            ("p", "To'plamlarning **ichidagi** tipi kvadrat qavsda yoziladi:"),
            ("table", [
                ["Yozilishi", "Ma'nosi", "Misol"],
                ["`list[str]`", "Matnlar ro'yxati", "`[\"non\", \"sut\"]`"],
                ["`tuple[int, str]`", "Aynan ikki element: son va matn", "`(1, \"a\")`"],
                ["`tuple[int, ...]`", "Istalgan sondagi butun sonlar", "`(1, 2, 3)`"],
                ["`set[int]`", "Takrorlanmaydigan sonlar", "`{1, 2}`"],
                ["`dict[str, float]`", "Kalit — matn, qiymat — kasr son", "`{\"non\": 3.5}`"],
            ]),
            ("code", {
                "code": '''def jami(savat: dict[str, int], narxlar: dict[str, int]) -> int:
    summa = 0
    for nom, soni in savat.items():
        summa += narxlar[nom] * soni
    return summa


def eng_uzun(sozlar: list[str]) -> str:
    return max(sozlar, key=len)


print(jami({"non": 2, "sut": 1}, {"non": 5000, "sut": 12000}))
print(eng_uzun(["olma", "tarvuz", "nok"]))
print(sorted(set(["uy", "ish", "uy"])))''',
                "out": '''22000
tarvuz
['ish', 'uy']''',
                "lines": [(1, "\"Lug'at: kaliti matn, qiymati butun son\". Parametr nomi va tipidan vazifasi tushunarli."),
                          (3, "Muharrir `nom` — matn, `soni` — son ekanini o'zi biladi."),
                          (8, "`list[str]` bo'lgani uchun har element matn: `len` ishlaydi."),
                          (14, "`set` takrorni olib tashlaydi, lekin tartibni saqlamaydi — shuning uchun `sorted`.")],
            }),
            ("h3", "Ichma-ich tiplar"),
            ("p", "Ularni **tashqaridan ichkariga** o'qing: `dict[str, list[int]]` — \"lug'at; kaliti matn; qiymati — butun sonlar ro'yxati\"."),
            ("code", {
                "code": '''def ortacha(baholar: dict[str, list[int]]) -> dict[str, float]:
    return {ism: sum(b) / len(b) for ism, b in baholar.items()}


type Koordinata = tuple[float, float]


def yuqoridagi(nuqtalar: list[Koordinata]) -> Koordinata:
    return max(nuqtalar, key=lambda n: n[1])


print(ortacha({"Ali": [5, 4, 5], "Vali": [3, 4]}))
print(yuqoridagi([(1.0, 2.0), (0.5, 9.0)]))''',
                "out": '''{'Ali': 4.666666666666667, 'Vali': 3.5}
(0.5, 9.0)''',
                "lines": [(1, "Kirish: o'quvchi → baholar ro'yxati. Chiqish: o'quvchi → o'rtacha."),
                          (5, "Uzun tipga **nom** berish (Python 3.12+). Kod o'qishli bo'ladi va bir joyda o'zgaradi."),
                          (8, "\"Koordinatalar ro'yxati\".")],
            }),
            ("tip", "Eski kodda `List[str]`, `Dict[str, int]` (`typing` dan) uchraydi — Python 3.9 gacha shunday yozilgan. Endi kichik harf bilan yozing."),
            ("summary", [
                "Ichidagi tip kvadrat qavsda: `list[str]`, `dict[str, int]`.",
                "`tuple[int, str]` — aniq tuzilish, `tuple[int, ...]` — istalgan son.",
                "Uzun tipga `type Nom = ...` bilan nom bering.",
                "Keyingi dars: None va \"yoki\".",
            ]),
        ],
        "exercises": [
            ("Butun sonlar ro'yxati tipini yozing.", ["list[int]"]),
            ("Kaliti matn, qiymati matnlar ro'yxati bo'lgan lug'at tipi?", ["dict[str, list[str]]", "dict[str,list[str]]"]),
        ],
        "quiz": [
            ("`tuple[int, int, str]` da nechta element?", ["Aynan 3", "Istalgancha", "Kamida 3", "1"], "Har joyning tipi."),
            ("`set[int]` xususiyati?", ["Takrorsiz, tartibsiz", "Tartibli", "Takrorli", "O'zgarmas"], "To'plam."),
            ("`dict[str, float]` da `float` nima?", ["Qiymat tipi", "Kalit tipi", "Uzunlik", "Standart qiymat"], "Ikkinchisi."),
            ("`list[list[int]]`?", ["Ro'yxatlar ro'yxati", "Xato", "Lug'at", "Ikki son"], "Matritsa."),
            ("Hozir to'g'ri yozuv?", ["list[str]", "List[str] majburiy", "list(str)", "[str]"], "Python 3.9+."),
        ],
    },
    {
        "id": "1.5",
        "title": "Union va None: \"yoki\" va \"bo'lmasligi mumkin\"",
        "body": [
            ("life", "Eshikda \"pasport **yoki** haydovchilik guvohnomasi\" yozilgan — ikkisidan biri bo'lsa bas. Anketada \"telefon (**bo'lmasligi mumkin**)\" — bo'sh qoldirsa ham bo'ladi."),
            ("p", "Vertikal chiziq `|` — \"yoki\". `str | None` — \"matn yoki hech narsa\". Bu yerda ikki xil \"ixtiyoriy\" bor va ularni hamma adashtiradi:"),
            ("code", {
                "code": '''def a(ism: str | None) -> str:
    return "mehmon" if ism is None else ism


def b(ism: str | None = None) -> str:
    return "mehmon" if ism is None else ism


print(a("Ali"), a(None), b("Ali"), b(None), b())
try:
    a()
except TypeError as e:
    print("TypeError:", e)''',
                "out": "Ali mehmon Ali mehmon mehmon\nTypeError: a() missing 1 required positional argument: 'ism'",
                "lines": [(1, "Qiymat `None` **bo'lishi mumkin**, lekin uni **berish shart**."),
                          (5, "Endi bermasa ham bo'ladi: ixtiyoriylikni **`= None`** beradi, `| None` emas."),
                          (11, "`a()` — argument berilmadi. FastAPI'da ham shunday: birinchisi majburiy parametr, ikkinchisi ixtiyoriy (82.1).")],
            }),
            ("h3", "None ni qanday tekshirish kerak?"),
            ("p", "Ko'pchilik `if x:` deb yozadi. Bu yerda tuzoq bor — 0, bo'sh matn va bo'sh ro'yxat ham \"yolg'on\" hisoblanadi:"),
            ("code", {
                "code": '''def chegirma_xato(foiz: int | None) -> str:
    return f"{foiz}%" if foiz else "berilmagan"


def chegirma(foiz: int | None) -> str:
    return f"{foiz}%" if foiz is not None else "berilmagan"


for x in [10, 0, None]:
    print(x, "|", chegirma_xato(x), "|", chegirma(x))''',
                "out": '''10 | 10% | 10%
0 | berilmagan | 0%
None | berilmagan | berilmagan''',
                "lines": [(2, "`if foiz` — 0 foiz ataylab berilgan bo'lsa ham \"berilmagan\" deydi. Xato!"),
                          (6, "`is not None` — faqat `None` ni ajratadi.")],
            }),
            ("h3", "Bir nechta tip"),
            ("code", {
                "code": '''def izla(kalit: int | str) -> str:
    if isinstance(kalit, int):
        return f"{kalit}-raqamli mahsulot"
    return f"nomi {kalit.lower()!r} bo'lgan mahsulot"


print(izla(7))
print(izla("NON"))''',
                "out": '''7-raqamli mahsulot
nomi 'non' bo'lgan mahsulot''',
                "lines": [(1, "Son yoki matn qabul qiladi. Eski yozuvi: `Union[int, str]`."),
                          (2, "`isinstance` bilan ajratamiz. Shundan keyin muharrir har shoxda aniq tipni biladi: pastda `kalit` — faqat matn, `lower` ishlaydi.")],
            }),
            ("summary", [
                "`int | str` — yoki; `str | None` — bo'lmasligi mumkin.",
                "Ixtiyoriylikni `= None` beradi, `| None` emas.",
                "`None` ni `is None` / `is not None` bilan tekshiring.",
                "Keyingi dars: klasslar tip sifatida.",
            ]),
        ],
        "exercises": [
            ("Matn yoki `None`, standart qiymati `None`: `q: ____`", ["str | None = None", "str|None = None", "str|None=None", "str | None=None"]),
            ("Son yoki matn tipini yozing.", ["int | str", "str | int", "int|str", "str|int"]),
        ],
        "quiz": [
            ("`def f(x: str | None)` ni `f()` deb chaqirsak?", ["TypeError", "x = None", "x = \"\"", "Ishlaydi"], "Berish shart."),
            ("Parametrni ixtiyoriy qiladigan narsa?", ["= None (standart qiymat)", "| None", "Optional nomi", "? belgisi"], "Standart qiymat."),
            ("`if x:` da `x = 0`?", ["Yolg'on hisoblanadi", "Rost", "Xato", "None"], "Tuzoq."),
            ("`None` ni to'g'ri tekshirish?", ["x is None", "x == False", "not x", "x = None"], "is."),
            ("`isinstance(x, int)` dan keyin muharrir?", ["x ni int deb biladi", "Hech narsa bilmaydi", "x ni str deydi", "Xato beradi"], "Toraytirish."),
        ],
    },
    {
        "id": "1.6",
        "title": "Klasslar tip sifatida",
        "body": [
            ("life", "\"Mashina\" chizmasi — klass. \"Mening oq Cobaltim\" — chizmadan yasalgan haqiqiy mashina, ya'ni **nusxa** (obyekt). Haydovchi chizmani emas, mashinani so'raydi."),
            ("p", "O'z klassingizni ham tip qilib yozsa bo'ladi. `odam: Odam` — \"shu klassdan yasalgan **obyekt** beriladi\":"),
            ("code", {
                "code": '''class Odam:
    def __init__(self, ism: str, yosh: int):
        self.ism = ism
        self.yosh = yosh


def tanishtir(odam: Odam) -> str:
    return f"{odam.ism}, {odam.yosh} yosh"


print(tanishtir(Odam("Ali", 20)))
for notogri in [Odam, "Ali"]:
    try:
        tanishtir(notogri)
    except AttributeError as e:
        print("AttributeError:", e)''',
                "out": "Ali, 20 yosh\nAttributeError: type object 'Odam' has no attribute 'ism'\nAttributeError: 'str' object has no attribute 'ism'",
                "lines": [(7, "Muharrir `odam.` deb yozganda `ism` va `yosh` ni taklif qiladi."),
                          (12, "Klassning o'zi ham, oddiy matn ham yaramaydi — ikkalasida `ism` yo'q. Python buni faqat `odam.ism` ga yetganda bildi, mypy esa oldindan aytardi.")],
            }),
            ("h3", "dataclass: kamroq yozish"),
            ("p", "Faqat ma'lumot saqlaydigan klassda `__init__` ni qo'lda yozish zerikarli. `@dataclass` uni **tip ko'rsatmalaridan** yasab beradi — ko'rsatmalar \"shunchaki izoh\" emasligiga birinchi misol:"),
            ("code", {
                "code": '''from dataclasses import dataclass, field


@dataclass
class Talaba:
    ism: str
    kurs: int = 1
    fanlar: list[str] = field(default_factory=list)


a = Talaba("Ali")
b = Talaba("Vali", kurs=3)
a.fanlar.append("Python")
print(a)
print(b)
print(Talaba("Ali") == Talaba("Ali"), Talaba(ism=5, kurs="uch"))''',
                "out": '''Talaba(ism='Ali', kurs=1, fanlar=['Python'])
Talaba(ism='Vali', kurs=3, fanlar=[])
True Talaba(ism=5, kurs='uch', fanlar=[])''',
                "lines": [(4, "Dekorator `ism`, `kurs`, `fanlar` ko'rsatmalarini o'qib, `__init__`, chiroyli chiqarish va solishtirishni yasaydi."),
                          (8, "Ro'yxat uchun `default_factory`: har talabaga **yangi** ro'yxat. `= []` yozilsa, dataclass xato beradi."),
                          (14, "Ali'ning ro'yxati o'zgardi, Vali'niki emas."),
                          (16, "Dataclass tipni **tekshirmaydi**: ism — son, kurs — matn bo'lib ketdi. Buni keyingi darsdagi Pydantic hal qiladi.")],
            }),
            ("table", [
                ["FastAPI'da klass-tip", "Qayerda"],
                ["Pydantic model", "So'rov tanasi va javob (6-mavzu)"],
                ["`Request`", "So'rovning o'zi (65-mavzu)"],
                ["Bog'liqlik klassi", "`Depends(Klass)` (31-mavzu)"],
                ["`UploadFile`", "Yuklangan fayl (24-mavzu)"],
            ]),
            ("summary", [
                "`x: Klass` — shu klassning obyekti kutiladi.",
                "`@dataclass` ko'rsatmalardan `__init__` yasaydi, lekin tekshirmaydi.",
                "Ro'yxat uchun `field(default_factory=list)`.",
                "Keyingi dars: tekshiruvchi Pydantic.",
            ]),
        ],
        "exercises": [
            ("Ma'lumot klassi yasovchi dekorator?", ["@dataclass", "dataclass"]),
            ("Dataclass'da bo'sh ro'yxat: `field(____=list)`", ["default_factory"]),
        ],
        "quiz": [
            ("`odam: Odam` ga nima beriladi?", ["Odam(...) obyekti", "Odam klassi", "Odam so'zi", "Istalgan narsa"], "Nusxa."),
            ("`@dataclass` nimani o'qiydi?", ["Tip ko'rsatmalarini", "Izohlarni", "Faylni", "Bazani"], "Annotatsiya."),
            ("Dataclass tipni tekshiradimi?", ["Yo'q", "Ha", "Faqat int", "Faqat str"], "Pydantic tekshiradi."),
            ("`fanlar: list[str] = []` dataclass'da?", ["Xato beradi", "Ishlaydi", "None bo'ladi", "Umumiy ro'yxat"], "default_factory."),
            ("`Talaba(\"Ali\") == Talaba(\"Ali\")`?", ["True", "False", "Xato", "None"], "Maydonlar solishtiriladi."),
        ],
    },
    {
        "id": "1.7",
        "title": "Pydantic: tekshiruvchi va o'giruvchi",
        "body": [
            ("life", "Chegara posti: kelgan hujjatni qolip bilan solishtiradi, mayda narsani to'g'rilaydi, noto'g'risini **qaytarib yuboradi** va sababini aytadi."),
            ("p", "**Pydantic** — tip ko'rsatmalariga qarab ma'lumotni haqiqatan **tekshiradigan** kutubxona. FastAPI butunlay shunga tayanadi. Klass `BaseModel` dan meros oladi:"),
            ("code", {
                "code": '''from datetime import datetime

from pydantic import BaseModel


class Foydalanuvchi(BaseModel):
    id: int
    ism: str = "Mehmon"
    kelgan: datetime | None = None
    dostlar: list[int] = []


kelgan_malumot = {"id": "123", "kelgan": "2026-01-05 12:22", "dostlar": [1, "2"], "yashirin": "x"}
f = Foydalanuvchi(**kelgan_malumot)
print(f)
print(f.id + 1, f.kelgan.year, f.model_dump())''',
                "out": '''id=123 ism='Mehmon' kelgan=datetime.datetime(2026, 1, 5, 12, 22) dostlar=[1, 2]
124 2026 {'id': 123, 'ism': 'Mehmon', 'kelgan': datetime.datetime(2026, 1, 5, 12, 22), 'dostlar': [1, 2]}''',
                "lines": [(7, "Standart qiymati yo'q — **majburiy** maydon."),
                          (10, "Pydantic'da `= []` xavfsiz: har obyektga yangi ro'yxat beriladi (dataclass'dan farqi)."),
                          (14, "`**` lug'at kalitlarini argumentlarga yoyadi: `id=\"123\", kelgan=...`."),
                          (15, "Matnlar kerakli turga **o'girildi**: `\"123\"` → `123`, sana matni → `datetime`, `\"2\"` → `2`. Noma'lum `yashirin` tashlab yuborildi."),
                          (16, "Endi bemalol hisoblasa bo'ladi. `model_dump()` — obyektni lug'atga aylantiradi.")],
            }),
            ("h3", "Nima o'giriladi, nima rad etiladi?"),
            ("code", {
                "code": '''from pydantic import BaseModel, ValidationError


class M(BaseModel):
    son: int = 0
    matn: str = ""
    ha: bool = False
    royxat: list[int] = []


def sina(**kw):
    (nom, qiymat), = kw.items()
    try:
        print(f"{nom} = {qiymat!r} -> {getattr(M(**kw), nom)!r}")
    except ValidationError as e:
        print(f"{nom} = {qiymat!r} -> RAD: {e.errors()[0]['type']}")


for q in ["12", "12.0", 12.0, 12.5, "12.5", "abc", True, None]:
    sina(son=q)
sina(matn=5)
for q in ["yes", 1, 2]:
    sina(ha=q)
for q in [(1, "2"), "123", [1, "x"]]:
    sina(royxat=q)''',
                "out": '''son = '12' -> 12
son = '12.0' -> 12
son = 12.0 -> 12
son = 12.5 -> RAD: int_from_float
son = '12.5' -> RAD: int_parsing
son = 'abc' -> RAD: int_parsing
son = True -> 1
son = None -> RAD: int_type
matn = 5 -> RAD: string_type
ha = 'yes' -> True
ha = 1 -> True
ha = 2 -> RAD: bool_parsing
royxat = (1, '2') -> [1, 2]
royxat = '123' -> RAD: list_type
royxat = [1, 'x'] -> RAD: int_parsing''',
                "lines": [(12, "Bitta argumentni nomi va qiymatiga ajratamiz."),
                          (19, "Aniq o'girsa bo'ladigani o'giriladi: `\"12.0\"` → 12. Lekin 12.5 **yaxlitlanmaydi** — ma'lumot yo'qolardi. `True` esa 1 bo'ldi (1.3)."),
                          (21, "Teskarisi ishlamaydi: son matnga o'girilmaydi."),
                          (22, "`bool` uchun `yes`, `1`, `on`, `true` ... qabul qilinadi; 2 esa yo'q."),
                          (24, "Kortej ro'yxatga o'tadi, matn esa ro'yxat emas. Ro'yxat ichidagi har element ham tekshiriladi.")],
            }),
            ("h3", "Xatoni o'qish"),
            ("code", {
                "code": '''from pydantic import BaseModel, ValidationError


class Kitob(BaseModel):
    nom: str
    narxlar: list[int]


try:
    Kitob(narxlar=[100, "qimmat", 300])
except ValidationError as e:
    print(e.error_count(), "ta xato")
    for x in e.errors():
        print(x["loc"], "|", x["type"], "|", x["msg"])''',
                "out": '''2 ta xato
('nom',) | missing | Field required
('narxlar', 1) | int_parsing | Input should be a valid integer, unable to parse string as an integer''',
                "lines": [(12, "Hamma xato **birdan** aytiladi, birinchisida to'xtamaydi."),
                          (14, "`loc` — joyi: `narxlar` ning 1-elementi (0 dan sanaladi). FastAPI aynan shu ro'yxatni mijozga **422** javobida yuboradi (6.4).")],
            }),
            ("summary", [
                "`BaseModel` — ko'rsatmalar bo'yicha tekshiradi va o'giradi.",
                "Yo'qotishsiz o'giradi; 12.5 → int yoki son → matn — rad.",
                "`ValidationError.errors()` — hamma xato, joyi bilan.",
                "Keyingi dars: Annotated.",
            ]),
        ],
        "exercises": [
            ("Pydantic modeli qaysi klassdan meros oladi?", ["BaseModel"]),
            ("Modelni lug'atga aylantiruvchi metod?", ["model_dump", "model_dump()"]),
        ],
        "quiz": [
            ("`id: int` ga `\"123\"` berilsa?", ["123 ga o'giriladi", "Xato", "Matn qoladi", "None"], "Yo'qotishsiz."),
            ("`son: int` ga 12.5?", ["Rad etiladi", "12", "13", "12.5"], "Kasr qismi yo'qolardi."),
            ("`matn: str` ga 5?", ["Rad etiladi", "\"5\"", "5", "Bo'sh"], "Son matnga o'girilmaydi."),
            ("Uchta maydonda xato bo'lsa?", ["Uchalasi birdan aytiladi", "Faqat birinchisi", "Oxirgisi", "Hech biri"], "errors()."),
            ("Pydantic'da `dostlar: list[int] = []`?", ["Xavfsiz, har obyektga yangi", "Umumiy ro'yxat", "Xato", "None"], "Nusxalanadi."),
            ("Modelda yo'q maydon kelsa (standart holat)?", ["Tashlab yuboriladi", "Xato", "Qo'shiladi", "None"], "ignore."),
        ],
    },
    {
        "id": "1.8",
        "title": "Annotated: tipga qo'shimcha ma'lumot",
        "body": [
            ("life", "Shisha idish (tip) ustiga \"Muzlatgichda saqlang\" yorlig'i. Idish baribir shisha, yorliq esa **kimgadir** ko'rsatma. Uni o'qiydigan odam bo'lmasa, foydasi yo'q."),
            ("p", "`Annotated[tip, ...]` — birinchisi haqiqiy tip, qolganlari qo'shimcha ma'lumot (metadata). Python'ning o'zi metadata'ga qaramaydi; uni o'qiydigan kutubxona kerak:"),
            ("code", {
                "code": '''from typing import Annotated, get_type_hints

from pydantic import Field, ValidationError, validate_call


def oddiy(yosh: Annotated[int, "0 dan katta"]) -> int:
    return yosh


@validate_call
def tekshiruvli(yosh: Annotated[int, Field(gt=0)]) -> int:
    return yosh


print(get_type_hints(oddiy), get_type_hints(oddiy, include_extras=True)["yosh"].__metadata__)
print(oddiy(-5), tekshiruvli("20"))
try:
    tekshiruvli(-5)
except ValidationError as e:
    print(e.errors()[0]["msg"])''',
                "out": '''{'yosh': <class 'int'>, 'return': <class 'int'>} ('0 dan katta',)
-5 20
Input should be greater than 0''',
                "lines": [(6, "Matn — oddiy yorliq, uni hech kim o'qimaydi. −5 bemalol o'tdi."),
                          (10, "`validate_call` — Pydantic'ga \"bu funksiyani chaqirganda tekshir\" deydi."),
                          (11, "`Field(gt=0)` — Pydantic **tushunadigan** metadata: 0 dan katta."),
                          (15, "Metadata alohida saqlanadi; tipning o'zi baribir `int`.")],
            }),
            ("p", "FastAPI'da ham aynan shunday, faqat metadata o'rnida `Query`, `Path`, `Depends` kabi narsalar bo'ladi. Eng qulayi — bir marta yozib, **nom berish**:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, Query
from fastapi.testclient import TestClient

Sahifa = Annotated[int, Query(ge=1, le=100)]
app = FastAPI()


@app.get("/kitoblar")
def kitoblar(sahifa: Sahifa = 1):
    return {"sahifa": sahifa}


@app.get("/mualliflar")
def mualliflar(sahifa: Sahifa = 1):
    return {"sahifa": sahifa}


mijoz = TestClient(app)
for yol in ["/kitoblar", "/kitoblar?sahifa=3", "/mualliflar?sahifa=0"]:
    r = mijoz.get(yol)
    print(yol, r.status_code, r.json().get("sahifa"))''',
                "out": '''/kitoblar 200 1
/kitoblar?sahifa=3 200 3
/mualliflar?sahifa=0 422 None''',
                "lines": [(6, "Qoida bir joyda: \"butun son, manzildan olinadi, 1 dan 100 gacha\"."),
                          (11, "Ikki endpoint'da qayta ishlatamiz. Standart qiymat oddiy `= 1` bilan (7-mavzuda batafsil)."),
                          (23, "0 qoidani buzdi — FastAPI 422 qaytardi. Biz birorta `if` yozmadik.")],
            }),
            ("summary", [
                "`Annotated[tip, metadata]` — tip o'sha-o'sha, metadata qo'shimcha.",
                "Metadata'ni tushunadigan kutubxona kerak: Pydantic, FastAPI.",
                "Nom berib qayta ishlating: `Sahifa = Annotated[...]`.",
                "Keyingi dars: FastAPI bularning hammasini qanday ishlatadi.",
            ]),
        ],
        "exercises": [
            ("`Annotated` qaysi moduldan import qilinadi?", ["typing"]),
            ("`Annotated[int, Query(ge=1)]` da haqiqiy tip?", ["int"]),
        ],
        "quiz": [
            ("`Annotated` dagi birinchi element?", ["Haqiqiy tip", "Izoh", "Standart qiymat", "Nom"], "Keyingilari metadata."),
            ("Python metadata'ni tekshiradimi?", ["Yo'q", "Ha", "Faqat sonlarni", "Faqat matnni"], "Kutubxona o'qiydi."),
            ("`Field(gt=0)` ma'nosi?", ["0 dan katta", "0 ga teng", "0 dan kichik", "Majburiy"], "greater than."),
            ("`Sahifa = Annotated[...]` foydasi?", ["Bir joyda yozib, ko'p joyda ishlatish", "Tezlik", "Majburiy", "Rang"], "Qayta ishlatish."),
            ("`Annotated[int, \"yorliq\"]` −5 ni rad etadimi?", ["Yo'q", "Ha", "Ba'zan", "Xato"], "Matnni hech kim o'qimaydi."),
        ],
    },
    {
        "id": "1.9",
        "title": "FastAPI tiplardan qanday foydalanadi?",
        "body": [
            ("life", "Zavodda bitta chizma bo'yicha material olinadi, shakl beriladi, sifat tekshiriladi va yo'riqnoma yoziladi. FastAPI'da shu chizma — **tip ko'rsatmasi**."),
            ("p", "Siz parametrni bir marta yozasiz, FastAPI undan **to'rt ish** qiladi. Hammasini bitta ilovada ko'ramiz:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel


class Buyurtma(BaseModel):
    mahsulot: str
    soni: int = 1


app = FastAPI()


@app.post("/dokonlar/{dokon_id}/buyurtma")
def buyurtma_ber(dokon_id: int, b: Buyurtma, tezkor: bool = False):
    return {"dokon": dokon_id, "turi": type(dokon_id).__name__, "soni": b.soni, "tezkor": tezkor}


mijoz = TestClient(app)
r = mijoz.post("/dokonlar/7/buyurtma?tezkor=yes", json={"mahsulot": "non", "soni": "3"})
print(r.status_code, r.json())
r = mijoz.post("/dokonlar/abc/buyurtma", json={"soni": "kop"})
print(r.status_code, [(x["loc"], x["type"]) for x in r.json()["detail"]])
op = app.openapi()["paths"]["/dokonlar/{dokon_id}/buyurtma"]["post"]
print([(p["name"], p["in"], p["schema"]["type"], p["required"]) for p in op["parameters"]])''',
                "out": '''200 {'dokon': 7, 'turi': 'int', 'soni': 3, 'tezkor': True}
422 [(['path', 'dokon_id'], 'int_parsing'), (['body', 'mahsulot'], 'missing'), (['body', 'soni'], 'int_parsing')]
[('dokon_id', 'path', 'integer', True), ('tezkor', 'query', 'boolean', False)]''',
                "lines": [(15, "Bir qatorda uch manba: `dokon_id` **yo'lda** (nomi `{}` ichida), `b` — Pydantic model, demak **tanada**, `tezkor` — oddiy tip, demak **query**da."),
                          (20, "**1. O'girish:** manzildagi `7`, `yes` va JSON'dagi `\"3\"` — kerakli turga o'tdi."),
                          (23, "**2. Tekshirish:** uchta xato joyi bilan, 422. Funksiyamiz chaqirilmadi ham."),
                          (25, "**3. Hujjat:** `/docs` uchun tavsif o'zi yasaldi. **4.** esa muharrir: `b.` deb yozsangiz `mahsulot`, `soni` chiqadi.")],
            }),
            ("table", [
                ["Yozuv", "FastAPI tushunishi", "Mavzu"],
                ["`{id}` yo'lda + `id: int`", "Yo'l parametri", "4"],
                ["`q: str`", "Majburiy query", "5"],
                ["`q: str | None = None`", "Ixtiyoriy query", "5"],
                ["`b: PydanticModel`", "So'rov tanasi (JSON)", "6"],
                ["`Annotated[int, Query(ge=1)]`", "Query + qoida", "7"],
                ["`-> Model`", "Javob modeli", "19"],
            ]),
            ("h3", "Mavzu xulosasi"),
            ("table", [
                ["Maqsad", "Yozilishi"],
                ["Matn, son, kasr, ha/yo'q", "`str`, `int`, `float`, `bool`"],
                ["Ro'yxat, lug'at", "`list[str]`, `dict[str, int]`"],
                ["Yoki", "`int | str`"],
                ["Bo'lmasligi mumkin", "`str | None = None`"],
                ["Tekshiriladigan ma'lumot", "`class X(BaseModel)`"],
                ["Tip + qoida", "`Annotated[int, Query(ge=1)]`"],
                ["Qaytish turi", "`-> int`"],
            ]),
            ("summary", [
                "Bitta ko'rsatma = o'girish + tekshirish + hujjat + muharrir yordami.",
                "Parametr qayerdan kelishini FastAPI tip va nomdan aniqlaydi.",
                "Noto'g'ri ma'lumot — 422, funksiya chaqirilmaydi.",
                "Keyingi mavzu: async va await.",
            ]),
        ],
        "exercises": [
            ("Noto'g'ri ma'lumot kelganda FastAPI qaysi status qaytaradi?", ["422"]),
            ("Parametr tipi Pydantic model bo'lsa, u so'rovning qayeridan olinadi?", ["tanadan", "tana", "body", "body dan", "JSON tanadan"]),
            ("Ixtiyoriy query parametrini yozing: `q: ____`", ["str | None = None", "str|None = None", "str|None=None"]),
        ],
        "quiz": [
            ("`tezkor: bool = False` ga `?tezkor=yes`?", ["True", "False", "422", "\"yes\""], "O'giriladi."),
            ("422 bo'lganda endpoint funksiyasi?", ["Chaqirilmaydi", "Chaqiriladi", "Yarmi bajariladi", "Ikki marta"], "Oldin tekshiriladi."),
            ("FastAPI yo'l parametrini qanday taniydi?", ["Nomi {} ichida", "Tipi int", "Birinchi turgani", "Izohdan"], "Nom mos."),
            ("Qaysi biri FastAPI'ning tipdan oladigan foydasi EMAS?", ["Kodni tezlashtirish", "O'girish", "Tekshirish", "Hujjat"], "Tezlik uchun emas."),
            ("`b: Buyurtma` (BaseModel) qayerdan olinadi?", ["JSON tanadan", "Query'dan", "Header'dan", "Yo'ldan"], "Body."),
        ],
    },
]

HOMEWORK = [
    "1) `yuza(eni: float, boyi: float) -> float`, `jami(narxlar: dict[str, int]) -> int`, `salom(ism: str | None = None) -> str` funksiyalarini yozing.",
    "2) `pip install mypy` qilib, shu fayllarni tekshiring; ataylab uchta xato qiling va javobini o'qing.",
    "3) `Kitob` Pydantic modelini yozing (nom, sahifa, mualliflar ro'yxati, chiqqan sana ixtiyoriy) va unga 5 xil noto'g'ri ma'lumot berib, xatolarni chiqaring.",
]

EXTRA = [
    ("Tip ko'rsatmasini Python tekshiradimi?", ["Yo'q", "Ha", "Faqat klassda", "Faqat int"], "Kutubxona tekshiradi."),
    ("Ixtiyoriy parametr?", ["x: str | None = None", "x: str | None", "x: Optional", "x?"], "Standart qiymat."),
    ("Matnlar ro'yxati?", ["list[str]", "str[]", "[str]", "list(str)"], "Kvadrat qavs."),
    ("Pydantic `\"abc\"` ni int ga?", ["Rad etadi", "0 qiladi", "None qiladi", "Matn qoldiradi"], "ValidationError."),
    ("`Annotated` nima beradi?", ["Tipga qo'shimcha ma'lumot", "Yangi tip", "Tezlik", "Shifrlash"], "Metadata."),
]
