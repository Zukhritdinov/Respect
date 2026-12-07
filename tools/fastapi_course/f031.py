"""31-mavzu: Klass bog'liqlik sifatida (FastAPI hujjati: Classes as Dependencies).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Classes as Dependencies). Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 31,
    "group": "5-qism: Yangilash va bog'liqliklar",
    "title": "Klass bog'liqlik sifatida",
    "emoji": "🧱",
    "description": "Depends istalgan chaqiriladigan obyektni qabul qiladi: klassning __init__ parametrlari so'rovdan o'qiladi, natija esa avtokomplit ishlaydigan obyekt; Depends() qisqartmasi va sozlanadigan bog'liqlik (__call__).",
}

LESSONS = [
    # ------------------------------------------------------------------ 31.1
    {
        "id": "31.1",
        "title": "Lug'at o'rniga obyekt: klass bog'liqlik",
        "body": [
            ("p", "30-mavzudagi `sahifalash` lug'at qaytardi. Lug'atning kamchiligi: muharrir `p[\"limit\"]` da kalit nomini bilmaydi, xato yozsangiz (`p[\"limt\"]`) "
                  "faqat ishga tushganda `KeyError` chiqadi. FastAPI uchun bog'liqlik funksiya bo'lishi shart emas — **chaqirsa bo'ladigan** har qanday narsa yetarli. Klass ham chaqiriladi: "
                  "`Sahifa(...)` yangi obyekt yaratadi. Demak klassni ham `Depends` ga berish mumkin:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI, Query

app = FastAPI()

KITOBLAR = ["Sarob", "O'tkan kunlar", "Mehrobdan chayon", "Kecha va kunduz", "Ufq"]


class Sahifa:
    def __init__(self, skip: int = 0, limit: Annotated[int, Query(ge=1, le=50)] = 2):
        self.skip = skip
        self.limit = limit

    def kes(self, royxat: list) -> list:
        return royxat[self.skip : self.skip + self.limit]


@app.get("/kitoblar")
def kitoblar(sahifa: Annotated[Sahifa, Depends(Sahifa)]):
    return {"jami": len(KITOBLAR), "skip": sahifa.skip, "natija": sahifa.kes(KITOBLAR)}''',
                "http": [("GET", "/kitoblar"), ("GET", "/kitoblar?skip=2&limit=3"), ("GET", "/kitoblar?limit=0")],
                "out": '''→ GET /kitoblar
← 200
{"jami": 5, "skip": 0, "natija": ["Sarob", "O'tkan kunlar"]}

→ GET /kitoblar?skip=2&limit=3
← 200
{"jami": 5, "skip": 2, "natija": ["Mehrobdan chayon", "Kecha va kunduz", "Ufq"]}

→ GET /kitoblar?limit=0
← 422
{"detail": [{"type": "greater_than_equal", "loc": ["query", "limit"], "msg": "Input should be greater than or equal to 1", "input": "0", "ctx": {"ge": 1}}]}''',
                "lines": [(11, "FastAPI klassning `__init__` parametrlarini o'qiydi — xuddi funksiya bog'liqligidagidek: query, standart qiymatlar, `Query()` qoidalari."),
                          (15, "Obyektning foydasi: ma'lumot bilan birga **metodlar** ham keladi. Kesish mantiqi endi har endpoint'da takrorlanmaydi."),
                          (20, "FastAPI `Sahifa(skip=..., limit=...)` ni chaqiradi va tayyor obyektni `sahifa` ga beradi."),
                          (21, "`sahifa.skip` — muharrir atribut nomlarini biladi, avtokomplit ishlaydi va xato nomni darhol ko'rsatadi.")],
            }),
            ("p", "`Annotated[Sahifa, Depends(Sahifa)]` da klass nomi ikki marta yozildi: birinchisi — **tur** (muharrir va o'quvchi uchun), ikkinchisi — FastAPI chaqiradigan **narsa**. "
                  "Bu takrorlanish uchun qisqartma bor: `Depends()` ichi bo'sh qolsa, FastAPI turdagi klassni o'zi oladi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI

app = FastAPI()


class Filtr:
    def __init__(self, q: str | None = None, faqat_mavjud: bool = False):
        self.q = q
        self.faqat_mavjud = faqat_mavjud


@app.get("/qidiruv")
def qidiruv(f: Annotated[Filtr, Depends()]):
    return {"q": f.q, "faqat_mavjud": f.faqat_mavjud}''',
                "http": [("GET", "/qidiruv?q=roman&faqat_mavjud=true")],
                "out": '''→ GET /qidiruv?q=roman&faqat_mavjud=true
← 200
{"q": "roman", "faqat_mavjud": true}''',
                "lines": [(15, "`Depends()` bo'sh — FastAPI `Annotated` dagi tur `Filtr` ni bog'liqlik sifatida ishlatadi. Bu qisqartma faqat klasslar uchun ishlaydi.")],
            }),
            ("tip", "Shunga o'xshash vazifani 9-mavzudagi **query modeli** (`Annotated[Model, Query()]`) ham bajaradi. Farqi: Pydantic modeli faqat ma'lumot va tekshiruv uchun, klass bog'liqlik esa "
                    "metodlar va ichki holatga ega bo'la oladi hamda boshqa bog'liqliklarga tayanishi mumkin (32-mavzu)."),
            ("summary", [
                "`Depends` istalgan chaqiriladigan obyektni oladi — klassni ham.",
                "Klassning `__init__` parametrlari so'rovdan o'qiladi va tekshiriladi.",
                "Natija — obyekt: avtokomplit, metodlar.",
                "`Annotated[Klass, Depends()]` — klass nomini takrorlamaslik uchun qisqartma.",
            ]),
        ],
        "exercises": [
            ("Klass bog'liqlikda FastAPI klassning qaysi metodi parametrlarini o'qiydi?", ["__init__"]),
            ("`Annotated[Filtr, Depends(Filtr)]` ning qisqa shakli? (`Annotated[Filtr, ...]`)", ["Depends()"]),
        ],
        "quiz": [
            ("Bog'liqlik bo'lishi uchun nima yetarli?", ["Chaqirib bo'ladigan obyekt (callable)", "Faqat funksiya", "Faqat async funksiya", "Pydantic modeli"], "Klass ham chaqiriladi."),
            ("Klass bog'liqlikning lug'atdan afzalligi?", ["Avtokomplit va metodlar", "Tezlik", "Kamroq kod", "Xavfsizlik"], "Atributlar ma'lum."),
            ("`Depends()` (bo'sh) qachon ishlaydi?", ["Tur klass bo'lganda", "Har doim", "Faqat funksiya bilan", "Hech qachon"], "Turdan oladi."),
            ("`?limit=0` va `Query(ge=1)` klass `__init__` da?", ["422", "200", "500", "limit=1"], "Tekshiruv bir xil."),
            ("`Annotated[Sahifa, Depends(Sahifa)]` dagi birinchi `Sahifa`?", ["Tur (muharrir uchun)", "Chaqiriladigan narsa", "Ortiqcha", "Xato"], "Ikkinchisi — FastAPI uchun."),
        ],
    },
    # ------------------------------------------------------------------ 31.2
    {
        "id": "31.2",
        "title": "Sozlanadigan bog'liqlik (__call__) va mavzu xulosasi",
        "body": [
            ("p", "Ba'zan bir xil tekshiruv turli qiymat bilan kerak bo'ladi: bir endpoint'da `limit` ko'pi bilan 10, boshqasida 100. Har biri uchun alohida funksiya yozmaslik uchun "
                  "**obyekt**ning o'zini bog'liqlik qilish mumkin. Obyekt `__call__` metodiga ega bo'lsa, uni funksiya kabi chaqirish mumkin — FastAPI aynan `__call__` parametrlarini o'qiydi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException

app = FastAPI()


class LimitTekshir:
    def __init__(self, eng_kop: int):
        self.eng_kop = eng_kop

    def __call__(self, limit: int = 10) -> int:
        if limit > self.eng_kop:
            raise HTTPException(status_code=400, detail=f"limit {self.eng_kop} dan oshmasin")
        return limit


kichik = LimitTekshir(eng_kop=10)
katta = LimitTekshir(eng_kop=100)


@app.get("/izohlar")
def izohlar(limit: Annotated[int, Depends(kichik)]):
    return {"limit": limit}


@app.get("/hisobot")
def hisobot(limit: Annotated[int, Depends(katta)]):
    return {"limit": limit}''',
                "http": [("GET", "/izohlar?limit=50"), ("GET", "/hisobot?limit=50")],
                "out": '''→ GET /izohlar?limit=50
← 400
{"detail": "limit 10 dan oshmasin"}

→ GET /hisobot?limit=50
← 200
{"limit": 50}''',
                "lines": [(9, "`__init__` — sozlash: obyekt bir marta, ilova yuklanganda yaratiladi. Uning parametrlari so'rovdan **o'qilmaydi**."),
                          (12, "`__call__` — har so'rovda chaqiriladi. FastAPI so'rovdan aynan shu metodning parametrlarini (`limit`) o'qiydi."),
                          (18, "Ikki xil sozlangan obyekt — bitta klassdan. Bu yerda `Depends` ga klass emas, **obyekt** beriladi."),
                          (23, "`/izohlar` uchun chegara 10, `/hisobot` uchun 100 — bir xil `limit=50` turlicha natija beradi.")],
            }),
            ("p", "Bu usul FastAPI'ning o'zida keng ishlatiladi: xavfsizlik vositalari (36-mavzudagi `OAuth2PasswordBearer(tokenUrl=\"token\")`) aynan shunday sozlanadigan obyektlar."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Bog'liqlik turi", "So'rovdan o'qiladigan parametrlar", "Natija"],
                ["Funksiya `f`", "`f` ning parametrlari", "`f` qaytargan qiymat"],
                ["Klass `K`", "`K.__init__` parametrlari", "Yangi `K` obyekti"],
                ["Obyekt `k` (`__call__` li)", "`k.__call__` parametrlari", "`__call__` qaytargan qiymat"],
            ]),
            ("summary", [
                "Obyektni bog'liqlik qilish: `__init__` — sozlash (bir marta), `__call__` — har so'rovda.",
                "Bitta klassdan turli sozlangan bog'liqliklar yasash mumkin.",
                "Keyingi mavzu: bog'liqliklarning bir-biriga tayanishi (ichma-ich bog'liqliklar).",
            ]),
        ],
        "exercises": [
            ("Obyektni funksiya kabi chaqirish uchun klassda qaysi metod bo'lishi kerak?", ["__call__"]),
            ("`Depends(kichik)` da `kichik` obyekti uchun so'rovdan qaysi metodning parametrlari o'qiladi?", ["__call__"]),
        ],
        "quiz": [
            ("`Depends(obyekt)` da `__init__` parametrlari so'rovdan o'qiladimi?", ["Yo'q, faqat `__call__` niki", "Ha", "Ikkalasi ham", "Hech biri"], "__init__ allaqachon chaqirilgan."),
            ("Sozlanadigan bog'liqlik foydasi?", ["Bitta klassdan turli sozlamali bog'liqliklar", "Tezlik", "Xotira tejash", "Majburiy"], "LimitTekshir(10), LimitTekshir(100)."),
            ("`kichik = LimitTekshir(10)` qachon bajariladi?", ["Ilova yuklanganda, bir marta", "Har so'rovda", "Hech qachon", "Javobdan keyin"], "Modul darajasida."),
            ("FastAPI'dagi qaysi vosita shu usulda yasalgan?", ["OAuth2PasswordBearer", "FastAPI()", "BaseModel", "TestClient"], "36-mavzu."),
            ("`Depends(Sahifa)` va `Depends(kichik)` farqi?", ["Klass har so'rovda yangi obyekt yaratadi, obyektning esa `__call__` i chaqiriladi", "Farqi yo'q", "Ikkinchisi xato", "Birinchisi xato"], "Klass va obyekt."),
        ],
    },
]

HOMEWORK = [
    "1) `Saralash` klass bog'liqligini yozing: `tartib: Literal[\"nom\", \"narx\"] = \"nom\"`, `teskari: bool = False` va `qollash(royxat)` metodi. Uni kitoblar ro'yxatida ishlating.",
    "2) `RolTekshir(\"admin\")` va `RolTekshir(\"ustoz\")` sozlanadigan bog'liqligini yozing: `X-Rol` header'i mos kelmasa 403 qaytarsin.",
]

EXTRA = [
    ("Klass bog'liqlikda o'qiladigan parametrlar?", ["`__init__` niki", "`__call__` niki", "Atributlar", "Hech biri"], "Konstruktor."),
    ("Obyekt bog'liqlikda o'qiladigan parametrlar?", ["`__call__` niki", "`__init__` niki", "Atributlar", "Hech biri"], "Chaqiruv."),
    ("`Annotated[K, Depends()]`?", ["Qisqartma: tur K bog'liqlik bo'ladi", "Xato", "Bo'sh bog'liqlik", "None"], "Faqat klass."),
    ("Klass bog'liqlik nima qaytaradi?", ["Klass obyektini", "Lug'at", "None", "Klassning o'zini"], "Yangi obyekt."),
    ("Callable nima?", ["Chaqirib bo'ladigan obyekt", "Faqat funksiya", "Modul", "Matn"], "Funksiya, klass, __call__ li obyekt."),
]
