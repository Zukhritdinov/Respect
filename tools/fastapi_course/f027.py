"""27-mavzu: Endpoint sozlamalari (FastAPI hujjati: Path Operation Configuration).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Tutorial — Path Operation Configuration). Barcha misollar OpenAPI
sxemasini haqiqatan o'qib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 27,
    "group": "4-qism: Xatolar va sozlamalar",
    "title": "Endpoint sozlamalari",
    "emoji": "🏷️",
    "description": "Dekorator parametrlari bilan hujjatni boyitish: tags (Enum bilan), summary, docstring orqali description (Markdown), response_description, deprecated va include_in_schema.",
}

LESSONS = [
    # ------------------------------------------------------------------ 27.1
    {
        "id": "27.1",
        "title": "tags, summary va docstring",
        "body": [
            ("p", "Endpoint'lar ko'paygan sari `/docs` sahifasi uzun ro'yxatga aylanadi. Dekorator parametrlari bilan ularni **guruhlash** va har biriga tushunarli **tavsif** berish mumkin. "
                  "Bular ishlashga ta'sir qilmaydi — faqat hujjatni (OpenAPI) boyitadi."),
            ("code", {
                "code": '''import json
from enum import Enum

from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


class Teg(str, Enum):
    kitoblar = "Kitoblar"
    foydalanuvchilar = "Foydalanuvchilar"


@app.get("/kitoblar", tags=[Teg.kitoblar], summary="Kitoblar ro'yxati", response_description="Kitob nomlari")
def kitoblar():
    """Do'kondagi barcha kitoblarni qaytaradi.

    - **sahifalash** hozircha yo'q
    - nomlar alifbo tartibida
    """
    return ["Sarob", "O'tkan kunlar"]


@app.get("/men", tags=[Teg.foydalanuvchilar])
def men():
    return {"login": "aziz"}


yollar = TestClient(app).get("/openapi.json").json()["paths"]
k = yollar["/kitoblar"]["get"]
print(json.dumps({"tags": k["tags"], "summary": k["summary"]}, ensure_ascii=False))
print(k["description"])
print(k["responses"]["200"]["description"])
print(yollar["/men"]["get"]["summary"])''',
                "out": '''{"tags": ["Kitoblar"], "summary": "Kitoblar ro'yxati"}
Do'kondagi barcha kitoblarni qaytaradi.

- **sahifalash** hozircha yo'q
- nomlar alifbo tartibida
Kitob nomlari
Men''',
                "lines": [(10, "Teglarni Enum'da saqlash — nomlarda xato qilmaslik va bir joyda o'zgartirish uchun."),
                          (15, "`tags` — `/docs` da guruh sarlavhasi; `summary` — endpoint yonidagi qisqa nom; `response_description` — muvaffaqiyatli javob tavsifi."),
                          (17, "Funksiyaning docstring'i avtomatik `description` bo'ladi va **Markdown** sifatida ko'rsatiladi: qalin matn, ro'yxatlar."),
                          (31, "`summary` berilmasa, FastAPI uni funksiya nomidan yasaydi: `men` → `Men`. Shuning uchun funksiya nomlarini ma'noli tanlang.")],
            }),
            ("tip", "Docstring — eng qulay joy: tavsif kod yonida turadi va kodni o'qiyotgan dasturchi ham ko'radi. Uzun tavsiflar uchun dekoratorga `description=` yozishdan ko'ra docstring afzal."),
            ("summary", [
                "`tags=[...]` — /docs da guruhlash; teglarni Enum'da saqlang.",
                "`summary` — qisqa nom (berilmasa funksiya nomidan); docstring — Markdown tavsif.",
                "`response_description` — muvaffaqiyatli javob tavsifi.",
            ]),
        ],
        "exercises": [
            ("/docs da endpoint'larni guruhlaydigan dekorator parametri?", ["tags"]),
            ("Funksiyaning qaysi qismi avtomatik `description` bo'ladi?", ["docstring"]),
        ],
        "quiz": [
            ("`tags` ishlashga ta'sir qiladimi?", ["Yo'q, faqat hujjat", "Ha", "Faqat GET", "Tezlikni oshiradi"], "OpenAPI uchun."),
            ("`summary` berilmasa?", ["Funksiya nomidan yasaladi", "Bo'sh", "Path nomi", "Xato"], "men → Men."),
            ("Docstring qanday formatda ko'rsatiladi?", ["Markdown", "HTML", "Oddiy matn", "JSON"], "Qalin, ro'yxat."),
            ("Teglarni Enum'da saqlash foydasi?", ["Nomlarda xato qilmaslik va bir joyda o'zgartirish", "Tezlik", "Majburiy", "Xavfsizlik"], "Barqarorlik."),
            ("`response_description` nimani tasvirlaydi?", ["Muvaffaqiyatli javobni", "Xatolarni", "So'rovni", "Endpoint nomini"], "200 javob."),
        ],
    },
    # ------------------------------------------------------------------ 27.2
    {
        "id": "27.2",
        "title": "deprecated, include_in_schema va mavzu xulosasi",
        "body": [
            ("p", "API o'zgarib boradi. Eski endpoint'ni darhol o'chirish uni ishlatayotgan mijozlarni buzadi. To'g'ri yo'l — avval **eskirgan** (deprecated) deb belgilash, "
                  "mijozlarga o'tish uchun vaqt berish va keyin o'chirish:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/v1/kitoblar", deprecated=True, summary="Eski ro'yxat — /v2/kitoblar ga o'ting")
def eski():
    return ["Sarob"]


@app.get("/v2/kitoblar")
def yangi():
    return [{"nom": "Sarob"}]


@app.get("/ichki/salomatlik", include_in_schema=False)
def salomatlik():
    return {"holat": "ok"}


mijoz = TestClient(app)
yollar = mijoz.get("/openapi.json").json()["paths"]
print(sorted(yollar))
print(yollar["/v1/kitoblar"]["get"]["deprecated"])
print(mijoz.get("/v1/kitoblar").json(), mijoz.get("/ichki/salomatlik").json())''',
                "out": "['/v1/kitoblar', '/v2/kitoblar']\nTrue\n['Sarob'] {'holat': 'ok'}",
                "lines": [(7, "`deprecated=True` — endpoint ishlashda davom etadi, lekin `/docs` da ustidan chizilgan va kulrang ko'rinadi."),
                          (17, "`include_in_schema=False` — endpoint ishlaydi, lekin hujjatda umuman yo'q. Monitoring (salomatlik tekshiruvi) kabi ichki endpoint'lar uchun."),
                          (24, "Hujjatda faqat ikkita path — ichki endpoint ko'rinmaydi."),
                          (26, "Ikkalasi ham haqiqatan ishlaydi.")],
            }),
            ("warn", "`include_in_schema=False` — xavfsizlik vositasi **emas**. Endpoint hujjatda ko'rinmasa ham, manzilni bilgan har kim unga murojaat qila oladi. Maxfiy endpoint'larni autentifikatsiya bilan himoyalang (36–39)."),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Parametr", "Vazifasi"],
                ["`tags=[...]`", "/docs da guruhlash"],
                ["`summary=\"...\"`", "Qisqa nom"],
                ["docstring yoki `description=`", "Markdown tavsif"],
                ["`response_description=`", "Muvaffaqiyatli javob tavsifi"],
                ["`deprecated=True`", "Eskirgan deb belgilash"],
                ["`include_in_schema=False`", "Hujjatdan yashirish (himoya emas!)"],
                ["`status_code=`, `response_model=`", "21- va 19-mavzular"],
            ]),
            ("summary", [
                "Eskirgan endpoint: avval `deprecated=True`, keyin o'chirish.",
                "`include_in_schema=False` faqat hujjatdan yashiradi, himoyalamaydi.",
                "Hujjatni butun ilova darajasida sozlash (nom, versiya, URL'lar) — 47-mavzu.",
            ]),
        ],
        "exercises": [
            ("Endpoint'ni eskirgan deb belgilaydigan parametr? (`...=True`)", ["deprecated", "deprecated=True"]),
            ("Endpoint'ni hujjatdan yashiradigan parametr? (`...=False`)", ["include_in_schema", "include_in_schema=False"]),
        ],
        "quiz": [
            ("`deprecated=True` endpoint ishlaydimi?", ["Ha, faqat hujjatda belgilangan", "Yo'q, 410 qaytaradi", "404", "Faqat admin uchun"], "Ogohlantirish."),
            ("`include_in_schema=False` endpoint'ni himoyalaydimi?", ["Yo'q, faqat hujjatdan yashiradi", "Ha", "Faqat HTTPS da", "Faqat GET da"], "Himoya — autentifikatsiya."),
            ("Eski endpoint'ni o'chirishning to'g'ri tartibi?", ["Avval deprecated, vaqt berib, keyin o'chirish", "Darhol o'chirish", "Hech qachon o'chirmaslik", "Nomini o'zgartirish"], "Mijozlarni buzmaslik."),
            ("Salomatlik tekshiruvi endpoint'i uchun mos sozlama?", ["include_in_schema=False", "deprecated=True", "tags", "status_code=500"], "Ichki endpoint."),
            ("Hujjatda eskirgan endpoint qanday ko'rinadi?", ["Ustidan chizilgan, kulrang", "Qizil", "Ko'rinmaydi", "Odatdagidek"], "Swagger UI."),
        ],
    },
]

HOMEWORK = [
    "1) O'zingizning kurs API'ingizdagi endpoint'larni `Kurslar`, `Talabalar`, `To'lovlar` teglariga ajrating (Enum bilan) va har biriga docstring yozing.",
    "2) `/v1/talabalar` ni `deprecated=True` qilib, `/v2/talabalar` yarating; `/docs` da farqni ko'ring.",
]

EXTRA = [
    ("Guruhlash parametri?", ["tags", "group", "section", "category"], "OpenAPI tags."),
    ("Docstring nima bo'ladi?", ["description", "summary", "title", "tag"], "Markdown tavsif."),
    ("Eskirgan belgisi?", ["deprecated=True", "old=True", "legacy=True", "status_code=410"], "OpenAPI deprecated."),
    ("Hujjatdan yashirish?", ["include_in_schema=False", "hidden=True", "private=True", "secret=True"], "Himoya emas."),
    ("`summary` berilmasa?", ["Funksiya nomidan", "Path'dan", "Bo'sh", "Docstring'dan"], "men → Men."),
]
