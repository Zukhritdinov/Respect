"""18-mavzu: Modullar, pip va venv.

STYLE = 2: qayta yozilgan, Lutz "Learning Python" (6-nashr) 22–25-boblari bilan solishtirilgan.
Qo'shilgan: modul bir marta bajarilishi; import * tuzog'i; modulni qayerdan qidiradi (sys.path); nisbiy import; doiraviy import; seed bilan takrorlanuvchan random.
"""

STYLE = 2

TOPIC = {
    "id": 18,
    "group": "2-daraja: Funksiyalar va modullar",
    "title": "Modullar, pip va venv",
    "emoji": "📚",
    "description": "import usullari, standart kutubxona (math, random, datetime), o'z modulingiz, __name__, paketlar, pip va virtual muhit.",
}

LESSONS = [
    {
        "id": "18.1",
        "title": "import va standart kutubxona",
        "body": [
            ("p", "**Modul** — Python kodi yozilgan fayl. Uni `import` qilib, ichidagi tayyor funksiyalardan foydalanamiz. Python bilan birga yuzlab modul keladi — **standart kutubxona**."),
            ("life", "Uyda har asbobni o'zingiz yasamaysiz: tayyor asboblar qutisini olib kelasiz. `import` — qutini olib kelish, `quti.asbob` — undan foydalanish."),
            ("code", {
                "code": '''import math
import datetime as dt
from random import randint, seed

print(math.sqrt(144), math.pi, math.ceil(4.1), math.floor(4.9))
seed(7)
print(1 <= randint(1, 6) <= 6)
print(dt.date(2026, 3, 21).year, math.gcd(12, 18))''',
                "out": '''12.0 3.141592653589793 5 4
True
2026 6''',
                "lines": [(1, "Butun modul. Ichidagisiga `math.` orqali murojaat — qayerdan kelgani ko'rinib turadi."),
                          (2, "`as` — uzun nomga qisqa laqab berish."),
                          (3, "Faqat kerakli nomlar, to'g'ridan-to'g'ri ishlatiladi."),
                          (6, "`seed` — tasodifni **takrorlanadigan** qiladi: bir xil urug' — bir xil sonlar. Testda qulay.")],
            }),
            ("warn", "`from math import *` yozmang: o'nlab nom kelib, o'zingiznikini **bosib ketishi** mumkin. Masalan, `math.pow` tayyor `pow` ning o'rnini egallaydi."),
            ("h", "random — tasodif"),
            ("code", {
                "code": '''import random

random.seed(1)
royxat = ["olma", "nok", "uzum", "anor"]
print(random.choice(royxat) in royxat, len(random.sample(royxat, 2)))
random.shuffle(royxat)
print(sorted(royxat))
print(0 <= random.random() < 1, len(random.choices("ab", k=5)))''',
                "out": '''True 2
['anor', 'nok', 'olma', 'uzum']
True 5''',
                "lines": [(5, "`choice` — bittasini, `sample` — **takrorsiz** bir nechtasini tanlaydi."),
                          (6, "`shuffle` ro'yxatni joyida aralashtiradi (`None` qaytaradi!)."),
                          (8, "`random()` — 0 dan 1 gacha kasr; `choices` — takror bilan.")],
            }),
            ("tip", "Parol yoki token uchun `random` yaramaydi — uni oldindan aytib bo'ladi. `secrets` modulini oling: `secrets.token_hex(16)`."),
            ("h", "datetime — sana va vaqt"),
            ("code", {
                "code": '''from datetime import date, datetime, timedelta

navroz = date(2026, 3, 21)
print(navroz.strftime("%d.%m.%Y"), navroz.weekday())
print(navroz + timedelta(days=30), (date(2026, 12, 31) - navroz).days)
t = datetime.strptime("05.01.2026 14:30", "%d.%m.%Y %H:%M")
print(t.hour, t.isoformat())''',
                "out": '''21.03.2026 5
2026-04-20 285
14 2026-01-05T14:30:00''',
                "lines": [(4, "`strftime` — sanani matnga. `weekday()` — 0 dushanba, 6 yakshanba."),
                          (5, "Sanaga kun qo'shish uchun `timedelta`. Ikki sana ayirmasi ham `timedelta`."),
                          (6, "`strptime` — matndan sanaga. Qolip matnga aynan mos kelishi kerak.")],
            }),
            ("summary", [
                "`import m`, `import m as x`, `from m import nom`; `*` dan qoching.",
                "`math`, `random`, `datetime`, `secrets` — tayyor.",
                "`strftime` — sanadan matnga, `strptime` — matndan sanaga.",
            ]),
        ],
        "exercises": [
            ("Natija nima?\n`import math`\n`print(math.ceil(2.1))`", ["3"], "import math\nprint(math.ceil(2.1))"),
            ("Natija nima?\n`from datetime import date`\n`print((date(2026, 1, 10) - date(2026, 1, 1)).days)`", ["9"], "from datetime import date\nprint((date(2026, 1, 10) - date(2026, 1, 1)).days)"),
            ("Modulga qisqa laqab beruvchi so'z?", ["as"]),
        ],
        "quiz": [
            ("`from math import sqrt` dan keyin?", ["sqrt(9)", "math.sqrt(9)", "import sqrt", "sqrt.math(9)"], "To'g'ridan nom."),
            ("`import *` xavfi?", ["Nomlarni bosib ketishi mumkin", "Sekin", "Xato beradi", "Xavf yo'q"], "Chalkashlik."),
            ("`random.seed(5)` nima beradi?", ["Takrorlanuvchan natija", "5 ta son", "Tezlik", "Xavfsizlik"], "Bir xil urug'."),
            ("Token uchun qaysi modul?", ["secrets", "random", "math", "datetime"], "Oldindan aytib bo'lmaydi."),
            ("`strptime` vazifasi?", ["Matndan sana", "Sanadan matn", "Kun qo'shish", "Hozirgi vaqt"], "parse."),
            ("`random.shuffle(r)` nima qaytaradi?", ["None", "Yangi ro'yxat", "r", "Son"], "Joyida."),
        ],
    },
    {
        "id": "18.2",
        "title": "O'z modulingiz, __name__ va paketlar",
        "body": [
            ("p", "Har bir `.py` fayl — tayyor modul. Dastur kattalashgach, uni mazmuni bo'yicha fayllarga bo'lamiz:"),
            ("code", {
                "files": {"hisob.py": '''SOLIQ = 12
print("hisob moduli yuklandi")


def soliq_bilan(narx):
    return narx * (100 + SOLIQ) // 100


if __name__ == "__main__":
    print("Sinov:", soliq_bilan(1000))
'''},
                "code": '''import hisob
import hisob as h
from hisob import soliq_bilan

print(hisob.SOLIQ, soliq_bilan(1000), h is hisob)
print(hisob.__name__, __name__ != "hisob")''',
                "out": '''hisob moduli yuklandi
12 1120 True
hisob True''',
                "lines": [(1, "`.py` siz, fayl nomi yoziladi. Birinchi import fayldagi kodni **bajaradi**."),
                          (2, "Ikkinchi va uchinchi importda fayl qayta bajarilmadi — bir marta yuklanadi va xotirada qoladi."),
                          (6, "Import qilinganda `__name__` — modul nomi. Shuning uchun `hisob.py` dagi \"Sinov\" qatori chiqmadi.")],
            }),
            ("p", "`if __name__ == \"__main__\":` — \"bu fayl **to'g'ridan-to'g'ri** ishga tushirilgan bo'lsa\". Faylni ham modul, ham dastur qilib ishlatish imkonini beradi."),
            ("warn", "Faylingizni standart modul nomi bilan atamang: `random.py`, `math.py`, `json.py`. `import random` sizning faylingizni topib oladi va g'alati xatolar boshlanadi."),
            ("h", "Paket — modullar papkasi"),
            ("code", {
                "files": {"dokon/__init__.py": "from .narx import chegirma\n", "dokon/narx.py": '''from .sozlama import FOIZ


def chegirma(narx):
    return narx * (100 - FOIZ) // 100
''', "dokon/sozlama.py": "FOIZ = 20\n"},
                "code": '''import dokon
from dokon import sozlama
from dokon.narx import chegirma

print(dokon.chegirma(1000), chegirma(500), sozlama.FOIZ)
print(dokon.__name__, dokon.narx.__name__)''',
                "out": '''800 400 20
dokon dokon.narx''',
                "lines": [(1, "Papka — paket. `__init__.py` paket import qilinganda bajariladi; bu yerda u `chegirma` ni \"old eshikka\" chiqarib qo'ydi."),
                          (3, "Nuqta bilan ichiga kiramiz. Paket **ichida** esa `from .sozlama import` — nuqta \"shu papkadan\" degani.")],
            }),
            ("h", "Python modulni qayerdan qidiradi?"),
            ("code", {
                "code": '''import sys

print("sys" in sys.modules, isinstance(sys.path, list))
try:
    import yoq_modul
except ModuleNotFoundError as x:
    print(x)''',
                "out": "True True\nNo module named 'yoq_modul'",
                "lines": [(3, "`sys.modules` — yuklanganlar; `sys.path` — qidiriladigan papkalar: avval dastur turgan papka, keyin standart kutubxona va o'rnatilgan paketlar."),
                          (5, "Hech qayerda topilmadi. Odatda sabab: paket o'rnatilmagan (18.3) yoki nom xato.")],
            }),
            ("warn", "**Doiraviy import:** `a.py` `b` ni, `b.py` esa `a` ni import qilsa, biri hali to'liq yuklanmagan bo'ladi va `ImportError` chiqadi. Yechim — umumiy qismni uchinchi faylga chiqarish."),
            ("summary", [
                "Har `.py` fayl — modul; bir marta bajariladi.",
                "`if __name__ == \"__main__\":` — faqat to'g'ridan ishga tushganda.",
                "Papka — paket; `__init__.py`, ichida nisbiy `from .x import`.",
                "Standart modul nomini faylga bermang.",
            ]),
        ],
        "exercises": [
            ("`hisob.py` ni import qilish buyrug'i?", ["import hisob"]),
            ("To'g'ridan ishga tushgan faylda `__name__` nimaga teng?", ["__main__", "\"__main__\"", "'__main__'"]),
            ("Paket papkasidagi maxsus fayl nomi?", ["__init__.py"]),
        ],
        "quiz": [
            ("Modul ikki marta import qilinsa, kodi?", ["Bir marta bajariladi", "Ikki marta", "Xato", "Bajarilmaydi"], "Xotirada."),
            ("`if __name__ == \"__main__\"` nima uchun?", ["Import qilinganda bajarilmasin", "Tezlik", "Majburiy", "Xato ushlash"], "Faqat to'g'ridan."),
            ("Faylni `random.py` deb atash?", ["import random buziladi", "Yaxshi", "Tezroq", "Farqi yo'q"], "Sizniki topiladi."),
            ("`from .narx import x` dagi nuqta?", ["Shu paketdan", "Yuqori papka", "Xato", "Ixtiyoriy"], "Nisbiy import."),
            ("ModuleNotFoundError odatiy sababi?", ["Paket o'rnatilmagan", "Python eski", "Disk to'la", "Xotira kam"], "pip install."),
            ("a ↔ b import muammosi?", ["Doiraviy import", "Tez import", "Paket", "Laqab"], "Uchinchi fayl."),
        ],
    },
    {
        "id": "18.3",
        "title": "pip va virtual muhit (venv)",
        "body": [
            ("p", "Standart kutubxonada yo'q narsalar (FastAPI, aiogram, requests) **PyPI** omborida. Ularni `pip` o'rnatadi."),
            ("life", "Har loyihaga alohida **quti**: bu qutida Django 4, unisida Django 5. Qutilar bir-biriga aralashmaydi. Virtual muhit — shu quti."),
            ("steps", [
                "Loyiha papkasida muhit yarating (bir marta).",
                "Uni faollashtiring (har safar terminal ochganda).",
                "Paketlarni o'rnating.",
                "Ro'yxatini `requirements.txt` ga yozing.",
            ]),
            ("shell", "mkdir loyiha\ncd loyiha\npython -m venv .venv\n.venv\\Scripts\\Activate.ps1"),
            ("p", "Faollashganini qator boshidagi `(.venv)` dan bilasiz. Linux/macOS'da: `source .venv/bin/activate`."),
            ("warn", "PowerShell \"running scripts is disabled\" desa, bir marta: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. Bu faqat sizning hisobingizga ta'sir qiladi."),
            ("shell", "pip install requests\npip install \"fastapi>=0.115\"\npip list\npip show requests\npip uninstall requests"),
            ("table", [
                ["Buyruq", "Vazifasi"],
                ["`pip install paket`", "O'rnatish"],
                ["`pip install -U paket`", "Yangilash"],
                ["`pip list`", "O'rnatilganlar"],
                ["`pip freeze > requirements.txt`", "Aniq versiyalari bilan ro'yxat"],
                ["`pip install -r requirements.txt`", "Ro'yxatdan o'rnatish (boshqa kompyuterda)"],
            ]),
            ("h", "Muhitdamizmi? Dastur ichidan tekshirish"),
            ("code", {
                "code": '''import importlib.util
import sys

print(sys.prefix != sys.base_prefix)
for nom in ["json", "yoq_paket_123"]:
    print(nom, "bor" if importlib.util.find_spec(nom) else "yo'q")''',
                "out": '''True
json bor
yoq_paket_123 yo'q''',
                "lines": [(4, "Virtual muhitda bu ikki yo'l har xil bo'ladi (kursning o'zi ham muhit ichida tekshirilgan — `True`)."),
                          (6, "Modul bor-yo'qligini import qilmasdan tekshirish.")],
            }),
            ("list", [
                "`.venv` papkasini git'ga **qo'shmang** (`.gitignore` ga yozing) — uni `requirements.txt` dan qayta tiklasa bo'ladi.",
                "VS Code: `Ctrl+Shift+P` → \"Python: Select Interpreter\" → `.venv`. PyCharm muhitni odatda o'zi topadi.",
                "Noma'lum paketni o'rnatishdan oldin nomini tekshiring: zararli paketlar mashhur nomga o'xshatib qo'yiladi (`reqeusts`).",
            ]),
            ("summary", [
                "Har loyihaga `python -m venv .venv` va faollashtirish.",
                "`pip install`, `pip freeze > requirements.txt`, `pip install -r`.",
                "`.venv` git'ga qo'shilmaydi.",
            ]),
        ],
        "exercises": [
            ("Virtual muhit yaratish buyrug'i (papka nomi `.venv`)?", ["python -m venv .venv"]),
            ("`requests` paketini o'rnatish?", ["pip install requests", "python -m pip install requests"]),
            ("Ro'yxatdan o'rnatish: `pip install ____ requirements.txt`", ["-r"]),
        ],
        "quiz": [
            ("Virtual muhit nima uchun?", ["Loyihalar paketlari aralashmasin", "Tezlik", "Internet uchun", "Majburiy emas, foydasiz"], "Alohida quti."),
            ("Muhit faolligini qayerdan bilasiz?", ["(.venv) yozuvidan", "Rangidan", "Bilib bo'lmaydi", "Ovozidan"], "Terminal boshida."),
            ("`.venv` ni git'ga?", ["Qo'shilmaydi", "Qo'shiladi", "Majburiy", "Farqi yo'q"], "requirements.txt yetadi."),
            ("`pip freeze` nima chiqaradi?", ["Paketlar aniq versiyasi bilan", "Faqat nomlar", "Xatolar", "Kod"], "requirements uchun."),
            ("Paketlar qayerdan keladi?", ["PyPI", "GitHub majburiy", "Google", "Windows"], "Ombor."),
            ("Boshqa kompyuterda paketlarni tiklash?", ["pip install -r requirements.txt", "papkani ko'chirish", "qo'lda yozish", "pip restore"], "Ro'yxatdan."),
        ],
    },
]

