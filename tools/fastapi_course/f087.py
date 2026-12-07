"""87-mavzu: Joylashtirish (deployment) — umumiy ko'rinish (FastAPI hujjati: Deployment, About deployment, Cloud).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Deployment — kirish, Cloud Providers), 12-factor app tamoyillari (o'z so'zimiz bilan).
Kod misollari ishga tushirib tekshiriladi; bulut xizmatlariga joylashtirish bu yerda sinalmagan.
"""

STYLE = 2

TOPIC = {
    "id": 87,
    "group": "15-qism: Joylashtirish (deployment)",
    "title": "Joylashtirish: umumiy ko'rinish",
    "emoji": "🚚",
    "description": "Ishlab chiqish va ishlab chiqarish muhiti farqi, joylashtirish yo'llari (bulut, VPS, Docker), serverga chiqishdan oldingi tekshiruv ro'yxati va salomatlik endpoint'lari.",
}

LESSONS = [
    {
        "id": "87.1",
        "title": "Muhitlar, yo'llar va tekshiruv ro'yxati",
        "body": [
            ("life", "Uyda ovqat pishirish — ishlab chiqish: sinaysiz, buzasiz, qaytadan boshlaysiz. Restoran ochish — joylashtirish: har kuni, hamma uchun, uzilishsiz ishlashi kerak."),
            ("p", "**Joylashtirish** (deployment) — ilovani foydalanuvchilar ishlata oladigan qilish: uni doim yonib turadigan kompyuterga (server) qo'yish, HTTPS ulash, yiqilsa qayta ko'tarish, yangilash."),
            ("table", [
                ["Yo'l", "Siz qilasiz", "Kimga mos"],
                ["Tayyor platforma (PaaS): FastAPI Cloud, Railway, Render...", "Kodni yuborasiz — HTTPS, qayta ishga tushirish, kengaytirish tayyor", "O'quv loyihasi, kichik jamoa, tez boshlash"],
                ["Konteyner xizmatlari (Docker imijini ishga tushiradi)", "Docker imij (93)", "Docker'ni bilganlar, o'rta loyihalar"],
                ["VPS — o'z serveringiz", "Hammasi: proksi, HTTPS, jarayonlar, yangilanishlar (89–93)", "To'liq nazorat kerak bo'lsa"],
            ]),
            ("h3", "Noto'g'ri sozlama bilan ishga tushmaslik"),
            ("p", "Eng xavfli xato — sinov sozlamalari bilan serverga chiqish: ma'lum maxfiy kalit, ochiq CORS. Yaxshi ilova bunday holatda **ishga tushmaydi**. 78-mavzudagi sozlamalar bilan:"),
            ("code", {
                "code": '''from typing import Literal

from pydantic import ValidationError, model_validator
from pydantic_settings import BaseSettings


class Sozlamalar(BaseSettings):
    muhit: Literal["dev", "prod"] = "dev"
    maxfiy_kalit: str = "dev-kalit"
    originlar: list[str] = ["*"]

    @model_validator(mode="after")
    def prod_tekshiruvi(self):
        if self.muhit == "prod":
            xatolar = []
            if len(self.maxfiy_kalit) < 32:
                xatolar.append("maxfiy_kalit kamida 32 belgi bo'lsin")
            if "*" in self.originlar:
                xatolar.append("originlar aniq ko'rsatilsin")
            if xatolar:
                raise ValueError("; ".join(xatolar))
        return self


print("dev:", Sozlamalar().muhit)
try:
    Sozlamalar(muhit="prod")
except ValidationError as e:
    print("prod:", e.errors()[0]["msg"])
print("prod:", Sozlamalar(muhit="prod", maxfiy_kalit="x" * 32, originlar=["https://respect.uz"]).muhit, "tayyor")''',
                "out": '''dev: dev
prod: Value error, maxfiy_kalit kamida 32 belgi bo'lsin; originlar aniq ko'rsatilsin
prod: prod tayyor''',
                "lines": [(12, "`model_validator(mode=\"after\")` — barcha maydonlar o'qilgandan keyin, ular **birgalikda** tekshiriladi."),
                          (14, "Ishlab chiqishda qulay standartlar qoladi; qat'iy talablar faqat `prod` da."),
                          (21, "Hamma muammo bitta xabarda — bittadan tuzatib, qayta-qayta ishga tushirish shart emas.")],
            }),
            ("h3", "Salomatlik endpoint'lari"),
            ("p", "Platforma ilovangiz tirikligini qanday biladi? So'raydi. Odatda ikki savol: **tirikmi** (jarayon javob beryaptimi — yo'q bo'lsa qayta ishga tushiriladi) va **tayyormi** (baza ulanganmi — yo'q bo'lsa so'rov yuborilmaydi):"),
            ("code", {
                "code": '''from fastapi import FastAPI, Response

app = FastAPI()
holat = {"baza": True}


@app.get("/tirik", include_in_schema=False)
def tirik():
    return {"holat": "ok"}


@app.get("/tayyor", include_in_schema=False)
def tayyor(response: Response):
    if not holat["baza"]:
        response.status_code = 503
    return {"baza": holat["baza"]}


@app.post("/sinov/baza-uzildi")
def uzildi():
    holat["baza"] = False
    return {}''',
                "http": [("GET", "/tayyor"), ("POST", "/sinov/baza-uzildi"), ("GET", "/tayyor"), ("GET", "/tirik")],
                "out": '''→ GET /tayyor
← 200
{"baza": true}

→ POST /sinov/baza-uzildi
← 200
{}

→ GET /tayyor
← 503
{"baza": false}

→ GET /tirik
← 200
{"holat": "ok"}''',
                "lines": [(7, "`/tirik` hech narsaga tayanmaydi — baza uzilganda ham `ok`. Aks holda platforma sog'lom ilovani behuda qayta ishga tushiraverardi."),
                          (13, "`/tayyor` bog'liqliklarni tekshiradi. Haqiqiy loyihada — bazaga `SELECT 1`."),
                          (15, "503 — \"hozir so'rov yubormang\". Baza tiklangach, o'zi 200 ga qaytadi.")],
            }),
            ("h3", "Serverga chiqishdan oldin"),
            ("list", [
                "Maxfiy qiymatlar muhit o'zgaruvchisida, git'da emas (78).",
                "HTTPS yoqilgan (90); cookie'lar `secure` (59).",
                "CORS — aniq domenlar (41); hujjat sahifalari kerak bo'lmasa yopilgan (47).",
                "Versiyalar qotirilgan (88); testlar o'tadi (50).",
                "Baza migratsiyalari (Alembic) va zaxira nusxa rejasi bor.",
                "Salomatlik endpoint'lari, log va kuzatuv (51, 73) ishlaydi.",
                "Debug va avto-qayta yuklash o'chirilgan.",
            ]),
            ("summary", [
                "Uch yo'l: tayyor platforma, konteyner xizmati, o'z serveringiz.",
                "Noto'g'ri prod sozlamasida ilova ishga tushmasin (`model_validator`).",
                "`/tirik` — hech narsaga tayanmaydi; `/tayyor` — bog'liqliklarni tekshiradi (503).",
                "Chiqishdan oldin tekshiruv ro'yxatidan o'ting.",
                "Keyingi mavzu: FastAPI versiyalarini boshqarish.",
            ]),
        ],
        "exercises": [
            ("Bir necha maydonni birgalikda tekshiradigan Pydantic dekoratori?", ["model_validator", "@model_validator"]),
            ("Ilova vaqtincha so'rov qabul qila olmasligini bildiradigan status kod?", ["503"]),
        ],
        "quiz": [
            ("`/tirik` endpoint'i bazani tekshirishi kerakmi?", ["Yo'q — aks holda behuda qayta ishga tushirish", "Ha", "Faqat prod'da", "Faqat POST"], "Tiriklik."),
            ("`/tayyor` 503 qaytarsa platforma?", ["Vaqtincha so'rov yubormaydi", "Ilovani o'chiradi", "Bazani tiklaydi", "Hech narsa"], "Tayyor emas."),
            ("Prod'da zaif kalit topilsa?", ["Ilova ishga tushmasin", "Ogohlantirish yetarli", "Davom etsin", "Kalitni o'zi yaratsin"], "Erta xato."),
            ("Eng tez boshlash yo'li?", ["Tayyor platforma (PaaS)", "VPS", "Kubernetes", "O'z data-markazi"], "Kam sozlash."),
            ("To'liq nazorat?", ["VPS", "PaaS", "GitHub Pages", "Statik hosting"], "Hammasi sizda."),
        ],
    },
]

HOMEWORK = [
    "1) Ilovangizga `/tirik` va `/tayyor` qo'shing; `/tayyor` bazaga haqiqatan `SELECT 1` yuborsin va xatoda 503 qaytarsin (bog'liqlikni almashtirib, testlang — 76).",
    "2) Loyihangiz uchun yuqoridagi tekshiruv ro'yxatini to'ldiring: har band uchun \"bor / yo'q / qanday qilinadi\".",
]

EXTRA = [
    ("Deployment?", ["Ilovani foydalanuvchilarga yetkazish", "Kod yozish", "Test yozish", "Dizayn"], "Server."),
    ("Tiriklik endpoint'i?", ["Hech narsaga tayanmaydi", "Bazani tekshiradi", "Login talab qiladi", "Sekin"], "Oddiy."),
    ("Tayyor emas?", ["503", "200", "404", "401"], "Service Unavailable."),
    ("Maydonlarni birga tekshirish?", ["model_validator", "field_validator", "Field", "Depends"], "mode=after."),
    ("Maxfiy kalit?", ["Muhit o'zgaruvchisi", "Git", "README", "Frontend"], "78."),
]
