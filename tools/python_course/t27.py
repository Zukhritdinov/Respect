"""27-mavzu: Dekoratorlar.

STYLE = 2. Manbalar: Lutz "Learning Python" (6-nashr) 39-bob (Decorators), Python hujjati (functools).
"""

STYLE = 2

TOPIC = {
    "id": 27,
    "group": "4-daraja: Professional Python",
    "title": "Dekoratorlar",
    "emoji": "🎀",
    "description": "Funksiyani o'rab olish, @ belgisi, functools.wraps, parametrli dekoratorlar, klass dekoratorlari va amaliy misollar.",
}

LESSONS = [
    {
        "id": "27.1",
        "title": "Dekorator nima?",
        "body": [
            ("p", "Siz `@property`, `@dataclass`, `@lru_cache` larni ishlatdingiz. `@` nima qiladi? **Dekorator** — funksiyani olib, uning **o'zini o'zgartirmasdan** atrofiga qo'shimcha ish qo'shadigan funksiya."),
            ("life", "Sovg'a qutisi: ichidagi narsa o'sha-o'sha, ustiga chiroyli qog'oz o'raladi. Qog'oz — dekorator."),
            ("p", "Buning uchun uch narsani bilamiz: funksiya — qiymat (13.1), funksiya funksiyani qaytara oladi va eslab qoladi (14.2), `*args, **kwargs` (13.3). Ularni birlashtiramiz:"),
            ("code", {
                "code": '''def jurnal(f):
    def orovchi(*args, **kwargs):
        print(f"-> {f.__name__}{args}")
        natija = f(*args, **kwargs)
        print(f"<- {natija}")
        return natija

    return orovchi


def qosh(a, b):
    return a + b


qosh = jurnal(qosh)
qosh(2, 3)


@jurnal
def kopaytir(a, b):
    return a * b


print(kopaytir(4, 5))''',
                "out": '''-> qosh(2, 3)
<- 5
-> kopaytir(4, 5)
<- 20
20''',
                "lines": [(1, "Dekorator funksiyani argument qilib oladi."),
                          (2, "Har qanday argumentni qabul qiladigan o'rovchi funksiya."),
                          (4, "Asl funksiya **shu yerda** chaqiriladi. Oldidan va keyin istagan ishni qilamiz."),
                          (6, "Natijani qaytarishni unutmang — aks holda o'ralgan funksiya `None` qaytaradi!"),
                          (15, "Eski nomga o'ralgan variantni bog'ladik."),
                          (19, "`@jurnal` — aynan `kopaytir = jurnal(kopaytir)` ning qisqa yozilishi.")],
            }),
            ("h", "functools.wraps"),
            ("code", {
                "code": '''from functools import wraps


def oddiy(f):
    def orovchi(*a, **k):
        return f(*a, **k)

    return orovchi


def togri(f):
    @wraps(f)
    def orovchi(*a, **k):
        return f(*a, **k)

    return orovchi


@oddiy
def salom():
    """Salom beradi."""


@togri
def xayr():
    """Xayrlashadi."""


print(salom.__name__, salom.__doc__)
print(xayr.__name__, xayr.__doc__)''',
                "out": '''orovchi None
xayr Xayrlashadi.''',
                "lines": [(12, "`wraps` asl funksiyaning nomi, hujjati va izohlarini ko'chiradi. **Har doim** yozing."),
                          (29, "Busiz nom yo'qoldi: xato matnlari va `help` chalkashadi."),
                          (30, "`wraps` bilan nom ham, hujjat ham joyida.")],
            }),
            ("h", "Amaliy: vaqt o'lchash"),
            ("code", {
                "code": '''import time
from functools import wraps


def vaqt(f):
    @wraps(f)
    def orovchi(*args, **kwargs):
        boshi = time.perf_counter()
        try:
            return f(*args, **kwargs)
        finally:
            orovchi.sekund = time.perf_counter() - boshi

    return orovchi


@vaqt
def sekin(n):
    time.sleep(n)
    return "tayyor"


print(sekin(0.05), 0.04 < sekin.sekund < 0.5)''',
                "out": '''tayyor True''',
                "lines": [(11, "`finally` — xato bo'lsa ham vaqt yozilsin (17.2)."),
                          (12, "Funksiya ham obyekt: unga atribut qo'shsa bo'ladi.")],
            }),
            ("summary", [
                "Dekorator — funksiyani o'rab, yangi funksiya qaytaradigan funksiya.",
                "`@d` = `f = d(f)`.",
                "`@wraps(f)` doim; natijani `return` qiling.",
            ]),
        ],
        "exercises": [
            ("`@jurnal` yozuvi nimaga teng: `f = ____`", ["jurnal(f)"]),
            ("Asl nom va hujjatni saqlovchi dekorator (`functools`)?", ["wraps", "@wraps"]),
            ("Natija nima?\n`def ikki(f):`\n`    def o(x): return f(x) * 2`\n`    return o`\n`@ikki`\n`def g(x): return x + 1`\n`print(g(4))`", ["10"], "def ikki(f):\n    def o(x): return f(x) * 2\n    return o\n@ikki\ndef g(x): return x + 1\nprint(g(4))"),
        ],
        "quiz": [
            ("Dekorator nima oladi va qaytaradi?", ["Funksiya olib, funksiya qaytaradi", "Son olib, son", "Klass olib, None", "Matn"], "O'raydi."),
            ("`@d` qachon bajariladi?", ["Funksiya e'lon qilinganda", "Har chaqiruvda", "Dastur oxirida", "Hech qachon"], "Bir marta."),
            ("O'rovchi `return` qilmasa?", ["Natija None bo'ladi", "Ishlaydi", "Xato", "Ikki marta"], "Unutmang."),
            ("`wraps` bo'lmasa?", ["Nom va hujjat yo'qoladi", "Ishlamaydi", "Sekin", "Xato"], "orovchi nomi chiqadi."),
            ("`*args, **kwargs` nega kerak?", ["Har qanday funksiyani o'rash uchun", "Tezlik", "Majburiy sintaksis", "Xato uchun"], "Argumentlarni uzatish."),
            ("Dekorator asl kodni o'zgartiradimi?", ["Yo'q, atrofiga qo'shadi", "Ha", "O'chiradi", "Nusxalaydi"], "Qog'ozga o'rash."),
        ],
    },
    {
        "id": "27.2",
        "title": "Parametrli dekoratorlar va amaliyot",
        "body": [
            ("p", "`@qayta(3)` kabi parametrli dekorator uchun yana bir qavat kerak: `qayta(3)` chaqiriladi va **dekorator qaytaradi**, keyin u funksiyani o'raydi."),
            ("code", {
                "code": '''from functools import wraps


def qayta(marta, xatolar=(Exception,)):
    def dekorator(f):
        @wraps(f)
        def orovchi(*args, **kwargs):
            for urinish in range(1, marta + 1):
                try:
                    return f(*args, **kwargs)
                except xatolar as x:
                    print(f"{urinish}-urinish: {x}")
                    if urinish == marta:
                        raise

        return orovchi

    return dekorator


javoblar = iter([None, None, "ma'lumot"])


@qayta(3, xatolar=(ConnectionError,))
def serverdan():
    j = next(javoblar)
    if j is None:
        raise ConnectionError("ulanmadi")
    return j


print(serverdan())''',
                "out": '''1-urinish: ulanmadi
2-urinish: ulanmadi
ma'lumot''',
                "lines": [(4, "Eng tashqi qavat — sozlama (necha marta, qaysi xatolar)."),
                          (5, "O'rta qavat — haqiqiy dekorator."),
                          (7, "Ichki qavat — o'rovchi. Hammasi closure orqali `marta` ni ko'radi."),
                          (14, "Oxirgi urinishda ham bo'lmasa — xatoni yashirmay, yuqoriga beramiz."),
                          (23, "Ikki urinish yiqildi, uchinchisi muvaffaqiyatli.")],
            }),
            ("h", "Ro'yxatga olish — FastAPI siri"),
            ("code", {
                "code": '''yollar = {}


def yol(manzil):
    def dekorator(f):
        yollar[manzil] = f
        return f

    return dekorator


@yol("/")
def bosh():
    return "Bosh sahifa"


@yol("/salom")
def salom(ism="mehmon"):
    return f"Salom, {ism}"


def sorov(manzil, **params):
    f = yollar.get(manzil)
    return f(**params) if f else "404"


print(sorov("/"), "|", sorov("/salom", ism="Lola"), "|", sorov("/yoq"), "|", bosh())''',
                "out": '''Bosh sahifa | Salom, Lola | 404 | Bosh sahifa''',
                "lines": [(6, "Dekorator funksiyani **o'ramaydi** — faqat lug'atga yozib qo'yadi va o'zini qaytaradi."),
                          (12, "FastAPI dagi `@app.get(\"/\")` aynan shu g'oya."),
                          (27, "Oddiy chaqiruv ham ishlaydi — funksiya o'zgarmagan.")],
            }),
            ("h", "Bir nechta dekorator va klass dekoratori"),
            ("code", {
                "code": '''from functools import wraps


def teg(nom):
    def d(f):
        @wraps(f)
        def o(*a):
            return f"<{nom}>{f(*a)}</{nom}>"

        return o

    return d


@teg("b")
@teg("i")
def matn(s):
    return s


def yagona(klass):
    obyektlar = {}

    @wraps(klass, updated=())
    def yasa(*a):
        if klass not in obyektlar:
            obyektlar[klass] = klass(*a)
        return obyektlar[klass]

    return yasa


@yagona
class Baza:
    def __init__(self):
        print("(ulandi)")


print(matn("salom"))
print(Baza() is Baza())''',
                "out": '''<b><i>salom</i></b>
(ulandi)
True''',
                "lines": [(14, "Pastdagisi **birinchi** o'raydi: `b(i(matn))`. Natijada `b` tashqarida."),
                          (20, "Klassni ham dekoratsiya qilsa bo'ladi: bu yerda faqat bitta obyekt yaratiladi."),
                          (38, "`__init__` bir marta ishladi, ikkala chaqiruv bir obyektni berdi.")],
            }),
            ("table", [
                ["Tayyor dekorator", "Vazifasi"],
                ["`@property`, `@classmethod`, `@staticmethod`", "22.2, 25.1"],
                ["`@dataclass`", "25.2"],
                ["`@lru_cache`, `@cached_property`", "Natijani eslab qolish"],
                ["`@contextmanager`", "17.3"],
                ["`@singledispatch`", "23.3"],
            ]),
            ("warn", "Dekorator ichida ko'p narsa yashiringan bo'ladi. O'qiyotgan odam uni bilmasa, kod sehrga o'xshaydi — nomi va docstring'i tushunarli bo'lsin."),
            ("summary", [
                "Parametrli: sozlama → dekorator → o'rovchi (uch qavat).",
                "Dekorator o'ramasdan ro'yxatga ham olishi mumkin.",
                "Bir nechta bo'lsa, pastdagisi birinchi o'raydi.",
            ]),
        ],
        "exercises": [
            ("Parametrli dekoratorda necha qavat funksiya bo'ladi? (raqam)", ["3"]),
            ("Natija nima?\n`def t(n):`\n`    def d(f):`\n`        def o(): return f() * n`\n`        return o`\n`    return d`\n`@t(3)`\n`def g(): return \"a\"`\n`print(g())`", ["aaa"], 'def t(n):\n    def d(f):\n        def o(): return f() * n\n        return o\n    return d\n@t(3)\ndef g(): return "a"\nprint(g())'),
            ("Natija nima?\n`def a(f): return lambda: \"A\" + f()`\n`def b(f): return lambda: \"B\" + f()`\n`@a`\n`@b`\n`def g(): return \"!\"`\n`print(g())`", ["AB!"], 'def a(f): return lambda: "A" + f()\ndef b(f): return lambda: "B" + f()\n@a\n@b\ndef g(): return "!"\nprint(g())'),
        ],
        "quiz": [
            ("`@qayta(3)` da `qayta(3)` nima qaytaradi?", ["Dekorator", "Natija", "3", "O'rovchi"], "Keyin funksiyani o'raydi."),
            ("Ikki dekoratorning qaysi biri birinchi o'raydi?", ["Pastdagisi", "Yuqoridagisi", "Tasodifiy", "Birga"], "a(b(f))."),
            ("`@app.get(\"/\")` g'oyasi?", ["Ro'yxatga olish", "Vaqt o'lchash", "Kesh", "Meros"], "Lug'atga yozadi."),
            ("Oxirgi urinishda `raise` nega?", ["Xatoni yashirmaslik", "Qayta urinish", "Tezlik", "Majburiy"], "Chaqirgan bilsin."),
            ("Klassni dekoratsiya qilsa bo'ladimi?", ["Ha", "Yo'q", "Faqat dataclass", "Faqat ABC"], "@dataclass ham shunday."),
            ("Natijani eslab qoluvchi tayyor dekorator?", ["lru_cache", "wraps", "property", "dataclass"], "16.2."),
        ],
    },
]

