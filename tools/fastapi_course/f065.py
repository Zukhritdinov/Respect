"""65-mavzu: Request obyekti bilan to'g'ridan-to'g'ri ishlash (FastAPI hujjati: Using the Request Directly).

STYLE = 2: qayta yozilgan. Manbalar: FastAPI rasmiy hujjati (Advanced — Using the Request Directly), Starlette Request hujjati. Barcha misollar TestClient bilan.
"""

STYLE = 2

TOPIC = {
    "id": 65,
    "group": "11-qism: Ilg'or qo'llanma — bog'liqliklar va xavfsizlik",
    "title": "Request obyekti",
    "emoji": "📬",
    "description": "Request parametri: method, url, query_params, headers, client, cookies; tanani o'zi o'qish (await request.body(), json()), oddiy parametrlar bilan birga ishlatish va narxi — tekshiruv va hujjat yo'qligi.",
}

LESSONS = [
    # ------------------------------------------------------------------ 65.1
    {
        "id": "65.1",
        "title": "Request: so'rovning xom ko'rinishi",
        "body": [
            ("p", "Odatda FastAPI so'rovni o'zi tahlil qiladi: path, query, header, body — tekshirilgan parametrlar sifatida keladi. Ba'zan esa so'rovning **o'zi** kerak: "
                  "mijozning IP manzili, to'liq URL, oldindan nomi noma'lum header'lar yoki tanani imzo tekshiruvi uchun xom baytlar sifatida o'qish. Buning uchun endpoint `Request` turidagi parametr oladi:"),
            ("code", {
                "code": '''from fastapi import FastAPI, Request

app = FastAPI()


@app.get("/kitoblar/{kid}")
def kitob(kid: int, request: Request):
    return {
        "kid": kid,
        "metod": request.method,
        "url": str(request.url),
        "yol": request.url.path,
        "query": dict(request.query_params),
        "brauzer": request.headers.get("user-agent"),
        "ip": request.client.host if request.client else None,
        "cookie": request.cookies.get("til"),
    }''',
                "http": [("GET", "/kitoblar/7?tartib=nom&sahifa=2", {"headers": {"Cookie": "til=uz"}})],
                "out": '''→ GET /kitoblar/7?tartib=nom&sahifa=2
  Cookie: til=uz
← 200
{"kid": 7, "metod": "GET", "url": "http://testserver/kitoblar/7?tartib=nom&sahifa=2", "yol": "/kitoblar/7", "query": {"tartib": "nom", "sahifa": "2"}, "brauzer": "testclient", "ip": "testclient", "cookie": "uz"}''',
                "lines": [(7, "`request: Request` — oddiy parametrlar (`kid`) bilan birga ishlatish mumkin: ular odatdagidek tekshiriladi, `request` esa xom so'rovni beradi."),
                          (11, "`request.url` — to'liq manzil; `request.url.path` — faqat yo'l."),
                          (13, "`query_params` — barcha query parametrlari, hatto endpoint'da e'lon qilinmaganlari ham. Ular **tekshirilmagan** matnlar."),
                          (15, "`request.client.host` — so'rov kelgan IP. `TestClient` da IP o'rniga `testclient` yoziladi; proksi (Nginx) ortida esa bu proksining IP'si bo'ladi (69-mavzu)."),
                          (16, "Header va cookie'lar lug'atga o'xshash: `.get(nom)`.")],
            }),
            ("p", "Tanani o'zi o'qish ham mumkin: `await request.body()` — xom baytlar, `await request.json()` — JSON. Bu masalan, to'lov tizimlarining **webhook**'larida kerak: "
                  "ular tananing imzosini yuboradi, imzo esa aynan xom baytlar bo'yicha tekshiriladi (Pydantic qayta yasagan JSON baytlari asl nusxadan farq qilishi mumkin):"),
            ("code", {
                "code": '''import hashlib
import hmac

from fastapi import FastAPI, Header, HTTPException, Request

app = FastAPI()
WEBHOOK_KALIT = b"tolov-tizimi-bergan-maxfiy-kalit"


@app.post("/webhook/tolov")
async def tolov_webhook(request: Request, x_imzo: str = Header()):
    tana = await request.body()
    kutilgan = hmac.new(WEBHOOK_KALIT, tana, hashlib.sha256).hexdigest()
    if not hmac.compare_digest(kutilgan, x_imzo):
        raise HTTPException(status_code=401, detail="Imzo noto'g'ri")
    hodisa = await request.json()
    return {"qabul_qilindi": hodisa["tur"], "baytlar": len(tana)}''',
                "http": [("POST", "/webhook/tolov", {"content": '{"tur": "tolov.muvaffaqiyatli", "summa": 150000}',
                                                     "headers": {"Content-Type": "application/json", "X-Imzo": "b2976f7d9306ebebd1ef41d514950b99375d527afa3421ef5ca2d08e30ca84da"}}),
                         ("POST", "/webhook/tolov", {"content": '{"tur": "tolov.muvaffaqiyatli", "summa": 150000}',
                                                     "headers": {"Content-Type": "application/json", "X-Imzo": "IMZO"}})],
                "out": '''→ POST /webhook/tolov
  Content-Type: application/json
  X-Imzo: b2976f7d9306ebebd1ef41d514950b99375d527afa3421ef5ca2d08e30ca84da
  body (JSON emas): {"tur": "tolov.muvaffaqiyatli", "summa": 150000}
← 200
{"qabul_qilindi": "tolov.muvaffaqiyatli", "baytlar": 48}

→ POST /webhook/tolov
  Content-Type: application/json
  X-Imzo: IMZO
  body (JSON emas): {"tur": "tolov.muvaffaqiyatli", "summa": 150000}
← 401
{"detail": "Imzo noto'g'ri"}''',
                "lines": [(11, "Tanani o'qish asinxron — endpoint `async def` bo'ladi."),
                          (12, "`await request.body()` — tananing aynan mijoz yuborgan baytlari."),
                          (13, "HMAC-SHA256 imzosi: maxfiy kalit + xom tana. To'lov tizimi xuddi shunday hisoblab, `X-Imzo` da yuboradi."),
                          (14, "Solishtirish vaqtga chidamli (64-mavzudagi `compare_digest` g'oyasi)."),
                          (16, "Tana o'qib bo'lingach ham `request.json()` ishlaydi — Starlette baytlarni eslab qoladi.")],
            }),
            ("warn", "`Request` dan o'qilgan qiymatlar **tekshirilmaydi** va `/docs` hujjatida ko'rinmaydi. Oddiy holatlarda e'lon qilingan parametrlar (`Query`, `Header`, Pydantic modeli) afzal; "
                     "`Request` — faqat haqiqatan xom so'rov kerak bo'lganda."),
            ("summary", [
                "`request: Request` — metod, URL, query, header, cookie, mijoz IP'si.",
                "`await request.body()` / `await request.json()` — tanani o'zi o'qish (masalan, webhook imzosi uchun).",
                "Oddiy parametrlar bilan birga ishlatish mumkin.",
                "Narxi: tekshiruv va hujjat yo'q.",
                "Keyingi mavzu: Pydantic o'rniga dataclass'lar.",
            ]),
        ],
        "exercises": [
            ("So'rovning xom baytlarini o'qish uchun metod? (`await request....()`)", ["body"]),
            ("Mijoz IP manzili qaysi atributda? (`request....host`)", ["client", "request.client"]),
        ],
        "quiz": [
            ("`request.query_params` dagi qiymatlar tekshirilganmi?", ["Yo'q, xom matn", "Ha", "Faqat int", "Faqat e'lon qilinganlari"], "Xom."),
            ("Webhook imzosi nima bo'yicha tekshiriladi?", ["Xom tana baytlari", "Pydantic modeli", "URL", "Header nomlari"], "Aniq baytlar."),
            ("`await request.body()` uchun endpoint?", ["async def", "def", "klass", "lambda"], "Asinxron."),
            ("Proksi ortida `request.client.host`?", ["Proksining IP'si", "Mijozning haqiqiy IP'si har doim", "None", "localhost"], "69-mavzu."),
            ("`Request` parametrlari /docs da?", ["Ko'rinmaydi", "Ko'rinadi", "Faqat header'lar", "Faqat query"], "Hujjatsiz."),
        ],
    },
]

HOMEWORK = [
    "1) Har so'rovning metod, yo'l, IP va `user-agent` ini log'ga yozadigan bog'liqlik yozing (`Request` oladigan).",
    "2) 65.1-darsdagi webhook'ga vaqt belgisini qo'shing (`X-Vaqt` header'i): 5 daqiqadan eski so'rovlar qayta yuborilgan (replay) deb rad etilsin.",
]

EXTRA = [
    ("Xom so'rov parametri turi?", ["Request", "Response", "Depends", "Body"], "Starlette."),
    ("Tanani o'qish?", ["await request.body()", "request.text", "request.read()", "Body()"], "Baytlar."),
    ("Mijoz IP?", ["request.client.host", "request.ip", "request.headers.ip", "request.remote"], "client."),
    ("Request qiymatlari tekshiriladimi?", ["Yo'q", "Ha", "Faqat JSON", "Faqat header"], "Xom."),
    ("Webhook imzosi?", ["HMAC + xom tana", "base64", "MD5 URL", "JWT"], "hmac."),
]
