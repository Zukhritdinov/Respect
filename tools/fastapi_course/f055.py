"""55-mavzu: Qo'shimcha status kodlar (FastAPI hujjati: Additional Status Codes).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Additional Status Codes). Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 55,
    "group": "10-qism: Ilg'or qo'llanma — javoblar",
    "title": "Qo'shimcha status kodlar",
    "emoji": "🔢",
    "description": "Bitta endpoint'dan holatga qarab 200 yoki 201 qaytarish (upsert): JSONResponse bilan to'g'ridan-to'g'ri javob, uning narxi — tekshiruv va hujjat yo'qligi, va Response parametri bilan muqobil yo'l.",
}

LESSONS = [
    # ------------------------------------------------------------------ 55.1
    {
        "id": "55.1",
        "title": "Upsert: 200 yoki 201 — JSONResponse bilan",
        "body": [
            ("p", "`status_code=201` dekoratorda bitta kodni belgilaydi. Lekin ba'zi endpoint'lar holatga qarab turli kod qaytarishi kerak. Klassik misol — **upsert** (\"update or insert\"): "
                  "`PUT /kitoblar/{id}` yozuv bor bo'lsa uni yangilaydi (200), yo'q bo'lsa yaratadi (201). Buning bir yo'li — `JSONResponse` ni o'zimiz qaytarish:"),
            ("code", {
                "code": '''from fastapi import FastAPI, status
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI()
BAZA = {"k1": {"nom": "Sarob", "narx": 70000}}


class Kitob(BaseModel):
    nom: str
    narx: int


@app.put("/kitoblar/{kid}")
def upsert(kid: str, kitob: Kitob):
    yangi = kid not in BAZA
    BAZA[kid] = kitob.model_dump()
    if yangi:
        return JSONResponse(status_code=status.HTTP_201_CREATED, content={"id": kid, **BAZA[kid]})
    return {"id": kid, **BAZA[kid]}''',
                "http": [("PUT", "/kitoblar/k1", {"json": {"nom": "Sarob", "narx": 75000}}),
                         ("PUT", "/kitoblar/k2", {"json": {"nom": "Ufq", "narx": 55000}})],
                "out": '''→ PUT /kitoblar/k1
  body: {"nom": "Sarob", "narx": 75000}
← 200
{"id": "k1", "nom": "Sarob", "narx": 75000}

→ PUT /kitoblar/k2
  body: {"nom": "Ufq", "narx": 55000}
← 201
{"id": "k2", "nom": "Ufq", "narx": 55000}''',
                "lines": [(16, "Yozuv oldin bor edimi — saqlashdan **oldin** tekshiramiz."),
                          (19, "`JSONResponse(status_code=..., content=...)` — javobni o'zimiz yasaymiz: FastAPI uni o'zgartirmasdan yuboradi."),
                          (20, "Oddiy `return` — standart status (200).")],
            }),
            ("p", "Ishlaydi. Lekin `JSONResponse` ni qo'lda qaytarishning **narxi** bor: FastAPI bu javobga tegmaydi. `response_model` filtri va tekshiruvi ishlamaydi, "
                  "`content` JSON'ga mos bo'lishi kerak (`datetime` bo'lsa — 28-mavzudagi `jsonable_encoder`), va qo'shimcha 201 javobi hujjatda (`/docs`) ko'rinmaydi:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()


class Ommaviy(BaseModel):
    nom: str


@app.put("/x", response_model=Ommaviy)
def x(yangi: bool = False):
    malumot = {"nom": "Sarob", "maxfiy": "tannarx=42000"}
    if yangi:
        return JSONResponse(status_code=201, content=malumot)
    return malumot


mijoz = TestClient(app)
print(mijoz.put("/x").json())
print(mijoz.put("/x?yangi=true").json())
print(list(mijoz.get("/openapi.json").json()["paths"]["/x"]["put"]["responses"]))''',
                "out": '''{'nom': 'Sarob'}
{'nom': 'Sarob', 'maxfiy': 'tannarx=42000'}
['200', '422']''',
                "lines": [(13, "`response_model=Ommaviy` — javobda faqat `nom` bo'lishi kerak."),
                          (17, "`JSONResponse` filtrdan o'tmaydi — `maxfiy` maydoni mijozga chiqib ketdi!"),
                          (24, "Hujjatda faqat 200 va 422 — qo'lda qaytarilgan 201 haqida hech narsa yo'q.")],
            }),
            ("warn", "Qo'lda `JSONResponse` qaytarganda maxfiy maydonlarni o'zingiz olib tashlang (masalan, `Ommaviy.model_validate(malumot).model_dump()`), qo'shimcha javobni esa hujjatga `responses={201: ...}` bilan yozing (58-mavzu)."),
            ("h3", "Muqobil: Response parametri"),
            ("p", "Faqat status kodni o'zgartirish kerak bo'lsa, toza yo'l bor: endpoint `Response` parametrini olib, `response.status_code` ni o'zgartiradi. Bunda `response_model` filtri saqlanadi:"),
            ("code", {
                "code": '''from fastapi import FastAPI, Response, status
from pydantic import BaseModel

app = FastAPI()
BAZA = {}


class Kitob(BaseModel):
    nom: str


@app.put("/kitoblar/{kid}", response_model=Kitob)
def upsert(kid: str, kitob: Kitob, response: Response):
    if kid not in BAZA:
        response.status_code = status.HTTP_201_CREATED
    BAZA[kid] = {"nom": kitob.nom, "maxfiy": "ichki"}
    return BAZA[kid]''',
                "http": [("PUT", "/kitoblar/k1", {"json": {"nom": "Sarob"}}), ("PUT", "/kitoblar/k1", {"json": {"nom": "Sarob 2"}})],
                "out": '''→ PUT /kitoblar/k1
  body: {"nom": "Sarob"}
← 201
{"nom": "Sarob"}

→ PUT /kitoblar/k1
  body: {"nom": "Sarob 2"}
← 200
{"nom": "Sarob 2"}''',
                "lines": [(13, "`response: Response` — FastAPI vaqtinchalik javob obyektini beradi; unga status, header, cookie qo'yish mumkin (59–61-mavzular)."),
                          (15, "Faqat status o'zgaradi; qaytarilgan qiymat odatdagidek `response_model` orqali o'tadi — `maxfiy` chiqmaydi.")],
            }),
            ("summary", [
                "Turli status kod: `return JSONResponse(status_code=..., content=...)` — lekin filtr, tekshiruv va hujjat yo'q.",
                "Afzal yo'l: `response: Response` parametri va `response.status_code = ...` — `response_model` saqlanadi.",
                "Qo'shimcha javoblarni hujjatga `responses={...}` bilan yozing (58).",
                "Keyingi mavzu: `Response` ni to'g'ridan-to'g'ri qaytarish (XML va boshqalar).",
            ]),
        ],
        "exercises": [
            ("Status kodni endpoint ichida o'zgartirish uchun parametr turi?", ["Response"]),
            ("Yangi yozuv yaratilganda qaytariladigan status kod?", ["201"]),
        ],
        "quiz": [
            ("Upsert nima?", ["Bor bo'lsa yangilash, yo'q bo'lsa yaratish", "Faqat o'chirish", "Faqat o'qish", "Nusxalash"], "update + insert."),
            ("`JSONResponse` qaytarilsa response_model?", ["Qo'llanmaydi — filtr yo'q", "Qo'llanadi", "Xato", "Faqat 200 da"], "Javobga tegilmaydi."),
            ("Qo'lda 201 hujjatda ko'rinadimi?", ["Yo'q, responses bilan yozish kerak", "Ha, avtomatik", "Faqat ReDoc'da", "Faqat deprecated bo'lsa"], "58-mavzu."),
            ("`response.status_code = 201` dan keyin response_model?", ["Ishlaydi", "Ishlamaydi", "Xato", "Faqat 200 da"], "Toza yo'l."),
            ("`JSONResponse` content'ida datetime?", ["jsonable_encoder bilan aylantirish kerak", "Avtomatik", "Mumkin emas", "str() yetarli har doim"], "28-mavzu."),
        ],
    },
]

HOMEWORK = [
    "1) `PUT /talabalar/{id}` upsert'ini `Response` parametri bilan yozing (yangi — 201, mavjud — 200) va ikkala holatni testlang.",
    "2) Xuddi shu endpoint'ga `responses={201: {\"description\": \"Yangi talaba yaratildi\"}}` qo'shib, `/docs` da ikkala javob ko'rinishini tekshiring.",
]

EXTRA = [
    ("Upsert'da yangi yozuv?", ["201", "200", "204", "409"], "Created."),
    ("Upsert'da mavjud yozuv?", ["200", "201", "404", "409"], "OK."),
    ("JSONResponse qaytarilsa?", ["Filtr va tekshiruv yo'q", "Hammasi ishlaydi", "Xato", "422"], "To'g'ridan-to'g'ri."),
    ("Status kodni dinamik o'zgartirish?", ["response.status_code", "return 201", "raise 201", "status=201"], "Response parametri."),
    ("Qo'shimcha javob hujjati?", ["responses={...}", "extra=...", "codes=...", "Avtomatik"], "58-mavzu."),
]
