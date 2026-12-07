"""19-mavzu: Javob modeli — response_model (FastAPI hujjati: Response Model - Return Type).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Response Model). 14.3-darsdagi Decimal muammosi
shu yerda yechiladi (response_model ichida Decimal matn bo'lib seriyalanadi — tekshirilgan). Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 19,
    "group": "2-qism: Javoblar",
    "title": "Javob modeli (response_model)",
    "emoji": "🎯",
    "description": "Qaytish turi va response_model: javobni filtrlash (parolni yashirish), hujjatlash va tekshirish; exclude_unset va boshqa sozlamalar; javob xatosi (ResponseValidationError).",
}

LESSONS = [
    # ------------------------------------------------------------------ 19.1
    {
        "id": "19.1",
        "title": "Qaytish turi: javobni filtrlash",
        "body": [
            ("p", "Hozirgacha biz faqat **kiruvchi** ma'lumotni tekshirdik. Lekin **chiquvchi** ma'lumot ham muhim. 11.3-darsda parolni javobga qo'shmaslik uchun lug'atni qo'lda yasagan edik. "
                  "Bu xatoga moyil: bir kun kimdir `return f` deb yozib qo'yadi va parol hammaga ochiladi. FastAPI'da javob shaklini **funksiyaning qaytish turi** bilan belgilash mumkin:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class RoyxatKirish(BaseModel):
    login: str
    parol: str


class Foydalanuvchi(BaseModel):
    login: str


@app.post("/royxat")
def royxat(f: RoyxatKirish) -> Foydalanuvchi:
    return f''',
                "http": [("POST", "/royxat", {"json": {"login": "aziz", "parol": "maxfiy123"}})],
                "out": '''→ POST /royxat
  body: {"login": "aziz", "parol": "maxfiy123"}
← 200
{"login": "aziz"}''',
                "lines": [(7, "Kirish modeli — mijoz nima yuboradi: login va parol."),
                          (12, "Chiqish modeli — mijozga nima qaytadi: faqat login."),
                          (16, "`-> Foydalanuvchi` — qaytish turi. FastAPI javobni shu model orqali o'tkazadi."),
                          (17, "Biz parolli obyektning o'zini qaytardik, lekin javobda parol yo'q — chiqish modelida bunday maydon yo'qligi uchun u filtrlab tashlandi.")],
            }),
            ("p", "Qaytish turi uch ish qiladi: **filtrlaydi** (modelda yo'q maydonlarni olib tashlaydi), **tekshiradi** (javob modelga mos kelmasa — server xatosi, 19.3-dars) "
                  "va **hujjatlaydi** (`/docs` da javob sxemasi ko'rinadi)."),
            ("h", "response_model parametri"),
            ("p", "Ba'zan funksiya lug'at yoki boshqa tur qaytaradi va qaytish turini model qilib yozish noto'g'ri bo'ladi (muharrir \"lug'at `Foydalanuvchi` emas\" deb ogohlantiradi). "
                  "Bunday holatda model dekoratorga `response_model=` bilan beriladi:"),
            ("code", {
                "code": '''from typing import Any

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Foydalanuvchi(BaseModel):
    login: str


BAZA = {"aziz": {"login": "aziz", "parol_xeshi": "a1b2c3", "admin": False}}


@app.get("/foydalanuvchilar/{login}", response_model=Foydalanuvchi)
def olish(login: str) -> Any:
    return BAZA[login]''',
                "http": [("GET", "/foydalanuvchilar/aziz")],
                "out": '''→ GET /foydalanuvchilar/aziz
← 200
{"login": "aziz"}''',
                "lines": [(12, "\"Baza\"dagi yozuvda maxfiy maydonlar ham bor: parol xeshi va admin belgisi."),
                          (15, "`response_model=` qaytish turidan ustun turadi: javob shu model bo'yicha filtrlanadi."),
                          (16, "`-> Any` — muharrirga \"bu yerda istalgan narsa qaytishi mumkin\" deymiz; filtrlashni `response_model` bajaradi.")],
            }),
            ("tip", "Ikkalasi berilsa, `response_model` ustun. Qoida: model qaytarsangiz — qaytish turi; lug'at yoki baza obyekti qaytarsangiz — `response_model=`."),
            ("summary", [
                "Qaytish turi (`-> Model`) yoki `response_model=Model` — javob shakli.",
                "Modelda yo'q maydonlar (parol, xesh) javobdan avtomatik olib tashlanadi.",
                "Kirish va chiqish uchun alohida modellar — xavfsiz amaliyot.",
            ]),
        ],
        "exercises": [
            ("Javob modelini dekoratorda beradigan parametr nomi?", ["response_model"]),
            ("Natija nima?\n`from fastapi import FastAPI`\n`from fastapi.testclient import TestClient`\n`from pydantic import BaseModel`\n`class O(BaseModel):`\n`    a: int`\n`app = FastAPI()`\n`@app.get(\"/x\")`\n`def f() -> O: return {\"a\": 1, \"b\": 2}`\n`print(TestClient(app).get(\"/x\").json())`", ["{'a': 1}"],
             'from fastapi import FastAPI\nfrom fastapi.testclient import TestClient\nfrom pydantic import BaseModel\nclass O(BaseModel):\n    a: int\napp = FastAPI()\n@app.get("/x")\ndef f() -> O: return {"a": 1, "b": 2}\nprint(TestClient(app).get("/x").json())'),
        ],
        "quiz": [
            ("Qaytish turi `-> Foydalanuvchi` (faqat login) va parolli obyekt qaytarildi — javobda?", ["Faqat login", "Login va parol", "422", "500"], "Filtrlash."),
            ("Qaytish turining uchta vazifasi?", ["Filtrlash, tekshirish, hujjatlash", "Tezlashtirish, siqish, keshlash", "Faqat hujjat", "Faqat tekshirish"], "Uchala."),
            ("Ikkalasi berilsa (`-> A` va `response_model=B`), qaysi ishlatiladi?", ["response_model (B)", "Qaytish turi (A)", "Ikkalasi", "Xato"], "response_model ustun."),
            ("Nega kirish va chiqish modellari alohida?", ["Maxfiy maydonlar javobga tushmasligi uchun", "Tezlik uchun", "Majburiy sintaksis", "Farqi yo'q"], "Xavfsizlik."),
            ("Funksiya baza yozuvini (lug'at) qaytarsa, qaysi usul qulay?", ["`response_model=Model` va `-> Any`", "`-> Model`", "Hech qaysi", "`-> dict`"], "Muharrir ogohlantirmaydi."),
        ],
    },
    # ------------------------------------------------------------------ 19.2
    {
        "id": "19.2",
        "title": "exclude_unset va boshqa sozlamalar",
        "body": [
            ("p", "Javob modelidagi standart qiymatlar ham javobga chiqadi. Ba'zan bu keraksiz: masalan, bazada faqat haqiqatan saqlangan maydonlarni qaytarmoqchimiz. "
                  "Buning uchun `response_model_exclude_unset=True` bor (6.2-darsdagi `model_dump(exclude_unset=True)` ning javob uchun varianti):"),
            ("code", {
                "code": '''from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Mahsulot(BaseModel):
    nom: str
    narx: float
    tavsif: str | None = None
    soliq: float = 12.0


BAZA = {"olma": {"nom": "Olma", "narx": 12000}, "anor": {"nom": "Anor", "narx": 18000, "soliq": 0}}


@app.get("/toliq/{kalit}", response_model=Mahsulot)
def toliq(kalit: str):
    return BAZA[kalit]


@app.get("/qisqa/{kalit}", response_model=Mahsulot, response_model_exclude_unset=True)
def qisqa(kalit: str):
    return BAZA[kalit]''',
                "http": [("GET", "/toliq/olma"), ("GET", "/qisqa/olma"), ("GET", "/qisqa/anor")],
                "out": '''→ GET /toliq/olma
← 200
{"nom": "Olma", "narx": 12000.0, "tavsif": null, "soliq": 12.0}

→ GET /qisqa/olma
← 200
{"nom": "Olma", "narx": 12000.0}

→ GET /qisqa/anor
← 200
{"nom": "Anor", "narx": 18000.0, "soliq": 0.0}''',
                "lines": [(16, "Odatiy holat: barcha maydonlar, standart qiymatlar ham (`tavsif: null`, `soliq: 12.0`)."),
                          (21, "`exclude_unset=True` — faqat ma'lumotda haqiqatan bor maydonlar."),
                          (13, "Anor uchun `soliq: 0` aniq yozilgan — u standart qiymatdan farqli bo'lmasa ham \"berilgan\" hisoblanadi va javobga chiqadi.")],
            }),
            ("table", [
                ["Parametr", "Nima qiladi"],
                ["`response_model_exclude_unset=True`", "Berilmagan maydonlarni chiqarmaydi"],
                ["`response_model_exclude_defaults=True`", "Standart qiymatiga teng maydonlarni chiqarmaydi"],
                ["`response_model_exclude_none=True`", "`None` qiymatli maydonlarni chiqarmaydi"],
                ["`response_model_include={\"nom\"}`", "Faqat ko'rsatilgan maydonlar"],
                ["`response_model_exclude={\"soliq\"}`", "Ko'rsatilganlardan tashqari hammasi"],
            ]),
            ("tip", "`include`/`exclude` tez yechim, lekin hujjatda model baribir to'liq ko'rinadi. Toza yo'l — kerakli maydonlar bilan alohida model yozish (20-mavzu)."),
            ("h", "Decimal muammosining yechimi"),
            ("p", "14.3-darsda yalang'och `Decimal` javobda `float` ga aylanib, aniqlik yo'qolishini ko'rgan edik. Javob modeli buni hal qiladi:"),
            ("code", {
                "code": '''from decimal import Decimal

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Narx(BaseModel):
    summa: Decimal


@app.get("/narx", response_model=Narx)
def narx():
    return {"summa": Decimal("0.10") * 3}''',
                "http": [("GET", "/narx")],
                "out": '''→ GET /narx
← 200
{"summa": "0.30"}''',
                "lines": [(15, "Lug'at qaytardik, lekin `response_model` uni `Narx` orqali o'tkazdi — `Decimal` aniq matn bo'lib chiqdi.")],
            }),
            ("summary", [
                "`response_model_exclude_unset=True` — faqat haqiqatan berilgan maydonlar.",
                "`exclude_defaults`, `exclude_none`, `include`, `exclude` — boshqa filtrlar.",
                "Javob modeli `Decimal` ni aniq matn sifatida qaytaradi.",
            ]),
        ],
        "exercises": [
            ("Berilmagan maydonlarni javobdan chiqarmaydigan dekorator parametri? (`...=True`)", ["response_model_exclude_unset", "response_model_exclude_unset=True"]),
            ("`None` qiymatli maydonlarni chiqarmaslik uchun parametr?", ["response_model_exclude_none", "response_model_exclude_none=True"]),
        ],
        "quiz": [
            ("`exclude_unset=True` va ma'lumotda `soliq: 0` aniq yozilgan — chiqadimi?", ["Ha, chunki berilgan", "Yo'q", "Faqat 0 bo'lmasa", "Xato"], "Berilgan maydon."),
            ("`response_model_exclude_defaults` nima qiladi?", ["Standart qiymatiga teng maydonlarni chiqarmaydi", "Berilmaganlarni", "None'larni", "Hammasini"], "Defaults."),
            ("`include`/`exclude` kamchiligi?", ["Hujjatda model baribir to'liq ko'rinadi", "Ishlamaydi", "Sekin", "Xavfli"], "Alohida model tozaroq."),
            ("`response_model` ichidagi `Decimal(\"0.30\")` javobda?", ["\"0.30\"", "0.3", "0.30", "Xato"], "Aniq matn."),
            ("Odatiy holatda standart qiymatli maydonlar javobga chiqadimi?", ["Ha", "Yo'q", "Faqat None", "Faqat int"], "To'liq model."),
        ],
    },
    # ------------------------------------------------------------------ 19.3
    {
        "id": "19.3",
        "title": "Javob tekshiruvi va ro'yxatlar, mavzu xulosasi",
        "body": [
            ("p", "Javob modeli faqat filtrlamaydi, **tekshiradi** ham. Funksiya modelga mos kelmaydigan narsa qaytarsa — bu mijozning emas, **serverning** xatosi. "
                  "Shuning uchun mijoz 422 emas, 500 oladi, terminalda esa `ResponseValidationError` chiqadi:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()


class Foydalanuvchi(BaseModel):
    login: str


@app.get("/men", response_model=Foydalanuvchi)
def men():
    return {"ism": "Aziz"}


TestClient(app).get("/men")''',
                "error": "ResponseValidationError: 1 validation error:",
                "lines": [(14, "Xato: modelda `login` majburiy, biz esa `ism` qaytardik. Bunday holat odatda baza tuzilmasi o'zgarganda yoki maydon nomi xato yozilganda bo'ladi."),
                          (17, "Server ishga tushganda mijoz 500 oladi. Xato xabarida `loc: ('response', 'login')` — muammo **javobda**.")],
            }),
            ("p", "Bu foydali himoya: noto'g'ri yoki to'liq bo'lmagan ma'lumot mijozga jimgina ketib qolmaydi, xato darhol ko'rinadi va testlarda ushlanadi (50-mavzu)."),
            ("h", "Ro'yxat va boshqa turlar"),
            ("code", {
                "code": '''from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Kitob(BaseModel):
    nom: str


@app.get("/kitoblar")
def kitoblar() -> list[Kitob]:
    return [{"nom": "Sarob", "muallif": "Qahhor"}, {"nom": "Kecha va kunduz"}]


@app.get("/narxlar")
def narxlar() -> dict[str, float]:
    return {"olma": 12000, "nok": 15000.5}''',
                "http": [("GET", "/kitoblar"), ("GET", "/narxlar")],
                "out": '''→ GET /kitoblar
← 200
[{"nom": "Sarob"}, {"nom": "Kecha va kunduz"}]

→ GET /narxlar
← 200
{"olma": 12000.0, "nok": 15000.5}''',
                "lines": [(12, "`list[Kitob]` — har bir element filtrlanadi: `muallif` olib tashlandi."),
                          (17, "`dict[str, float]` — qiymatlar `float` ga o'giriladi: `12000` → `12000.0`.")],
            }),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Kerak", "Yozilishi"],
                ["Model qaytaraman", "`def f() -> Javob:`"],
                ["Lug'at/baza obyekti qaytaraman", "`@app.get(..., response_model=Javob)` + `-> Any`"],
                ["Ro'yxat", "`-> list[Javob]`"],
                ["Faqat berilgan maydonlar", "`response_model_exclude_unset=True`"],
                ["Javob tekshiruvini o'chirish", "`response_model=None` (masalan, `Response` qaytarganda)"],
            ]),
            ("summary", [
                "Javob modelga mos kelmasa — 500 va `ResponseValidationError` (`loc` da `response`).",
                "`list[Model]`, `dict[str, T]` kabi turlar ham filtrlanadi va o'giriladi.",
                "Keyingi mavzu: bir nechta bog'liq modellarni (kirish, chiqish, baza) toza tashkil qilish.",
            ]),
        ],
        "exercises": [
            ("Javob modelga mos kelmasa, mijoz qaysi status kodini oladi?", ["500"]),
            ("Bunday holatda terminalda qaysi xato turi chiqadi?", ["ResponseValidationError"]),
        ],
        "quiz": [
            ("Javob modelga mos kelmasa — kimning xatosi?", ["Serverning (500)", "Mijozning (422)", "Brauzerning", "Tarmoqning"], "Biz qaytargan ma'lumot noto'g'ri."),
            ("`ResponseValidationError` dagi `loc` ning birinchi elementi?", ["response", "body", "query", "path"], "Javobda."),
            ("`-> list[Kitob]` va elementda ortiqcha maydon?", ["Har bir elementdan olib tashlanadi", "422", "500", "Qoladi"], "Filtrlash."),
            ("Javob tekshiruvining foydasi?", ["Noto'g'ri ma'lumot jimgina ketmaydi", "Tezlik", "Kamroq kod", "Kesh"], "Xato darhol ko'rinadi."),
            ("`Response` obyektini qaytarganda javob modelini o'chirish?", ["`response_model=None`", "`response_model=False`", "`-> None`", "Mumkin emas"], "Tekshiruvsiz."),
        ],
    },
]

HOMEWORK = [
    "1) `TalabaKirish` (ism, telefon, parol) va `TalabaJavob` (id, ism) modellari bilan `POST /talabalar` yozing; javobda parol va telefon yo'qligini tekshiring.",
    "2) `GET /talabalar` — `list[TalabaJavob]`; \"baza\"dagi yozuvlarda ortiqcha maydonlar bo'lsin.",
    "3) Ataylab modelga mos kelmaydigan javob qaytaring va terminaldagi `ResponseValidationError` ni o'qing.",
]

EXTRA = [
    ("Javobdan parolni yashirishning to'g'ri usuli?", ["Parolsiz javob modeli", "Qo'lda del", "Frontend'da yashirish", "Shifrlash"], "response_model."),
    ("`response_model` va qaytish turi ikkalasi berilsa?", ["response_model ustun", "Qaytish turi ustun", "Xato", "Ikkalasi qo'llanadi"], "Ustunlik."),
    ("Javob modelga mos kelmasa?", ["500", "422", "200", "404"], "Server xatosi."),
    ("`exclude_unset=True` javobda?", ["Faqat berilgan maydonlar", "Hamma maydonlar", "Faqat None'lar", "Hech narsa"], "Berilmaganlar chiqmaydi."),
    ("Javob modeli Decimal'ni?", ["Aniq matn sifatida qaytaradi", "float qiladi", "Tashlab yuboradi", "Xato beradi"], "14.3 muammosi yechimi."),
]
