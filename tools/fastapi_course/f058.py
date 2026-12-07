"""58-mavzu: Hujjatda qo'shimcha javoblar (FastAPI hujjati: Additional Responses in OpenAPI).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Additional Responses in OpenAPI). Barcha misollar OpenAPI sxemasini haqiqatan o'qib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 58,
    "group": "10-qism: Ilg'or qo'llanma — javoblar",
    "title": "Hujjatda qo'shimcha javoblar",
    "emoji": "📑",
    "description": "responses= parametri bilan 404, 403 va boshqa javoblarni modeli va tavsifi bilan hujjatlash, bitta endpoint'dan JSON va rasm (image/png) javoblari, umumiy javoblarni lug'atlar orqali qayta ishlatish.",
}

LESSONS = [
    # ------------------------------------------------------------------ 58.1
    {
        "id": "58.1",
        "title": "responses=: 404, 403 va rasm javoblarini hujjatlash",
        "body": [
            ("p", "FastAPI hujjatga avtomatik ikkita javob yozadi: muvaffaqiyatli (200) va tekshiruv xatosi (422). Lekin endpoint 404 yoki 403 ham qaytarishi mumkin — "
                  "frontend dasturchi buni hujjatdan bilishi kerak. `responses=` parametri qo'shimcha javoblarni **model** va **tavsif** bilan hujjatga yozadi:"),
            ("code", {
                "code": '''import json

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()


class Xabar(BaseModel):
    detail: str


class Kitob(BaseModel):
    id: int
    nom: str


UMUMIY = {
    403: {"model": Xabar, "description": "Ruxsat yo'q"},
    404: {"model": Xabar, "description": "Kitob topilmadi"},
}


@app.get(
    "/kitoblar/{kid}",
    response_model=Kitob,
    responses={**UMUMIY, 200: {"content": {"image/png": {}}, "description": "Kitob ma'lumoti yoki muqovasi (?muqova=1)"}},
)
def kitob(kid: int, muqova: bool = False):
    if kid != 1:
        raise HTTPException(status_code=404, detail="Kitob topilmadi")
    if muqova:
        return FileResponse("muqova.png", media_type="image/png")
    return {"id": 1, "nom": "Sarob"}


javoblar = TestClient(app).get("/openapi.json").json()["paths"]["/kitoblar/{kid}"]["get"]["responses"]
for kod in sorted(javoblar):
    print(kod, "|", javoblar[kod]["description"], "|", list(javoblar[kod].get("content", {})))
print(json.dumps(javoblar["404"]["content"]["application/json"]["schema"]))''',
                "out": '''200 | Kitob ma'lumoti yoki muqovasi (?muqova=1) | ['application/json', 'image/png']
403 | Ruxsat yo'q | ['application/json']
404 | Kitob topilmadi | ['application/json']
422 | Validation Error | ['application/json']
{"$ref": "#/components/schemas/Xabar"}''',
                "lines": [(11, "Xato javobining modeli — `HTTPException` qaytaradigan `{\"detail\": \"...\"}` shakliga mos."),
                          (20, "Umumiy javoblar lug'ati: kod → `model` va `description`. Uni ko'p endpoint'da qayta ishlatish mumkin."),
                          (29, "`{**UMUMIY, 200: ...}` — umumiy lug'atni ochib, endpoint'ga xos javobni qo'shamiz. 200 uchun qo'shimcha `image/png` turi — `response_model` dagi JSON sxemasi saqlanib qoladi."),
                          (35, "Haqiqatan rasm qaytarish — `FileResponse` (53-mavzu). Hujjatdagi `image/png` aynan shu holatni tasvirlaydi."),
                          (41, "Hujjatda endi beshta javob: 200 (JSON va PNG), 403, 404 va avtomatik 422."),
                          (42, "404 ning sxemasi `Xabar` modeliga havola — frontend generatori xato turini ham biladi.")],
            }),
            ("p", "`responses=` faqat **hujjat** — u javobni tekshirmaydi va o'zgartirmaydi. 404 ni haqiqatan qaytarish hamon `HTTPException` vazifasi. "
                  "Umumiy javoblarni `APIRouter(responses=...)` yoki `include_router(..., responses=...)` ga ham berish mumkin (43-mavzu) — shunda router'dagi barcha endpoint'lar ularni oladi."),
            ("h", "Mavzu xulosasi (53–58)"),
            ("table", [
                ["Kerak", "Vosita"],
                ["Bayt/matn oqimi, fayl", "`StreamingResponse`, `FileResponse` (53)"],
                ["Endpoint nomi va sxema qo'shimchalari", "`operation_id`, `openapi_extra` (54)"],
                ["Holatga qarab status", "`response.status_code` yoki `JSONResponse` (55)"],
                ["JSON bo'lmagan format", "`Response(content, media_type)` (56)"],
                ["HTML, matn, yo'naltirish", "`response_class=...`, `RedirectResponse` (57)"],
                ["Qo'shimcha javoblarni hujjatlash", "`responses={kod: {...}}` (58)"],
            ]),
            ("summary", [
                "`responses={404: {\"model\": Xabar, \"description\": ...}}` — qo'shimcha javob hujjatda.",
                "`content` bilan boshqa turlar (`image/png`) ham hujjatlanadi.",
                "Umumiy javoblar lug'ati `**` bilan qayta ishlatiladi; router darajasida ham beriladi.",
                "`responses=` faqat hujjat — xatoni `HTTPException` qaytaradi.",
                "Keyingi mavzu: javobga cookie qo'yish.",
            ]),
        ],
        "exercises": [
            ("Qo'shimcha javoblarni hujjatlash uchun dekorator parametri?", ["responses"]),
            ("`responses` ichida javob modelini ko'rsatuvchi kalit?", ["model"]),
            ("Ikki lug'atni yangi lug'atga ochib qo'shish operatori? (`{...UMUMIY, ...}`)", ["**"]),
        ],
        "quiz": [
            ("FastAPI avtomatik hujjatlaydigan javoblar?", ["200 va 422", "Faqat 200", "200, 404, 500", "Hech biri"], "Muvaffaqiyat va tekshiruv."),
            ("`responses=` javobni tekshiradimi?", ["Yo'q, faqat hujjat", "Ha", "Faqat 404 ni", "Faqat model bilan"], "OpenAPI."),
            ("404 javobini haqiqatan qaytarish?", ["HTTPException", "responses=", "response_model", "status_code=404 dekoratorda"], "Kod."),
            ("Rasm javobini hujjatlash?", ["content: {\"image/png\": {}}", "model=Image", "media=png", "Mumkin emas"], "Kontent turi."),
            ("Umumiy javoblarni router'ga berish?", ["APIRouter(responses=...)", "Mumkin emas", "Faqat global", "Middleware"], "43-mavzu."),
        ],
    },
]

HOMEWORK = [
    "1) Kitoblar API'ingizga umumiy `XATOLAR = {401: ..., 403: ..., 404: ...}` lug'atini yozing va routerga `responses=XATOLAR` bilan bering. `/docs` da natijani ko'ring.",
    "2) 55-mavzudagi upsert endpoint'iga `responses={201: {\"model\": Kitob, \"description\": \"Yangi yaratildi\"}}` qo'shing.",
]

EXTRA = [
    ("Qo'shimcha javob hujjati?", ["responses=", "extra_responses=", "errors=", "codes="], "Dekorator."),
    ("Javob modeli kaliti?", ["model", "schema", "type", "class"], "responses ichida."),
    ("responses tekshiradimi?", ["Yo'q", "Ha", "Faqat 404", "Faqat 200"], "Hujjat."),
    ("Boshqa kontent turi?", ["content", "media", "format", "accept"], "image/png."),
    ("Lug'atni ochib qo'shish?", ["**", "*", "+", "&"], "Unpacking."),
]
