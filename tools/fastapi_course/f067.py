"""67-mavzu: Ilg'or middleware'lar (FastAPI hujjati: Advanced Middleware).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Advanced Middleware), Starlette middleware hujjati. Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 67,
    "group": "12-qism: Ilg'or qo'llanma — ilova tuzilishi",
    "title": "Ilg'or middleware'lar",
    "emoji": "🛡️",
    "description": "Tayyor ASGI middleware'lar: TrustedHostMiddleware (Host header hujumlari), GZipMiddleware (siqish), HTTPSRedirectMiddleware; add_middleware tartibi va o'z sof ASGI middleware'ingizni yozish.",
}

LESSONS = [
    # ------------------------------------------------------------------ 67.1
    {
        "id": "67.1",
        "title": "TrustedHost, GZip va HTTPSRedirect",
        "body": [
            ("p", "40-mavzuda `@app.middleware(\"http\")` bilan o'z middleware'imizni yozdik, 41-mavzuda tayyor `CORSMiddleware` ni qo'shdik. FastAPI (Starlette) yana bir nechta tayyor middleware beradi — "
                  "ular `app.add_middleware(Klass, ...)` bilan ulanadi. Uchtasini ko'ramiz:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.testclient import TestClient

app = FastAPI()
app.add_middleware(GZipMiddleware, minimum_size=500)
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["respect.uz", "*.respect.uz", "testserver"])


@app.get("/kichik")
def kichik():
    return {"salom": "dunyo"}


@app.get("/katta")
def katta():
    return {"darslar": [f"{i}-dars: FastAPI asoslari" for i in range(100)]}


mijoz = TestClient(app)
for yol in ["/katta", "/kichik"]:
    r = mijoz.get(yol, headers={"Accept-Encoding": "gzip"})
    print(yol, r.status_code, r.headers.get("content-encoding"), "| tarmoqdagi hajm:", r.num_bytes_downloaded, "| asl hajm:", len(r.content))

for host in ["api.respect.uz", "yomon-sayt.com"]:
    r = mijoz.get("/kichik", headers={"Host": host})
    print(host, r.status_code, r.text)''',
                "out": '''/katta 200 gzip | tarmoqdagi hajm: 292 | asl hajm: 2803
/kichik 200 None | tarmoqdagi hajm: 17 | asl hajm: 17
api.respect.uz 200 {"salom":"dunyo"}
yomon-sayt.com 400 Invalid host header''',
                "lines": [(7, "`GZipMiddleware` — mijoz `Accept-Encoding: gzip` yuborsa, `minimum_size` baytdan katta javoblarni siqadi. Matnli JSON odatda bir necha marta kichrayadi."),
                          (8, "`TrustedHostMiddleware` — faqat ro'yxatdagi domenlarga kelgan so'rovlarni qabul qiladi (`*.` — barcha subdomenlar). `testserver` — `TestClient` ning standart domeni."),
                          (18, "100 qatorli ro'yxat — 500 baytdan katta, shuning uchun siqiladi."),
                          (24, "`num_bytes_downloaded` — tarmoq orqali kelgan (siqilgan) baytlar, `len(r.content)` — ochilgandan keyingi asl hajm."),
                          (27, "`Host` header'ini qo'lda almashtirib, soxta domendan kelgan so'rovni taqlid qilamiz.")],
            }),
            ("p", "Natijada: katta javob `content-encoding: gzip` bilan keldi va tarmoqda bir necha marta kichik hajmni egalladi (`TestClient` uni o'zi ochdi), kichigi esa siqilmadi — kichik javobni siqish foyda bermaydi. "
                  "`yomon-sayt.com` domeni bilan kelgan so'rov 400 oldi. Bu **Host header hujumlari**dan himoya: masalan, parolni tiklash xatidagi havola `request.url` dan yasalsa, "
                  "hujumchi soxta `Host` bilan havolani o'z saytiga yo'naltira olardi."),
            ("p", "Uchinchi tayyor middleware — `HTTPSRedirectMiddleware`: barcha `http://` so'rovlarni `https://` ga yo'naltiradi:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.middleware.httpsredirect import HTTPSRedirectMiddleware
from fastapi.testclient import TestClient

app = FastAPI()
app.add_middleware(HTTPSRedirectMiddleware)


@app.get("/kurslar")
def kurslar():
    return ["Python"]


r = TestClient(app, follow_redirects=False).get("/kurslar?sahifa=2")
print(r.status_code, r.headers["location"])''',
                "out": '''307 https://testserver/kurslar?sahifa=2''',
                "lines": [(6, "Har bir `http` so'rovini `https` ga yo'naltiradi; yo'l va query saqlanadi."),
                          (14, "307 — metod va tana saqlanadigan vaqtincha yo'naltirish (57-mavzu).")],
            }),
            ("tip", "Ko'pincha HTTPS'ni ilova emas, uning oldidagi proksi-server (Nginx, Traefik) yoki bulut balanslagichi hal qiladi. Bunday holda `HTTPSRedirectMiddleware` kerak emas — "
                    "aksincha, proksi ilovaga oddiy `http` bilan murojaat qilsa, cheksiz yo'naltirish halqasi paydo bo'lishi mumkin (69-mavzu)."),
            ("summary", [
                "`GZipMiddleware(minimum_size=...)` — katta javoblarni siqish.",
                "`TrustedHostMiddleware(allowed_hosts=[...])` — soxta `Host` header'li so'rovlarni 400 bilan rad etish.",
                "`HTTPSRedirectMiddleware` — http → https (307); proksi HTTPS'ni hal qilsa kerak emas.",
            ]),
        ],
        "exercises": [
            ("Katta javoblarni siqadigan middleware?", ["GZipMiddleware"]),
            ("Ruxsat etilmagan domenga kelgan so'rovlarni rad etadigan middleware?", ["TrustedHostMiddleware"]),
            ("Ruxsat etilmagan `Host` bilan kelgan so'rov qaysi status kodni oladi?", ["400"]),
        ],
        "quiz": [
            ("GZip qachon siqadi?", ["Mijoz gzip'ni qabul qilsa va javob minimum_size dan katta bo'lsa", "Har doim", "Faqat rasmlarni", "Hech qachon"], "Accept-Encoding."),
            ("TrustedHostMiddleware nimadan himoya qiladi?", ["Host header hujumlaridan", "XSS dan", "SQL injection dan", "CSRF dan"], "Soxta domen."),
            ("`*.respect.uz` nimani bildiradi?", ["Barcha subdomenlar", "Faqat respect.uz", "Barcha domenlar", "Xato"], "Andoza."),
            ("HTTPSRedirect status kodi?", ["307", "301", "302", "200"], "Vaqtincha."),
            ("Proksi HTTPS'ni hal qilsa HTTPSRedirectMiddleware?", ["Odatda kerak emas, halqa xavfi", "Majburiy", "Tezlashtiradi", "Xavfsizlikni oshiradi doim"], "69-mavzu."),
        ],
    },
    # ------------------------------------------------------------------ 67.2
    {
        "id": "67.2",
        "title": "Sof ASGI middleware va mavzu xulosasi",
        "body": [
            ("p", "`@app.middleware(\"http\")` qulay, lekin u faqat oddiy HTTP so'rovlar uchun va har javobni to'liq obyektga aylantiradi. Tayyor middleware'lar esa **sof ASGI** klasslari: "
                  "ular `scope`, `receive`, `send` bilan past darajada ishlaydi, oqimli javoblar va WebSocket'larni ham buzmaydi. O'zingizning shunday middleware'ingiz:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.testclient import TestClient


class VersiyaHeader:
    def __init__(self, app, versiya: str):
        self.app = app
        self.versiya = versiya.encode()

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return

        async def yuborish(xabar):
            if xabar["type"] == "http.response.start":
                xabar["headers"] = list(xabar.get("headers", [])) + [(b"x-ilova-versiya", self.versiya)]
            await send(xabar)

        await self.app(scope, receive, yuborish)


app = FastAPI()
app.add_middleware(VersiyaHeader, versiya="2.3.0")


@app.get("/")
def bosh():
    return {"ok": True}


r = TestClient(app).get("/")
print(r.status_code, r.headers["x-ilova-versiya"], r.json())''',
                "out": '''200 2.3.0 {'ok': True}''',
                "lines": [(6, "Birinchi argument — ichki ilova (keyingi qatlam), qolganlari — `add_middleware` ga berilgan sozlamalar."),
                          (10, "ASGI interfeysi: `scope` — so'rov ma'lumoti, `receive` — tanani o'qish, `send` — javobni yuborish."),
                          (11, "Faqat HTTP so'rovlariga aralashamiz; WebSocket va `lifespan` hodisalari o'zgarishsiz o'tadi."),
                          (16, "`http.response.start` — javobning status va header'lari ketayotgan xabar. Shu yerda header qo'shamiz; tana bo'laklari (`http.response.body`) tegilmasdan o'tadi."),
                          (24, "`add_middleware(Klass, **sozlamalar)` — FastAPI klassni o'zi yaratadi.")],
            }),
            ("h", "Mavzu xulosasi"),
            ("table", [
                ["Middleware", "Vazifasi"],
                ["`CORSMiddleware`", "Boshqa origin'larga ruxsat (41)"],
                ["`GZipMiddleware`", "Javobni siqish"],
                ["`TrustedHostMiddleware`", "Ruxsat etilgan domenlar"],
                ["`HTTPSRedirectMiddleware`", "http → https"],
                ["`@app.middleware(\"http\")`", "Tez yoziladigan oddiy middleware (40)"],
                ["Sof ASGI klass", "Past daraja, oqim va WebSocket'ni buzmaydi"],
            ]),
            ("summary", [
                "Tayyor middleware'lar — sof ASGI klasslari; `add_middleware(Klass, ...)` bilan.",
                "O'z ASGI middleware'ingiz: `__init__(app, ...)` va `async __call__(scope, receive, send)`.",
                "Oxirgi qo'shilgan middleware eng tashqi qatlam (40.2).",
                "Keyingi mavzu: ichki ilovalar — `mount` bilan alohida FastAPI ilovasini ulash.",
            ]),
        ],
        "exercises": [
            ("ASGI ilovasi chaqirilganda oladigan uchta argument: scope, receive va ...?", ["send"]),
            ("Javob header'lari qaysi ASGI xabarida yuboriladi? (`http.response....`)", ["start", "http.response.start"]),
        ],
        "quiz": [
            ("Sof ASGI middleware afzalligi?", ["Oqim va WebSocket'ni buzmaydi", "Yozish oson", "Tezroq yoziladi", "Majburiy"], "Past daraja."),
            ("`scope[\"type\"]` qiymatlari?", ["http, websocket, lifespan", "get, post", "json, html", "start, end"], "ASGI."),
            ("Header'lar qachon qo'shiladi?", ["http.response.start xabarida", "http.response.body da", "receive da", "Har doim"], "Boshlanish."),
            ("Middleware klassining birinchi argumenti?", ["Ichki ilova", "Request", "Sozlama", "Response"], "Keyingi qatlam."),
            ("Header nomi va qiymati ASGI'da qanday turda?", ["bytes", "str", "int", "dict"], "b\"...\"."),
        ],
    },
]

HOMEWORK = [
    "1) Ilovangizga `GZipMiddleware` va `TrustedHostMiddleware` qo'shing; ruxsat etilgan domenlarni sozlamadan o'qing.",
    "2) Har javobga `X-Javob-Vaqti-Ms` header'ini qo'shadigan sof ASGI middleware yozing (`http.response.start` paytida vaqtni o'lchab).",
]

EXTRA = [
    ("Siqish middleware'i?", ["GZipMiddleware", "ZipMiddleware", "CompressMiddleware", "CORSMiddleware"], "gzip."),
    ("Domen tekshiruvi?", ["TrustedHostMiddleware", "HostMiddleware", "DomainMiddleware", "CORSMiddleware"], "allowed_hosts."),
    ("http → https?", ["HTTPSRedirectMiddleware", "SSLMiddleware", "SecureMiddleware", "RedirectResponse"], "307."),
    ("Ruxsatsiz Host?", ["400", "403", "404", "200"], "Invalid host."),
    ("ASGI argumentlari?", ["scope, receive, send", "request, response", "app, req", "get, post"], "Past daraja."),
]
