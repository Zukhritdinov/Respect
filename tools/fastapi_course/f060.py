"""60-mavzu: Javobga header qo'shish (FastAPI hujjati: Response Headers).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Response Headers; Tutorial — CORS: expose_headers). Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 60,
    "group": "10-qism: Ilg'or qo'llanma — javoblar",
    "title": "Javobga header qo'shish",
    "emoji": "🏷️",
    "description": "Response parametri orqali header qo'shish, bog'liqlikdan header qo'yish, to'g'ridan-to'g'ri javobda headers=, maxsus X- header'lar va brauzer JavaScript'i ularni ko'rishi uchun CORS expose_headers.",
}

LESSONS = [
    # ------------------------------------------------------------------ 60.1
    {
        "id": "60.1",
        "title": "response.headers, bog'liqlikdan header va expose_headers",
        "body": [
            ("p", "Cookie'dagi kabi, header'lar ham `Response` parametri orqali qo'shiladi: `response.headers[\"Nom\"] = \"qiymat\"`. Sahifalashda jami yozuvlar soni, so'rovlar chegarasi, "
                  "keshlash qoidasi — bularning hammasi header'larda yuboriladi. `Response` parametrini **bog'liqlik** ham olishi mumkin — shunda header bir joyda qo'shiladi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI, Response
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://respect.uz"],
    expose_headers=["X-Jami-Soni", "X-Chegara-Qoldi"],
)

KITOBLAR = [f"Kitob {i}" for i in range(1, 8)]


def chegara(response: Response):
    response.headers["X-Chegara-Qoldi"] = "59"


@app.get("/kitoblar", dependencies=[Depends(chegara)])
def kitoblar(response: Response, skip: int = 0, limit: int = 3):
    response.headers["X-Jami-Soni"] = str(len(KITOBLAR))
    response.headers["Cache-Control"] = "public, max-age=60"
    return KITOBLAR[skip : skip + limit]''',
                "http": [("GET", "/kitoblar", {"headers": {"Origin": "https://respect.uz"},
                                               "show_headers": ["x-jami-soni", "x-chegara-qoldi", "cache-control", "access-control-expose-headers"]})],
                "out": '''→ GET /kitoblar
  Origin: https://respect.uz
← 200
  x-jami-soni: 7
  x-chegara-qoldi: 59
  cache-control: public, max-age=60
  access-control-expose-headers: X-Jami-Soni, X-Chegara-Qoldi
["Kitob 1", "Kitob 2", "Kitob 3"]''',
                "lines": [(10, "`expose_headers` — brauzerdagi JavaScript qaysi maxsus header'larni o'qiy olishini belgilaydi. Usiz boshqa origin'dagi `fetch` faqat oddiy header'larni (`Content-Type` va h.k.) ko'radi."),
                          (16, "Bog'liqlik ham `Response` oladi — FastAPI endpoint va bog'liqliklarga **bitta** vaqtinchalik javobni beradi."),
                          (22, "Header qiymati doim **matn** — sonni `str()` bilan aylantiring."),
                          (23, "`Cache-Control` — brauzer va proksilarga javobni 60 soniya keshlashga ruxsat. Ommaviy, tez-tez o'zgarmaydigan ro'yxatlar uchun.")],
            }),
            ("p", "To'g'ridan-to'g'ri qaytarilgan javobda (56–57) header'lar `headers=` argumenti bilan beriladi: `JSONResponse(content=..., headers={\"X-Manba\": \"kesh\"})`. "
                  "Xuddi cookie'dagidek, bunday holda `Response` parametriga qo'yilgan header'lar yo'qoladi."),
            ("tip", "Maxsus header nomlarida `X-` prefiksi an'anaviy, lekin standart buni endi talab qilmaydi. Muhimi — nom tushunarli va loyiha bo'yicha bir xil bo'lsin. Header nomlari katta-kichik harfga sezgir emas."),
            ("summary", [
                "`response.headers[\"Nom\"] = \"qiymat\"` — endpoint yoki bog'liqlikda.",
                "Qiymat doim matn.",
                "To'g'ridan-to'g'ri javobda — `headers={...}` argumenti.",
                "Boshqa origin'dagi JavaScript ko'rishi uchun — `CORSMiddleware(expose_headers=[...])`.",
                "Keyingi mavzu: status kodni endpoint ichida o'zgartirish.",
            ]),
        ],
        "exercises": [
            ("Brauzer JavaScript'iga maxsus header'larni ko'rsatish uchun `CORSMiddleware` parametri?", ["expose_headers"]),
            ("Header qiymati qaysi turda bo'lishi kerak? (int/str)", ["str", "matn"]),
        ],
        "quiz": [
            ("Bog'liqlik `Response` olishi mumkinmi?", ["Ha — endpoint bilan bir xil obyekt", "Yo'q", "Faqat async", "Faqat klass"], "Umumiy javob."),
            ("`expose_headers` siz boshqa origin JavaScript'i X-Jami-Soni ni?", ["Ko'rmaydi", "Ko'radi", "Xato", "Faqat GET da"], "CORS."),
            ("`response.headers[\"X\"] = 5`?", ["Matn kerak — str(5)", "Ishlaydi", "Avtomatik aylanadi", "422"], "Matn."),
            ("Header nomlari katta-kichik harfga sezgirmi?", ["Yo'q", "Ha", "Faqat X- lar", "Faqat HTTP/2 da"], "Case-insensitive."),
            ("JSONResponse qaytarilsa header?", ["headers= argumenti bilan", "Response parametri bilan", "Mumkin emas", "Faqat middleware"], "O'sha obyektga."),
        ],
    },
]

HOMEWORK = [
    "1) Sahifalash endpoint'iga `X-Jami-Soni` va `Link` (keyingi sahifa manzili) header'larini qo'shing; frontend uchun `expose_headers` ni sozlang.",
    "2) Barcha javoblarga `X-Ilova-Versiya` header'ini qo'shing — avval global bog'liqlik, keyin middleware bilan; farqini yozing.",
]

EXTRA = [
    ("Header qo'shish?", ["response.headers[\"X\"] = \"...\"", "response.add(\"X\")", "return header", "Header()"], "Response parametri."),
    ("JS'ga ko'rsatish?", ["expose_headers", "allow_headers", "show_headers", "public_headers"], "CORS."),
    ("Header qiymati?", ["Matn", "Son", "Lug'at", "Istalgan"], "str."),
    ("Keshlash header'i?", ["Cache-Control", "X-Cache", "Expires-In", "Keep"], "max-age."),
    ("To'g'ridan-to'g'ri javobda header?", ["headers= argumenti", "Response parametri", "Mumkin emas", "Faqat cookie"], "JSONResponse(headers=...)."),
]
