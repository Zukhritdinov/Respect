"""80-mavzu: WSGI ilovalarni ulash — Flask, Django (FastAPI hujjati: Including WSGI).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Including WSGI), a2wsgi hujjati, PEP 3333 (WSGI).
Flask + a2wsgi misoli alohida muhitda (FastAPI 0.162, a2wsgi 1.10.10, Flask 3.1.3) ishga tushirilgan: bu paketlar loyiha muhitiga o'rnatilmagan,
shuning uchun yig'ishda qayta tekshirilmaydi (run=False).
"""

STYLE = 2

TOPIC = {
    "id": 80,
    "group": "14-qism: Ilg'or qo'llanma — integratsiya, tiplar va vositalar",
    "title": "WSGI ilovalarni ulash (Flask, Django)",
    "emoji": "🏢",
    "description": "WSGI va ASGI farqi, eski Flask/Django ilovasini a2wsgi bilan FastAPI ichiga mount qilish, bosqichma-bosqich ko'chirish va bu usulning cheklovlari.",
}

LESSONS = [
    {
        "id": "80.1",
        "title": "WSGI va ASGI, a2wsgi bilan mount",
        "body": [
            ("p", "Flask va (klassik) Django — **WSGI** ilovalari, FastAPI esa **ASGI**. Ikkalasi ham \"server va ilova o'rtasidagi kelishuv\", lekin WSGI — sinxron: bir chaqiruv, bitta javob. "
                  "WebSocket, oqim, `async` yo'q. Farqni ko'rish uchun eng kichik WSGI ilovani qo'lda chaqiramiz:"),
            ("code", {
                "code": '''from wsgiref.util import setup_testing_defaults


def wsgi_ilova(environ, start_response):
    start_response("200 OK", [("Content-Type", "text/plain")])
    return [f"{environ['REQUEST_METHOD']} {environ['PATH_INFO']}".encode()]


environ = {"PATH_INFO": "/salom"}
setup_testing_defaults(environ)
holat = []
tana = wsgi_ilova(environ, lambda status, headers: holat.append(status))
print(holat[0], b"".join(tana))''',
                "out": "200 OK b'GET /salom'",
                "lines": [(4, "WSGI ilova — ikki argumentli oddiy funksiya: so'rov lug'ati (`environ`) va javobni boshlovchi funksiya. ASGI'da esa uchta: `scope, receive, send` (67.2) va `async`."),
                          (5, "Status va header'lar `start_response` orqali beriladi."),
                          (6, "Tana — baytlar ro'yxati. Hammasi bitta sinxron chaqiruvda tugaydi.")],
            }),
            ("p", "Eski Flask loyihani bir kunda qayta yozish shart emas. `a2wsgi` paketi (`pip install a2wsgi`) WSGI ilovani ASGI'ga \"tarjima\" qiladi, keyin u 68-mavzudagi `mount` bilan ulanadi:"),
            ("code", {
                "run": False,
                "code": '''from a2wsgi import WSGIMiddleware
from fastapi import FastAPI
from fastapi.testclient import TestClient
from flask import Flask, request
from markupsafe import escape

eski = Flask(__name__)


@eski.route("/salom")
def salom():
    ism = request.args.get("ism", "mehmon")
    return f"Flask: salom, {escape(ism)}"


app = FastAPI()


@app.get("/api/salom")
def yangi_salom(ism: str = "mehmon"):
    return {"fastapi": f"salom, {ism}"}


app.mount("/eski", WSGIMiddleware(eski))

mijoz = TestClient(app)
print(mijoz.get("/api/salom?ism=Aziz").json())
print(mijoz.get("/eski/salom?ism=<b>Aziz</b>").text)
print(mijoz.get("/eski/yoq").status_code)
print(list(mijoz.get("/openapi.json").json()["paths"]))''',
                "out": '''{'fastapi': 'salom, Aziz'}
Flask: salom, &lt;b&gt;Aziz&lt;/b&gt;
404
['/api/salom']''',
                "lines": [(1, "`a2wsgi` — tavsiya etilgan o'ram. Eski maqolalardagi `fastapi.middleware.wsgi.WSGIMiddleware` eskirgan (deprecated)."),
                          (13, "`escape` — Flask'da matn qaytarilganda avtomatik ekranlash yo'q, XSS'dan o'zimiz himoyalanamiz."),
                          (24, "`/eski` bilan boshlangan so'rovlar Flask'ga, qolganlari FastAPI'ga boradi. Flask o'z yo'lini prefikssiz (`/salom`) ko'radi."),
                          (30, "Flask yo'llari FastAPI hujjatida yo'q — u mustaqil ilova (68).")],
            }),
            ("tip", "Bu misol Flask va a2wsgi o'rnatilgan alohida muhitda ishga tushirilgan; natija o'sha yerdan olingan. Kurs muhitida bu paketlar yo'q, shuning uchun u har yig'ishda qayta tekshirilmaydi."),
            ("h3", "Bosqichma-bosqich ko'chirish"),
            ("steps", [
                "Yangi FastAPI ilova yarating va eski Flask'ni `/` ga mount qiling — tashqaridan hech narsa o'zgarmaydi. (`mount(\"/\")` eng oxirida — 49.2.)",
                "Har bir yangi imkoniyatni FastAPI'da yozing.",
                "Eski endpoint'larni bittadan ko'chiring: FastAPI yo'li `mount` dan oldin bo'lgani uchun u ustun turadi.",
                "Flask'da hech narsa qolmagach, `mount` ni olib tashlang.",
            ]),
            ("warn", "Mount qilingan WSGI ilova alohida oqimlarda (thread) bajariladi va sinxronligicha qoladi: FastAPI ichida turgani uni tezlashtirmaydi. FastAPI bog'liqliklari, autentifikatsiyasi va tekshiruvlari unga ta'sir qilmaydi — eski ilova o'z himoyasini saqlashi kerak."),
            ("summary", [
                "WSGI — sinxron (`environ, start_response`), ASGI — asinxron (`scope, receive, send`).",
                "`app.mount(\"/eski\", WSGIMiddleware(flask_ilova))` — `a2wsgi` dan.",
                "`fastapi.middleware.wsgi` eskirgan.",
                "Ko'chirish bosqichma-bosqich: FastAPI yo'llari mount'dan oldin.",
                "Keyingi mavzu: OpenAPI'dan mijoz kodi (SDK) yaratish.",
            ]),
        ],
        "exercises": [
            ("Flask ilovasini FastAPI'ga ulash uchun tavsiya etilgan paket?", ["a2wsgi"]),
            ("WSGI ilova chaqirilganda oladigan birinchi argument nomi (odatda)?", ["environ"]),
        ],
        "quiz": [
            ("Flask qaysi interfeysda?", ["WSGI", "ASGI", "CGI", "WebSocket"], "Sinxron."),
            ("WSGI'da WebSocket?", ["Yo'q", "Bor", "Faqat a2wsgi bilan", "Faqat Django'da"], "Bitta javob."),
            ("`fastapi.middleware.wsgi.WSGIMiddleware` hozir?", ["Eskirgan", "Tavsiya etiladi", "Majburiy", "Yangi"], "a2wsgi."),
            ("Mount qilingan Flask FastAPI ichida tezlashadimi?", ["Yo'q, sinxronligicha qoladi", "Ha", "Faqat GET", "Ikki baravar"], "Alohida oqimlar."),
            ("FastAPI bog'liqliklari Flask endpoint'larini himoya qiladimi?", ["Yo'q", "Ha", "Faqat global bo'lsa", "Faqat admin"], "Mustaqil."),
            ("Ko'chirilgan endpoint qanday ustun bo'ladi?", ["mount'dan oldin e'lon qilinadi", "Keyin e'lon qilinadi", "Nomi bilan", "Avtomatik"], "Tartib."),
        ],
    },
]

HOMEWORK = [
    "1) Alohida muhit yarating (`python -m venv`), `fastapi`, `flask`, `a2wsgi` o'rnating va 80.1-darsdagi misolni ishga tushiring.",
    "2) Flask'ning `/salom` endpoint'ini FastAPI'ga ko'chiring (`/eski/salom` manzili o'zgarmasin) va Flask versiyasi endi chaqirilmasligini tekshiring.",
]

EXTRA = [
    ("WSGI argumentlari?", ["environ, start_response", "scope, receive, send", "request, response", "app, req"], "PEP 3333."),
    ("Ulash?", ["app.mount + WSGIMiddleware", "include_router", "Depends", "add_middleware"], "a2wsgi."),
    ("Flask yo'llari FastAPI /docs da?", ["Yo'q", "Ha", "Faqat GET", "Faqat teg bilan"], "Mustaqil."),
    ("WSGI turi?", ["Sinxron", "Asinxron", "Oqimli", "Real vaqt"], "Bitta javob."),
    ("Ko'chirish usuli?", ["Bosqichma-bosqich", "Bir kunda hammasi", "Mumkin emas", "Faqat nusxalash"], "Bittadan."),
]
