"""94-mavzu: Retseptlar (FastAPI hujjati: How To - Recipes, General).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (How To — Recipes, General — How To - Recipes). Misol OpenAPI sxemasini haqiqatan o'qiydi.
"""

STYLE = 2

TOPIC = {
    "id": 94,
    "group": "16-qism: Retseptlar (How-To)",
    "title": "Retseptlar: umumiy xarita",
    "emoji": "📖",
    "description": "How-To bo'limi qanday o'qiladi, \"menga ... kerak\" savollari qaysi mavzuda va o'z API'ngizning kamchiliklarini topadigan kichik tekshiruvchi.",
}

LESSONS = [
    {
        "id": "94.1",
        "title": "\"Menga ... kerak\" xaritasi va API tekshiruvchisi",
        "body": [
            ("life", "Oshxona kitobi ikki xil bo'ladi: darslik — boshidan oxirigacha o'qiladi; retseptlar to'plami — faqat kerakli sahifa ochiladi. 94–104-mavzular — ikkinchisi."),
            ("p", "Bu bo'limdagi mavzular bir-biridan mustaqil. Avval bu yerga kelgan odatiy savollarga javob qaysi mavzuda ekanini ko'ring:"),
            ("table", [
                ["Menga ... kerak", "Mavzu"],
                ["Javobda ortiqcha (maxfiy) maydon chiqmasin", "19, 20 — javob modeli"],
                ["Javob tezroq bo'lsin", "19, 57 — return turi (Pydantic to'g'ridan-to'g'ri JSON yasaydi)"],
                ["`/docs` da guruhlash, tavsif, eskirgan belgisi", "27"],
                ["API nomi, versiyasi, hujjat manzillari", "47"],
                ["Hujjatni sozlamaga qarab o'chirish", "98"],
                ["Hujjat sxemasini o'zgartirish", "99, 100"],
                ["Hujjat sahifasi internetsiz ishlasin yoki boshqacha ko'rinsin", "101, 102"],
                ["So'rov tanasini o'qishdan oldin o'zgartirish", "97"],
                ["Eski Pydantic v1 kodi", "95"],
                ["GraphQL", "96"],
                ["Bazani testlash", "76, 103"],
                ["Token yo'q bo'lsa 403 kutadigan eski mijozlar", "104"],
            ]),
            ("h3", "Retsept: API'ngizni o'zi tekshiradigan skript"),
            ("p", "Katta loyihada kimdir javob modelisiz endpoint qo'shib yuborsa, uni qo'lda topish qiyin. `openapi.json` — tayyor ma'lumot, uni o'qib kamchiliklarni topamiz:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Kitob(BaseModel):
    nom: str


@app.get("/kitoblar", tags=["kitoblar"])
def kitoblar() -> list[Kitob]:
    """Barcha kitoblar."""
    return []


@app.get("/foydalanuvchi")
def foydalanuvchi():
    return {"login": "aziz", "parol_xesh": "..."}


@app.delete("/kitoblar/{kid}", tags=["kitoblar"], status_code=204)
def ochir(kid: int) -> None:
    """Kitobni o'chirish."""


def kamchiliklar(sxema: dict) -> list[str]:
    natija = []
    for yol, metodlar in sxema["paths"].items():
        for metod, op in metodlar.items():
            joy = f"{metod.upper()} {yol}"
            if not op.get("tags"):
                natija.append(f"{joy}: teg yo'q")
            if not op.get("description"):
                natija.append(f"{joy}: tavsif yo'q")
            ok = next((j for kod, j in op["responses"].items() if kod.startswith("2")), {})
            for tur in ok.get("content", {}).values():
                if not tur.get("schema"):
                    natija.append(f"{joy}: javob modeli yo'q — ortiqcha maydon chiqishi mumkin!")
    return natija


for k in kamchiliklar(app.openapi()):
    print("-", k)''',
                "out": '''- GET /foydalanuvchi: teg yo'q
- GET /foydalanuvchi: tavsif yo'q
- GET /foydalanuvchi: javob modeli yo'q — ortiqcha maydon chiqishi mumkin!''',
                "lines": [(17, "Return turi ham, `response_model` ham yo'q — `parol_xesh` javobga chiqib ketadi."),
                          (36, "Muvaffaqiyatli (2xx) javobni olamiz. 204 javobda `content` yo'q — u tekshiruvdan toza o'tadi."),
                          (38, "Javob turi noma'lum bo'lsa, FastAPI bo'sh sxema (`{}`) yozadi — shu belgi orqali topamiz."),
                          (43, "`app.openapi()` — sxemani so'rovsiz, to'g'ridan-to'g'ri olish.")],
            }),
            ("tip", "Bu funksiyani testga aylantiring: `assert kamchiliklar(app.openapi()) == []`. Endi javob modelisiz endpoint testdan o'tmaydi."),
            ("summary", [
                "94–104 — mustaqil retseptlar, keragini o'qing.",
                "`app.openapi()` — API haqida to'liq ma'lumot, undan tekshiruvlar yozish mumkin.",
                "Javob modelisiz endpoint — ma'lumot sizishi xavfi.",
                "Keyingi mavzu: Pydantic v1 dan v2 ga o'tish.",
            ]),
        ],
        "exercises": [
            ("OpenAPI sxemasini so'rovsiz oladigan ilova metodi? (`app....()`)", ["openapi", "app.openapi", "app.openapi()"]),
            ("Javob modeli yo'q endpoint'ning sxemasi qanday yoziladi? (bo'sh lug'at)", ["{}"]),
        ],
        "quiz": [
            ("How-To bo'limi qanday o'qiladi?", ["Keragi ochiladi, mustaqil", "Boshidan oxirigacha", "Faqat oxiri", "Yoddan"], "Retseptlar."),
            ("Javob modelisiz endpoint xavfi?", ["Maxfiy maydon chiqib ketadi", "Sekin yuklanadi", "Ishlamaydi", "Xavf yo'q"], "Filtr yo'q."),
            ("`app.openapi()` nima qaytaradi?", ["Sxema lug'atini", "HTML sahifa", "JSON matn", "None"], "dict."),
            ("204 javobda `content`?", ["Yo'q", "JSON", "HTML", "Majburiy"], "Tana yo'q."),
            ("Tekshiruvchini qayerda ishlatish foydali?", ["Testlarda", "Har so'rovda", "Frontendda", "Bazada"], "assert == []."),
        ],
    },
]

HOMEWORK = [
    "1) Tekshiruvchini o'z ilovangizga qo'llang va barcha kamchiliklarni tuzating, keyin testga aylantiring.",
    "2) Unga yangi qoida qo'shing: path'da `{...}` bor endpoint'da 404 javobi hujjatlangan bo'lsin (58-mavzu).",
]

EXTRA = [
    ("Sxemani olish?", ["app.openapi()", "app.schema", "app.docs()", "app.json"], "So'rovsiz."),
    ("Hujjatni sozlamadan o'chirish mavzusi?", ["98", "27", "10", "65"], "Conditional OpenAPI."),
    ("GraphQL mavzusi?", ["96", "57", "44", "12"], "Strawberry."),
    ("Maxfiy maydonni yashirish?", ["Javob modeli", "CORS", "Cookie", "GZip"], "19-mavzu."),
    ("Bazani testlash?", ["76, 103", "41", "27", "90"], "Override."),
]