HOMEWORK = [
    "1) `@faqat_musbat` — argumentlar ichida manfiy son bo'lsa `ValueError`.",
    "2) `@kesh(soniya=2)` — natijani 2 soniya eslab qoladi.",
    "3) `@ruxsat(\"admin\")` — global `joriy_rol` mos kelmasa `PermissionError`; `wraps` bilan.",
]

EXTRA = [
    ("`@` belgisi nima?", ["f = d(f) ning qisqasi", "Izoh", "Import", "Meros"], "Sintaksis qulayligi."),
    ("Dekorator asosi?", ["Closure va funksiya-qiymat", "Meros", "Rekursiya", "Sikl"], "14.2."),
    ("`f.__name__` o'ralgandan keyin asl bo'lishi uchun?", ["@wraps(f)", "return f", "global f", "f.name"], "functools."),
    ("Dekorator chaqiruvlar orasida holat saqlashi?", ["Mumkin (closure)", "Mumkin emas", "Faqat global", "Faqat klassda"], "Sanoqchi kabi."),
    ("`@lru_cache` qaysi funksiyaga yaramaydi?", ["Har safar boshqacha natija beradigan", "fib", "faktorial", "Sof hisob"], "Vaqt, tasodif."),
    ("O'rovchi nega `*args, **kwargs`?", ["Argumentlarni bilmaymiz", "Tez", "Chiroyli", "Shart emas"], "Universal."),
]