HOMEWORK = [
    "1) `matn_vosita.py` moduli: `sozlar_soni`, `unlilar_soni`, `teskari`. `__main__` qismida sinovlar. Boshqa fayldan import qiling.",
    "2) Tug'ilgan kunni so'rab, necha kun yashaganini va keyingi tug'ilgan kungacha necha kun qolganini chiqaring.",
    "3) Yangi papkada `.venv` yarating, `rich` paketini o'rnating, `requirements.txt` hosil qiling.",
]

EXTRA = [
    ("`import math as m` dan keyin?", ["m.sqrt(4)", "math.sqrt(4)", "sqrt(4)", "as.sqrt(4)"], "Laqab."),
    ("`timedelta(days=1)` nima?", ["Davomiylik", "Sana", "Vaqt mintaqasi", "Soat"], "Qo'shiladi/ayiriladi."),
    ("`python -m venv .venv` necha marta?", ["Loyihaga bir marta", "Har ochganda", "Har kuni", "Hech qachon"], "Faollashtirish har safar."),
    ("`random.sample(r, 2)`?", ["Takrorsiz 2 ta", "Takrorli 2 ta", "Aralashtiradi", "Saralaydi"], "sample."),
    ("Paket ichidagi nisbiy import?", ["from .x import y", "from x import y", "import .x", "from / import"], "Nuqta."),
    ("`date.weekday()` yakshanba?", ["6", "7", "0", "1"], "Dushanba 0."),
]
