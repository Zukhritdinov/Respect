"""30-mavzu: Bog'liqliklar — Depends asoslari (FastAPI hujjati: Dependencies).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Dependencies). Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 30,
    "group": "5-qism: Yangilash va bog'liqliklar",
    "title": "Bog'liqliklar (Depends)",
    "emoji": "🔌",
    "description": "Dependency Injection nima va nega kerak: takrorlanuvchi parametrlarni bitta funksiyaga yig'ish, Depends, Annotated taxallusi, bog'liqlikdan xato qaytarish va OpenAPI'dagi ko'rinishi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 30.1
    {
        "id": "30.1",
        "title": "Depends: takrorlanuvchi kodni bir joyga yig'ish",
        "body": [
            ("p", "Tasavvur qiling: o'nta endpoint ro'yxat qaytaradi va har birida bir xil `q`, `skip`, `limit` parametrlari bor. Ularni har safar qayta yozish — zerikarli, "
                  "va bitta qoidani (masalan `limit` ning chegarasini) o'zgartirganda o'n joyni tuzatish kerak bo'ladi. FastAPI'da buning yechimi — **bog'liqlik** (dependency):"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI, Query

app = FastAPI()


def sahifalash(q: str | None = None, skip: int = 0, limit: Annotated[int, Query(le=100)] = 10):
    return {"q": q, "skip": skip, "limit": limit}


@app.get("/kitoblar")
def kitoblar(p: Annotated[dict, Depends(sahifalash)]):
    return {"manba": "kitoblar", **p}


@app.get("/mualliflar")
def mualliflar(p: Annotated[dict, Depends(sahifalash)]):
    return {"manba": "mualliflar", **p}''',
                "http": [("GET", "/kitoblar?q=sarob&limit=5"), ("GET", "/mualliflar?skip=20"), ("GET", "/mualliflar?limit=500")],
                "out": '''→ GET /kitoblar?q=sarob&limit=5
← 200
{"manba": "kitoblar", "q": "sarob", "skip": 0, "limit": 5}

→ GET /mualliflar?skip=20
← 200
{"manba": "mualliflar", "q": null, "skip": 20, "limit": 10}

→ GET /mualliflar?limit=500
← 422
{"detail": [{"type": "less_than_equal", "loc": ["query", "limit"], "msg": "Input should be less than or equal to 100", "input": "500", "ctx": {"le": 100}}]}''',
                "lines": [(8, "Bog'liqlik — oddiy funksiya. Parametrlari endpoint parametrlari kabi o'qiladi va tekshiriladi: query, `Query()` cheklovlari, standart qiymatlar."),
                          (13, "`Depends(sahifalash)` — \"bu qiymatni o'zim hisoblamayman, FastAPI `sahifalash` ni chaqirib, natijasini bersin\". Funksiyani chaqirmaymiz (qavssiz!), faqat uzatamiz."),
                          (14, "`p` — `sahifalash` qaytargan lug'at. Endpoint ichida u tayyor qiymat sifatida keladi."),
                          (18, "Ikkinchi endpoint xuddi shu bog'liqlikdan foydalanadi — parametrlar va ularning qoidalari bir joyda.")],
            }),
            ("p", "Uchinchi so'rovda `limit=500` rad etildi — garchi `le=100` qoidasi endpoint'da emas, bog'liqlik ichida yozilgan bo'lsa ham. FastAPI so'rov kelganda shunday ishlaydi:"),
            ("steps", [
                "Endpoint parametrlarida `Depends(...)` ni ko'radi.",
                "Bog'liqlik funksiyasining parametrlarini so'rovdan o'qiydi va tekshiradi (xato bo'lsa — 422, endpoint chaqirilmaydi).",
                "Bog'liqlikni chaqiradi va natijani endpoint parametriga beradi.",
                "Endpoint'ni chaqiradi.",
            ]),
            ("p", "Bu usul **Dependency Injection** (bog'liqlikni kiritish) deyiladi: kod o'ziga kerak narsani o'zi yaratmaydi, uni tashqaridan \"kiritishadi\". "
                  "Keyingi mavzularda shu mexanizm bilan ma'lumotlar bazasi sessiyasi (42), joriy foydalanuvchi (37) va ruxsatlar tekshiriladi."),
            ("summary", [
                "Bog'liqlik — oddiy funksiya; parametrlari so'rovdan o'qiladi va tekshiriladi.",
                "`Annotated[tur, Depends(funksiya)]` — funksiya qavssiz uzatiladi, FastAPI o'zi chaqiradi.",
                "Bitta bog'liqlik ko'p endpoint'da: qoidalar bir joyda o'zgartiriladi.",
            ]),
        ],
        "exercises": [
            ("Bog'liqlikni e'lon qiladigan FastAPI funksiyasi?", ["Depends", "Depends()"]),
            ("`Depends(sahifalash())` — qavs bilan yozish to'g'rimi? (ha/yo'q)", ["yo'q", "yoq", "Yo'q", "Yoq"]),
        ],
        "quiz": [
            ("Bog'liqlik funksiyasining parametrlari qayerdan o'qiladi?", ["So'rovdan, endpoint parametrlari kabi", "Faqat body'dan", "Faqat header'dan", "Hech qayerdan"], "Query, path, header..."),
            ("Bog'liqlikdagi `Query(le=100)` buzilsa?", ["422, endpoint chaqirilmaydi", "Endpoint chaqiriladi", "500", "Qoida e'tiborsiz"], "Tekshiruv oldin."),
            ("`Depends(f)` da `f` ni kim chaqiradi?", ["FastAPI", "Dasturchi", "Pydantic", "Uvicorn"], "Injection."),
            ("Bog'liqliklarning asosiy foydasi?", ["Takrorlanuvchi kodni bir joyga yig'ish", "Tezlik", "Faqat xavfsizlik", "Kamroq xotira"], "Qayta ishlatish."),
            ("Dependency Injection ma'nosi?", ["Kerakli narsani tashqaridan kiritish", "Kodni shifrlash", "Bazaga ulanish", "Fayl yuklash"], "Kod o'zi yaratmaydi."),
        ],
    },
    # ------------------------------------------------------------------ 30.2
    {
        "id": "30.2",
        "title": "Taxallus, bog'liqlikdan xato qaytarish va mavzu xulosasi",
        "body": [
            ("p", "`Annotated[dict, Depends(sahifalash)]` uzun yozuv va har endpoint'da takrorlanadi. Uni bir marta **taxallus** (o'zgaruvchi) sifatida saqlash mumkin — "
                  "`Annotated` oddiy Python turi bo'lgani uchun bu to'liq ishlaydi. Bundan tashqari, bog'liqlik `HTTPException` ko'tarib, so'rovni endpoint'gacha to'xtatishi mumkin:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException

app = FastAPI()

TILLAR = {"uz", "ru", "en"}


async def til_olish(accept_language: Annotated[str, Header()] = "uz") -> str:
    til = accept_language.split(",")[0].strip()[:2].lower()
    if til not in TILLAR:
        raise HTTPException(status_code=406, detail=f"Til qo'llab-quvvatlanmaydi: {til}")
    return til


Til = Annotated[str, Depends(til_olish)]

SALOM = {"uz": "Assalomu alaykum", "ru": "Здравствуйте", "en": "Hello"}


@app.get("/salom")
def salom(til: Til):
    return {"til": til, "matn": SALOM[til]}''',
                "http": [("GET", "/salom"), ("GET", "/salom", {"headers": {"Accept-Language": "ru-RU,ru;q=0.9"}}),
                         ("GET", "/salom", {"headers": {"Accept-Language": "de"}})],
                "out": '''→ GET /salom
← 200
{"til": "uz", "matn": "Assalomu alaykum"}

→ GET /salom
  Accept-Language: ru-RU,ru;q=0.9
← 200
{"til": "ru", "matn": "Здравствуйте"}

→ GET /salom
  Accept-Language: de
← 406
{"detail": "Til qo'llab-quvvatlanmaydi: de"}''',
                "lines": [(10, "Bog'liqlik `async def` ham, oddiy `def` ham bo'lishi mumkin — FastAPI ikkalasini to'g'ri chaqiradi. Endpoint'ning o'zi `def` bo'lsa ham farqi yo'q."),
                          (11, "Brauzer `ru-RU,ru;q=0.9` kabi uzun qiymat yuboradi — birinchi tilning ikki harfini olamiz."),
                          (13, "Bog'liqlikdan `HTTPException` — so'rov shu yerda to'xtaydi, endpoint umuman chaqirilmaydi."),
                          (17, "Taxallus: `Til` endi butun turi bilan birga qayta ishlatiladigan nom. Endpoint'da faqat `til: Til` yoziladi."),
                          (23, "Endpoint'ga tekshirilgan, tozalangan til keladi — ichida qo'shimcha tekshiruv shart emas.")],
            }),
            ("p", "Bog'liqlikning parametrlari OpenAPI hujjatiga ham avtomatik tushadi: `/docs` sahifasida `/salom` uchun `accept-language` header'i ko'rinadi, "
                  "garchi u endpoint'da emas, bog'liqlikda e'lon qilingan bo'lsa ham:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI, Query
from fastapi.testclient import TestClient

app = FastAPI()


def sahifalash(skip: int = 0, limit: Annotated[int, Query(le=100)] = 10):
    return {"skip": skip, "limit": limit}


@app.get("/kitoblar")
def kitoblar(p: Annotated[dict, Depends(sahifalash)]):
    return p


sxema = TestClient(app).get("/openapi.json").json()
for prm in sxema["paths"]["/kitoblar"]["get"]["parameters"]:
    print(prm["name"], prm["in"], prm["schema"])''',
                "out": '''skip query {'type': 'integer', 'default': 0, 'title': 'Skip'}
limit query {'type': 'integer', 'maximum': 100, 'default': 10, 'title': 'Limit'}''',
                "lines": [(18, "OpenAPI sxemasini o'qiymiz — `/docs` sahifasi aynan shu ma'lumotdan chiziladi."),
                          (19, "Endpoint'da faqat `p` bor, lekin sxemada bog'liqlikning parametrlari — `skip` va `limit` qoidalari bilan.")],
            }),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Kerak", "Yozilishi"],
                ["Bog'liqlik", "oddiy `def` yoki `async def` funksiya"],
                ["Ulash", "`p: Annotated[tur, Depends(funksiya)]`"],
                ["Qayta ishlatiladigan taxallus", "`Til = Annotated[str, Depends(til_olish)]`"],
                ["So'rovni to'xtatish", "bog'liqlik ichida `raise HTTPException(...)`"],
            ]),
            ("summary", [
                "Taxallus (`X = Annotated[..., Depends(...)]`) takrorlanishni yo'qotadi.",
                "Bog'liqlik `HTTPException` ko'tarsa, endpoint chaqirilmaydi.",
                "Bog'liqlik parametrlari `/docs` hujjatida avtomatik ko'rinadi.",
                "Keyingi mavzu: klassni bog'liqlik sifatida ishlatish.",
            ]),
        ],
        "exercises": [
            ("Bog'liqlik ichida so'rovni 401 bilan to'xtatish uchun nima ko'tariladi? (`raise ...(status_code=401)`)", ["HTTPException"]),
            ("Bog'liqlik `async def` bo'lishi mumkinmi? (ha/yo'q)", ["ha", "Ha"]),
        ],
        "quiz": [
            ("Bog'liqlik `HTTPException` ko'tarsa, endpoint?", ["Chaqirilmaydi", "Baribir chaqiriladi", "500 qaytaradi", "Ikki marta chaqiriladi"], "To'xtaydi."),
            ("`Til = Annotated[str, Depends(til_olish)]` nima?", ["Qayta ishlatiladigan tur taxallusi", "Funksiya chaqiruvi", "Yangi klass", "Xato"], "Annotated — oddiy tur."),
            ("`def` endpoint `async def` bog'liqlikdan foydalana oladimi?", ["Ha", "Yo'q", "Faqat await bilan", "Faqat klassda"], "FastAPI ikkalasini boshqaradi."),
            ("Bog'liqlik parametrlari /docs da ko'rinadimi?", ["Ha, avtomatik", "Yo'q", "Faqat description bilan", "Faqat tags bilan"], "OpenAPI'ga tushadi."),
            ("Brauzerning `Accept-Language` header'ini o'qish uchun parametr nomi?", ["accept_language", "acceptLanguage", "accept-language", "AcceptLanguage"], "Pastki chiziq — 16-mavzu."),
        ],
    },
]

HOMEWORK = [
    "1) `sahifalash` bog'liqligini yozing (`skip >= 0`, `1 <= limit <= 50`) va uni uchta endpoint'da (`/kurslar`, `/talabalar`, `/ustozlar`) taxallus orqali ishlating.",
    "2) `X-Ilova-Versiya` header'ini o'qiydigan bog'liqlik yozing: versiya `2` dan kichik bo'lsa 426 (\"Ilovani yangilang\") qaytarsin.",
]

EXTRA = [
    ("Bog'liqlik qanday ulanadi?", ["`Annotated[tur, Depends(f)]`", "`@depends`", "`f()`", "`import f`"], "Depends."),
    ("`Depends(f())` xatomi?", ["Ha — funksiya qavssiz uzatiladi", "Yo'q", "Faqat async'da", "Faqat klassda"], "FastAPI o'zi chaqiradi."),
    ("Bog'liqlikdagi tekshiruv xatosi?", ["422", "500", "404", "200"], "Endpoint kabi."),
    ("Taxallus foydasi?", ["Takrorlanmaslik", "Tezlik", "Xavfsizlik", "Majburiy"], "Bir marta yoziladi."),
    ("Bog'liqlik nima qaytarishi mumkin?", ["Istalgan qiymat", "Faqat dict", "Faqat model", "Hech narsa"], "Endpoint parametriga tushadi."),
]
