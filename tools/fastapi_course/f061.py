"""61-mavzu: Status kodni endpoint ichida o'zgartirish (FastAPI hujjati: Response - Change Status Code).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Response - Change Status Code). Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 61,
    "group": "10-qism: Ilg'or qo'llanma — javoblar",
    "title": "Status kodni dinamik o'zgartirish",
    "emoji": "🔁",
    "description": "response.status_code bilan holatga qarab status berish (202 Accepted, 200/201), response_model filtri saqlanishi, bog'liqlikdan status o'zgartirish va HTTPException bilan farqi; 53–61-mavzular xulosasi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 61.1
    {
        "id": "61.1",
        "title": "response.status_code va 53–61 xulosasi",
        "body": [
            ("p", "55-mavzuda `response.status_code` bilan upsert'ni ko'rdik. Yana bir tipik holat — **202 Accepted**: so'rov qabul qilindi, lekin natija hali tayyor emas (masalan, uzoq hisobot navbatga qo'yildi). "
                  "Natija tayyor bo'lsa — 200, hali tayyorlanayotgan bo'lsa — 202 va holat:"),
            ("code", {
                "code": '''from fastapi import FastAPI, HTTPException, Response, status
from pydantic import BaseModel

app = FastAPI()
HISOBOTLAR = {"h1": "tayyor", "h2": "tayyorlanmoqda"}


class Holat(BaseModel):
    id: str
    holat: str


@app.get("/hisobot/{hid}", response_model=Holat)
def hisobot(hid: str, response: Response):
    if hid not in HISOBOTLAR:
        raise HTTPException(status_code=404, detail="Hisobot topilmadi")
    if HISOBOTLAR[hid] != "tayyor":
        response.status_code = status.HTTP_202_ACCEPTED
        response.headers["Retry-After"] = "30"
    return {"id": hid, "holat": HISOBOTLAR[hid], "ichki_navbat": "worker-3"}''',
                "http": [("GET", "/hisobot/h1"), ("GET", "/hisobot/h2", {"show_headers": ["retry-after"]}), ("GET", "/hisobot/h9")],
                "out": '''→ GET /hisobot/h1
← 200
{"id": "h1", "holat": "tayyor"}

→ GET /hisobot/h2
← 202
  retry-after: 30
{"id": "h2", "holat": "tayyorlanmoqda"}

→ GET /hisobot/h9
← 404
{"detail": "Hisobot topilmadi"}''',
                "lines": [(16, "Xato holat — `HTTPException` (26-mavzu): bajarilish to'xtaydi, javob tanasi xato xabari bo'ladi."),
                          (18, "Muvaffaqiyatli, lekin boshqa status — `response.status_code`: bajarilish davom etadi va odatdagi javob qaytadi."),
                          (19, "`Retry-After` — mijozga \"30 soniyadan keyin qayta so'ra\" degan standart header."),
                          (20, "`ichki_navbat` `response_model` filtridan o'tmaydi — status o'zgarsa ham filtr ishlaydi.")],
            }),
            ("table", [
                ["Usul", "Bajarilish", "Tana", "Qachon"],
                ["`status_code=` dekoratorda", "—", "Odatdagi", "Har doim bir xil kod"],
                ["`response.status_code = ...`", "Davom etadi", "Odatdagi (filtr bilan)", "Muvaffaqiyatli, lekin holatga qarab (200/201/202)"],
                ["`raise HTTPException(...)`", "To'xtaydi", "Xato xabari", "Xato (4xx)"],
                ["`return JSONResponse(status_code=...)`", "—", "O'zingizniki (filtrsiz)", "Javobni to'liq o'zingiz boshqarasiz"],
            ]),
            ("h", "Bo'lim xulosasi (53–61): javobni boshqarish"),
            ("table", [
                ["Kerak", "Vosita", "Mavzu"],
                ["Oqim, fayl", "`StreamingResponse`, `FileResponse`", "53"],
                ["Hujjatdagi nom va qo'shimchalar", "`operation_id`, `openapi_extra`", "54"],
                ["Holatga qarab status", "`response.status_code`", "55, 61"],
                ["Istalgan format", "`Response(content, media_type)`", "56"],
                ["HTML, matn, yo'naltirish", "`response_class=...`, `RedirectResponse`", "57"],
                ["Qo'shimcha javoblar hujjati", "`responses={...}`", "58"],
                ["Cookie", "`response.set_cookie(...)`", "59"],
                ["Header", "`response.headers[...]`", "60"],
            ]),
            ("summary", [
                "`response.status_code = ...` — muvaffaqiyatli javobning statusini holatga qarab o'zgartirish; `response_model` saqlanadi.",
                "Xato uchun — `HTTPException`, holat uchun — `response.status_code`.",
                "202 Accepted + `Retry-After` — uzoq ishlar uchun.",
                "Keyingi mavzu: ilg'or bog'liqliklar.",
            ]),
        ],
        "exercises": [
            ("\"Qabul qilindi, natija hali tayyor emas\" status kodi?", ["202"]),
            ("Mijozga qachon qayta so'rash kerakligini aytadigan header?", ["Retry-After", "retry-after"]),
        ],
        "quiz": [
            ("`response.status_code` dan keyin bajarilish?", ["Davom etadi", "To'xtaydi", "Xato", "Qayta boshlanadi"], "HTTPException'dan farqi."),
            ("Xato holat uchun?", ["HTTPException", "response.status_code", "return None", "print"], "To'xtatadi."),
            ("`response.status_code` va response_model?", ["Filtr ishlaydi", "Filtr o'chadi", "Xato", "Faqat 200 da"], "Odatdagi javob."),
            ("202 qachon?", ["Ish navbatga qo'yilib, natija hali yo'q", "Yaratildi", "Topilmadi", "O'chirildi"], "Accepted."),
            ("Bir xil kod har doim bo'lsa?", ["Dekoratorda status_code=", "response.status_code", "HTTPException", "JSONResponse"], "Statik."),
        ],
    },
]

HOMEWORK = [
    "1) `POST /hisobot` uzoq hisobotni fon vazifasiga qo'yib (46-mavzu) 202 va `Location: /hisobot/{id}` qaytarsin; `GET /hisobot/{id}` tayyor bo'lmaguncha 202, tayyor bo'lgach 200 bersin.",
    "2) 53–61 jadvalidagi har bir vosita uchun bitta kichik endpoint yozing va testlang.",
]

EXTRA = [
    ("Dinamik status?", ["response.status_code", "status()", "return 202", "Header()"], "Response parametri."),
    ("Accepted?", ["202", "200", "201", "204"], "Navbatda."),
    ("Qayta so'rash vaqti header'i?", ["Retry-After", "Expires", "Age", "Location"], "Soniyalar."),
    ("Xato uchun?", ["HTTPException", "response.status_code", "return", "JSONResponse har doim"], "To'xtatadi."),
    ("status o'zgarsa response_model?", ["Ishlaydi", "O'chadi", "Xato", "Faqat 201"], "Filtr."),
]
