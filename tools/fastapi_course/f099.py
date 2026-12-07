"""99-mavzu: OpenAPI sxemasini kengaytirish (FastAPI hujjati: Extending OpenAPI).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (How To — Extending OpenAPI). Barcha misollar ishga tushirib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 99,
    "group": "16-qism: Retseptlar (How-To)",
    "title": "OpenAPI sxemasini kengaytirish",
    "emoji": "📝",
    "description": "app.openapi() qanday ishlaydi va keshlanadi, uni o'z funksiyangiz bilan almashtirish (x-logo, servers, umumiy xatolar) va sxemani faylga saqlab, o'zgarishini testda ushlash.",
}

LESSONS = [
    {
        "id": "99.1",
        "title": "app.openapi ni almashtirish",
        "body": [
            ("p", "`/openapi.json` so'ralganda FastAPI `app.openapi()` ni chaqiradi: birinchi marta sxemani yasaydi, `app.openapi_schema` da saqlaydi va keyin o'shani qaytaraveradi. "
                  "Sxemaga FastAPI parametrlarida yo'q narsa qo'shish kerak bo'lsa — logotip, qo'shimcha server, hamma endpoint uchun umumiy 401 — shu metodni almashtiramiz:"),
            ("code", {
                "code": '''from fastapi import APIRouter, FastAPI
from fastapi.openapi.utils import get_openapi
from fastapi.testclient import TestClient

app = FastAPI(title="Respect School API", version="2.5.0")
router = APIRouter(prefix="/kurslar")
yasaldi = []


@router.get("/")
def kurslar():
    return []


@app.get("/men")
def men():
    return {}


app.include_router(router)


def oz_sxemam():
    if app.openapi_schema:
        return app.openapi_schema
    yasaldi.append(1)
    sxema = get_openapi(title=app.title, version=app.version, routes=app.routes)
    sxema["info"]["x-logo"] = {"url": "/static/logo.png"}
    sxema["servers"] = [{"url": "https://api.respect.uz", "description": "Asosiy"}, {"url": "http://localhost:8000", "description": "Mahalliy"}]
    for metodlar in sxema["paths"].values():
        for op in metodlar.values():
            op["responses"].setdefault("401", {"description": "Token kerak"})
    app.openapi_schema = sxema
    return sxema


app.openapi = oz_sxemam

mijoz = TestClient(app)
for _ in range(3):
    s = mijoz.get("/openapi.json").json()
print(s["info"])
print([x["url"] for x in s["servers"]])
print({yol: sorted(m["get"]["responses"]) for yol, m in s["paths"].items()})
print("sxema necha marta yasaldi:", len(yasaldi))''',
                "out": '''{'title': 'Respect School API', 'version': '2.5.0', 'x-logo': {'url': '/static/logo.png'}}
['https://api.respect.uz', 'http://localhost:8000']
{'/men': ['200', '401'], '/kurslar/': ['200', '401']}
sxema necha marta yasaldi: 1''',
                "lines": [(24, "Kesh: tayyor bo'lsa — darhol qaytaramiz. Bu qator bo'lmasa, har `/openapi.json` so'rovida sxema qayta yasaladi."),
                          (27, "`get_openapi` — sxemani yasaydigan funksiya. `routes=app.routes` ulangan routerlarni ham oladi."),
                          (28, "`x-` bilan boshlanadigan maydonlar — kengaytmalar (54.2). `x-logo` ni ReDoc tushunadi."),
                          (32, "Barcha endpoint'larga umumiy javob. `setdefault` — endpoint o'zi 401 yozgan bo'lsa, ustidan yozmaydi."),
                          (37, "Metodni o'z funksiyamiz bilan almashtiramiz (qavssiz).")],
            }),
            ("warn", "Kesh tufayli sxema **birinchi so'rovda** muzlaydi. Undan keyin qo'shilgan endpoint hujjatda ko'rinmaydi. Dinamik endpoint qo'shsangiz, `app.openapi_schema = None` qilib keshni tozalang."),
            ("tip", "Ko'p narsa uchun metodni almashtirish shart emas: nom, versiya, aloqa — 47-mavzu; umumiy javoblar — `APIRouter(responses=...)` (58); bitta endpoint — `openapi_extra` (54.2)."),
            ("h3", "Sxema o'zgarishini ushlash"),
            ("p", "Frontend va mobil jamoalar sxemaga tayanadi (81-mavzu). Kimdir bilmasdan maydonni o'chirsa, buni **testda** ushlash mumkin: kelishilgan sxema faylda saqlanadi va solishtiriladi:"),
            ("code", {
                "code": '''import json
from pathlib import Path

from fastapi import FastAPI
from pydantic import BaseModel


def ilova(maydonlar: dict) -> FastAPI:
    app = FastAPI()
    Kitob = type("Kitob", (BaseModel,), {"__annotations__": maydonlar, "__module__": __name__})

    @app.get("/kitob")
    def kitob() -> Kitob:
        raise NotImplementedError

    return app


def maydonlar(sxema: dict) -> set[str]:
    return {f"{model}.{m}" for model, d in sxema["components"]["schemas"].items() for m in d["properties"]}


fayl = Path("openapi.json")
fayl.write_text(json.dumps(ilova({"nom": str, "narx": int}).openapi(), sort_keys=True, indent=1), encoding="utf8")

kelishilgan = maydonlar(json.loads(fayl.read_text(encoding="utf8")))
hozirgi = maydonlar(ilova({"nom": str, "muallif": str}).openapi())
print("yo'qolgan:", sorted(kelishilgan - hozirgi))
print("qo'shilgan:", sorted(hozirgi - kelishilgan))''',
                "out": '''yo'qolgan: ['Kitob.narx']
qo'shilgan: ['Kitob.muallif']''',
                "lines": [(24, "`sort_keys` — fayl git'da barqaror ko'rinsin. Bu faylni repozitoriyga qo'shing."),
                          (28, "Yo'qolgan maydon — mijozlarni **buzadi**: testda `assert not (kelishilgan - hozirgi)`."),
                          (29, "Qo'shilgan maydon odatda xavfsiz.")],
            }),
            ("summary", [
                "`app.openapi = funksiya` — sxemani almashtirish; ichida `get_openapi(...)` va kesh.",
                "Kesh birinchi so'rovda muzlaydi; tozalash — `app.openapi_schema = None`.",
                "Sxemani faylda saqlab, testda solishtirish — buzuvchi o'zgarishlarni ushlaydi.",
                "Keyingi mavzu: kirish va chiqish sxemalari.",
            ]),
        ],
        "exercises": [
            ("Sxema keshlanadigan ilova atributi? (`app....`)", ["openapi_schema", "app.openapi_schema"]),
            ("Sxemani yasaydigan funksiya (`fastapi.openapi.utils` dan)?", ["get_openapi"]),
            ("OpenAPI kengaytma maydonlari qanday boshlanadi?", ["x-"]),
        ],
        "quiz": [
            ("`app.openapi()` ikkinchi chaqiruvda?", ["Keshdan qaytaradi", "Qayta yasaydi", "Xato", "None"], "openapi_schema."),
            ("Kesh sababli keyin qo'shilgan endpoint?", ["Hujjatda ko'rinmasligi mumkin", "Ko'rinadi", "Ishlamaydi", "Xato"], "Muzlagan."),
            ("Keshni tozalash?", ["app.openapi_schema = None", "app.clear()", "del app", "restart majburiy"], "Qayta yasaladi."),
            ("Mijozlarni buzadigan o'zgarish?", ["Maydon o'chirish", "Maydon qo'shish", "Tavsif o'zgarishi", "Teg"], "Yo'qolgan."),
            ("`routes=app.routes` ulangan routerlarni oladimi?", ["Ha", "Yo'q", "Faqat GET", "Faqat birinchisini"], "Hammasi."),
        ],
    },
]

HOMEWORK = [
    "1) Sxemaga `x-rate-limit` kengaytmasini har endpoint uchun qo'shing (qiymatni endpoint tegiga qarab tanlang).",
    "2) Loyihangizda `openapi.json` ni saqlab, \"yo'qolgan maydon yo'q\" testini yozing.",
]

EXTRA = [
    ("Almashtirish?", ["app.openapi = f", "app.openapi(f)", "@app.openapi", "FastAPI(openapi=f)"], "Qavssiz."),
    ("Kesh?", ["app.openapi_schema", "app.cache", "lru_cache", "Redis"], "Atribut."),
    ("Sxema yasash?", ["get_openapi", "make_schema", "build_docs", "openapi()"], "utils."),
    ("Logotip?", ["x-logo", "logo", "image", "icon"], "ReDoc."),
    ("Buzuvchi o'zgarishni ushlash?", ["Sxemani solishtiruvchi test", "Log", "CORS", "Docker"], "openapi.json."),
]
