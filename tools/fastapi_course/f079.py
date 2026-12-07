"""79-mavzu: OpenAPI webhook'lari (FastAPI hujjati: OpenAPI Webhooks).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — OpenAPI Webhooks), OpenAPI 3.1 (webhooks). Barcha misollar ishga tushirib tekshiriladi.
"""

STYLE = 2

TOPIC = {
    "id": 79,
    "group": "14-qism: Ilg'or qo'llanma — integratsiya, tiplar va vositalar",
    "title": "OpenAPI webhook'lari",
    "emoji": "🔔",
    "description": "Webhook nima, app.webhooks bilan uni hujjatlash (endpoint yaratilmaydi!), webhook'ni haqiqatan yuborish: imzo, fon vazifasi va mijoz javobini hisobga olish.",
}

LESSONS = [
    {
        "id": "79.1",
        "title": "app.webhooks: hujjatlash va yuborish",
        "body": [
            ("life", "Oddiy API — siz oshxonaga har besh daqiqada qo'ng'iroq qilib \"buyurtmam tayyormi?\" deb so'raysiz. Webhook — oshxona tayyor bo'lganda **o'zi** sizga qo'ng'iroq qiladi."),
            ("p", "Webhook'da yo'nalish teskari: so'rovni mijoz emas, **sizning ilovangiz** yuboradi — mijoz oldindan bergan manzilga, biror voqea sodir bo'lganda (to'lov o'tdi, yangi obuna). "
                  "65-mavzuda biz webhook'ni **qabul qilgan** edik, endi boshqa tomondamiz. Mijoz dasturchi \"menga qanday so'rov keladi?\" deb so'raydi — buni OpenAPI hujjatiga `app.webhooks` bilan yozamiz:"),
            ("code", {
                "code": '''from datetime import datetime

from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI()


class Obuna(BaseModel):
    login: str
    oylik_narx: int
    boshlandi: datetime


@app.webhooks.post("yangi-obuna")
def yangi_obuna(body: Obuna):
    """Yangi obuna rasmiylashganda siz bergan manzilga shu so'rov yuboriladi."""


@app.get("/obunalar")
def obunalar():
    return []


mijoz = TestClient(app)
sxema = mijoz.get("/openapi.json").json()
print("oddiy yo'llar:", list(sxema["paths"]))
print("webhook'lar:", list(sxema["webhooks"]))
print("webhook manziliga so'rov:", mijoz.post("/yangi-obuna", json={}).status_code)''',
                "out": '''oddiy yo'llar: ['/obunalar']
webhook'lar: ['yangi-obuna']
webhook manziliga so'rov: 404''',
                "lines": [(16, "`app.webhooks.post(...)` — `@app.post` ga o'xshaydi, lekin yo'l emas, webhook **nomi** beriladi (boshida `/` yo'q): manzilni mijoz tanlaydi."),
                          (17, "`body: Obuna` — biz yuboradigan so'rov tanasining shakli. Mijoz shu sxema bo'yicha qabul qiluvchi yozadi."),
                          (18, "Funksiya tanasi bo'sh — u hech qachon chaqirilmaydi. Docstring `/docs` da tavsif bo'lib ko'rinadi."),
                          (30, "Muhim: bu nom bilan endpoint **yaratilmadi** — so'rov 404 oldi.")],
            }),
            ("warn", "`app.webhooks` faqat **hujjat** yozadi, hech narsa yubormaydi. Manzillarni saqlash, voqea bo'lganda so'rov yuborish, imzolash va qayta urinish — o'zingizning kodingiz."),
            ("h3", "Webhook'ni haqiqatan yuborish"),
            ("p", "Yuborish — oddiy HTTP so'rov (`httpx`). Uni fon vazifasiga (46) qo'yamiz: mijozning serveri sekin bo'lsa, bizning foydalanuvchi kutib qolmasin. "
                  "Tana HMAC bilan imzolanadi — qabul qiluvchi 65-mavzudagidek tekshiradi. Misolda tarmoq o'rniga `httpx.MockTransport` — soxta mijoz serveri ishlatilgan:"),
            ("code", {
                "code": '''import hashlib
import hmac
import json

import httpx
from fastapi import BackgroundTasks, FastAPI

KALIT = b"mijozga-berilgan-maxfiy-kalit"
MANZILLAR = ["https://mijoz-a.uz/webhook", "https://mijoz-b.uz/webhook"]


def soxta_server(sorov: httpx.Request) -> httpx.Response:
    togri = hmac.new(KALIT, sorov.content, hashlib.sha256).hexdigest()
    imzo_mos = hmac.compare_digest(togri, sorov.headers["X-Imzo"])
    print(f"{sorov.url.host} qabul qildi, imzo mos: {imzo_mos}")
    return httpx.Response(204 if sorov.url.host == "mijoz-a.uz" else 503)


def webhook_yubor(hodisa: str, malumot: dict):
    tana = json.dumps({"hodisa": hodisa, "malumot": malumot}).encode()
    imzo = hmac.new(KALIT, tana, hashlib.sha256).hexdigest()
    with httpx.Client(transport=httpx.MockTransport(soxta_server), timeout=5) as http:
        for manzil in MANZILLAR:
            r = http.post(manzil, content=tana, headers={"Content-Type": "application/json", "X-Imzo": imzo})
            print("  natija:", r.status_code, "yetkazildi" if r.is_success else "qayta urinish kerak")


app = FastAPI()


@app.post("/obuna/{login}", status_code=201)
def obuna(login: str, fon: BackgroundTasks):
    fon.add_task(webhook_yubor, "yangi-obuna", {"login": login})
    return {"login": login}''',
                "http": [("POST", "/obuna/aziz")],
                "out": '''mijoz-a.uz qabul qildi, imzo mos: True
  natija: 204 yetkazildi
mijoz-b.uz qabul qildi, imzo mos: True
  natija: 503 qayta urinish kerak
→ POST /obuna/aziz
← 201
{"login": "aziz"}''',
                "lines": [(12, "Mijozning serverini taqlid qiladi: imzoni tekshiradi. `mijoz-b` ataylab 503 qaytaradi — \"hozir ishlamayapman\"."),
                          (20, "Imzo aynan shu baytlar bo'yicha hisoblanadi va aynan shu baytlar yuboriladi — orada qayta seriyalash bo'lmasin."),
                          (22, "`timeout` — sekin mijoz bizning vazifani abadiy ushlab turmasin. Haqiqiy kodda `transport` yozilmaydi."),
                          (25, "2xx bo'lmasa, yetkazilmagan hisoblanadi. Haqiqiy loyihada qayta urinish (1, 5, 30 daqiqadan keyin) navbat tizimida bajariladi.")],
            }),
            ("warn", "Manzilni **mijoz** beradi, so'rovni **sizning serveringiz** yuboradi. Hujumchi `http://localhost:8000/admin` yoki ichki tarmoq manzilini bersa, serveringiz o'z ichki tizimiga so'rov yuborib qo'yadi (SSRF hujumi). "
                     "Faqat `https` ga ruxsat bering va ichki (private) IP'larga yo'naltirilgan manzillarni rad eting."),
            ("summary", [
                "Webhook — voqea bo'lganda sizning ilovangiz mijoz manziliga so'rov yuboradi.",
                "`@app.webhooks.post(\"nom\")` — faqat hujjat (OpenAPI `webhooks`), endpoint emas.",
                "Yuborish: `httpx` + fon vazifasi + HMAC imzo + timeout + qayta urinish.",
                "Mijoz bergan manzilni tekshiring (SSRF).",
                "Keyingi mavzu: Flask/Django (WSGI) ilovasini FastAPI ichiga ulash.",
            ]),
        ],
        "exercises": [
            ("Webhook'larni hujjatlash uchun ilova atributi? (`@app....post(\"nom\")`)", ["webhooks", "app.webhooks"]),
            ("`@app.webhooks.post(\"x\")` dan keyin `POST /x` so'rovi qaysi status kodni oladi?", ["404"]),
            ("Serverni ichki manzillarga so'rov yuborishga majburlaydigan hujum qisqartmasi?", ["SSRF", "ssrf"]),
        ],
        "quiz": [
            ("Webhook'da so'rovni kim yuboradi?", ["Sizning ilovangiz", "Mijoz", "Brauzer", "Uvicorn"], "Teskari yo'nalish."),
            ("`app.webhooks` nima qiladi?", ["Faqat hujjatga yozadi", "So'rov yuboradi", "Endpoint yaratadi", "Navbat ochadi"], "OpenAPI."),
            ("Webhook nomi `/` bilan boshlanadimi?", ["Yo'q — bu yo'l emas, nom", "Ha", "Faqat POST da", "Faqat GET da"], "Manzilni mijoz beradi."),
            ("Nega fon vazifasida yuboriladi?", ["Sekin mijoz serveri foydalanuvchini kutdirmasin", "Majburiy", "Xavfsizlik", "Imzo uchun"], "46-mavzu."),
            ("Mijoz bergan manzilni nega tekshirish kerak?", ["SSRF — ichki tizimga so'rov ketishi mumkin", "Tezlik", "CORS", "Kerak emas"], "Ichki manzillar."),
            ("Mijoz 503 qaytarsa?", ["Keyinroq qayta urinish", "E'tiborsiz qoldirish", "Mijozni o'chirish", "500 qaytarish"], "Yetkazilmagan."),
        ],
    },
]

HOMEWORK = [
    "1) `POST /webhooklar` yozing: mijoz manzilini ro'yxatdan o'tkazsin; faqat `https` qabul qilinsin, `localhost` va `127.0.0.1` rad etilsin (422).",
    "2) `webhook_yubor` ga qayta urinish qo'shing: 2xx kelmasa, 3 martagacha urinib ko'rsin va har urinishni jurnalga yozsin.",
]

EXTRA = [
    ("Webhook yo'nalishi?", ["Ilova → mijoz manzili", "Mijoz → ilova", "Brauzer → baza", "Ikki tomonlama"], "Teskari."),
    ("Hujjatlash?", ["@app.webhooks.post", "@app.post", "@app.hook", "@app.event"], "OpenAPI 3.1."),
    ("Endpoint yaratiladimi?", ["Yo'q", "Ha", "Faqat GET", "Faqat docs'da"], "404."),
    ("Ishonchlilik?", ["HMAC imzo", "Base64", "CORS", "Cookie"], "Xom baytlar."),
    ("Manzil xavfi?", ["SSRF", "XSS", "CSRF", "DDoS"], "Ichki tarmoq."),
]
